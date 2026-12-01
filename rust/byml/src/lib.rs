//! Isolated MIT spike, translated from Clawshot's own Python BYML contract.
use pyo3::prelude::*;
use pyo3::types::{PyBool, PyBytes, PyDict, PyFloat, PyInt, PyList, PyModule, PyString};
use std::collections::{HashMap, HashSet};
use std::rc::Rc;

// Experimental native-only budgets. The Python default remains unchanged; a
// shared shipping policy still requires full-corpus qualification.
const MAX_INPUT: usize = 256 << 20;
const MAX_OUTPUT: usize = MAX_INPUT;
const MAX_DEPTH: usize = 128;
const MAX_NODES: usize = 2_000_000;
const MAX_ENTRIES: usize = 1_000_000;
const MAX_STRING_BYTES: usize = 64 << 20;
const MAX_STRING: usize = 16 << 20;
const MAX_ALIGNMENT: usize = 1 << 20;

fn checked_span(total: usize, off: usize, size: usize) -> Option<std::ops::Range<usize>> {
    let end = off.checked_add(size)?;
    (end <= total).then_some(off..end)
}

fn reserve_output(out: &mut Vec<u8>, additional: usize, py: Python<'_>) -> PyResult<()> {
    let end = out
        .len()
        .checked_add(additional)
        .filter(|end| *end <= MAX_OUTPUT)
        .ok_or_else(|| error(py, "native BYML output exceeds its byte budget"))?;
    out.try_reserve(end - out.len())
        .map_err(|_| pyo3::exceptions::PyMemoryError::new_err("BYML output allocation failed"))
}

fn charge(spent: &mut usize, amount: usize, limit: usize, py: Python<'_>) -> PyResult<()> {
    *spent = spent
        .checked_add(amount)
        .filter(|n| *n <= limit)
        .ok_or_else(|| error(py, "native BYML resource budget exceeded"))?;
    Ok(())
}

fn error(py: Python<'_>, message: impl Into<String>) -> PyErr {
    let message = message.into();
    match py
        .import("clawshot.formats._byml_common")
        .and_then(|m| m.getattr("BymlError"))
    {
        Ok(cls) => match cls.call1((message,)) {
            Ok(value) => PyErr::from_value(value),
            Err(err) => err,
        },
        Err(e) => e,
    }
}

struct Types<'py> {
    module: Bound<'py, PyModule>,
    classes: Vec<(u8, Bound<'py, PyAny>)>,
}
impl<'py> Types<'py> {
    fn new(py: Python<'py>) -> PyResult<Self> {
        let module = py.import("clawshot.formats._byml_common")?;
        let mut classes = Vec::new();
        for (t, name) in [
            (0xd1, "I32"),
            (0xd3, "U32"),
            (0xd4, "I64"),
            (0xd5, "U64"),
            (0xd2, "F32"),
            (0xd6, "F64"),
            (0xa2, "Binary"),
            (0x20, "Hash32Map"),
            (0x21, "Hash64Map"),
        ] {
            classes.push((t, module.getattr(name)?));
        }
        Ok(Self { module, classes })
    }
    fn class(&self, t: u8) -> &Bound<'py, PyAny> {
        &self.classes.iter().find(|(tag, _)| *tag == t).unwrap().1
    }
    fn tag(&self, v: &Bound<'py, PyAny>) -> PyResult<u8> {
        if v.is_none() {
            return Ok(0xff);
        }
        if v.is_instance_of::<PyBool>() {
            return Ok(0xd0);
        }
        if v.is_instance_of::<PyString>() {
            return Ok(0xa0);
        }
        for t in [0xa2, 0x20, 0x21] {
            if v.is_instance(self.class(t))? {
                return Ok(t);
            }
        }
        if v.is_instance_of::<PyDict>() {
            return Ok(0xc1);
        }
        if v.is_instance_of::<PyList>() {
            return Ok(0xc0);
        }
        if v.is_instance_of::<PyInt>() {
            for t in [0xd1, 0xd3, 0xd4, 0xd5] {
                if v.get_type().as_any().is(self.class(t)) {
                    return Ok(t);
                }
            }
            return Ok(0xd1);
        }
        if v.is_instance_of::<PyFloat>() {
            return Ok(if v.is_instance(self.class(0xd6))? {
                0xd6
            } else {
                0xd2
            });
        }
        Err(error(
            v.py(),
            format!("no BYML node type for {}", v.get_type().name()?),
        ))
    }
}
fn container(t: u8) -> bool {
    matches!(t, 0xc0 | 0xc1 | 0x20 | 0x21)
}
fn align4(n: usize) -> usize {
    (n + 3) & !3
}

struct Reader<'a, 'py> {
    data: &'a [u8],
    big: bool,
    types: Types<'py>,
    keys: Vec<Bound<'py, PyString>>,
    strings: Vec<Bound<'py, PyString>>,
    active: HashSet<usize>,
    nodes: usize,
    string_bytes: usize,
    binary_bytes: usize,
}
impl<'a, 'py> Reader<'a, 'py> {
    fn bytes(&self, off: usize, size: usize) -> PyResult<&'a [u8]> {
        checked_span(self.data.len(), off, size)
            .map(|range| &self.data[range])
            .ok_or_else(|| {
                error(
                    self.types.module.py(),
                    format!("truncated BYML at 0x{off:x}, need {size} bytes"),
                )
            })
    }
    fn u32(&self, off: usize) -> PyResult<u32> {
        let b: [u8; 4] = self.bytes(off, 4)?.try_into().unwrap();
        Ok(if self.big {
            u32::from_be_bytes(b)
        } else {
            u32::from_le_bytes(b)
        })
    }
    fn u64(&self, off: usize) -> PyResult<u64> {
        let b: [u8; 8] = self.bytes(off, 8)?.try_into().unwrap();
        Ok(if self.big {
            u64::from_be_bytes(b)
        } else {
            u64::from_le_bytes(b)
        })
    }
    fn header(&self, off: usize) -> PyResult<(u8, usize)> {
        let b = self.bytes(off, 4)?;
        let n = if self.big {
            (b[1] as usize) << 16 | (b[2] as usize) << 8 | b[3] as usize
        } else {
            b[1] as usize | (b[2] as usize) << 8 | (b[3] as usize) << 16
        };
        Ok((b[0], n))
    }
    fn table(&mut self, off: usize) -> PyResult<Vec<Bound<'py, PyString>>> {
        if off == 0 {
            return Ok(Vec::new());
        }
        let (t, n) = self.header(off)?;
        if t != 0xc2 {
            return Err(error(
                self.types.module.py(),
                format!("string table at 0x{off:x} has type 0x{t:02x}"),
            ));
        }
        let py = self.types.module.py();
        if n > MAX_ENTRIES {
            return Err(error(py, "native BYML string count exceeds its budget"));
        }
        let base = 4 + 4 * (n + 1);
        self.bytes(off + 4, base - 4)?;
        let end = self.u32(off + 4 + 4 * n)? as usize;
        if end < base {
            return Err(error(py, "BYML string table ends before its data"));
        }
        self.bytes(off, end)?;
        let mut out = Vec::new();
        out.try_reserve(n).map_err(|_| {
            pyo3::exceptions::PyMemoryError::new_err("BYML string allocation failed")
        })?;
        for i in 0..n {
            let relative = self.u32(off + 4 + 4 * i)? as usize;
            if relative < base || relative >= end {
                return Err(error(py, "BYML string offset lies outside its table data"));
            }
            let available = (end - relative)
                .min(MAX_STRING + 1)
                .min(MAX_STRING_BYTES - self.string_bytes + 1);
            let rest = self.bytes(off + relative, available)?;
            let length = rest
                .iter()
                .position(|b| *b == 0)
                .ok_or_else(|| error(py, "unterminated or oversized BYML string"))?;
            charge(&mut self.string_bytes, length, MAX_STRING_BYTES, py)?;
            let text = std::str::from_utf8(&rest[..length])
                .map_err(|_| error(py, "BYML string is not UTF-8"))?;
            out.push(PyString::new(py, text));
        }
        Ok(out)
    }
    fn value(&mut self, t: u8, raw: u32, at: usize) -> PyResult<Bound<'py, PyAny>> {
        let py = self.types.module.py();
        if !container(t) {
            charge(&mut self.nodes, 1, MAX_NODES, py)?;
        }
        match t {
            0xa0 => self
                .strings
                .get(raw as usize)
                .map(|s| s.clone().into_any())
                .ok_or_else(|| error(py, "string index out of bounds")),
            0xa2 => {
                let off = raw as usize;
                let size = self.u32(off)? as usize;
                let alignment = self.u32(off + 4)? as usize;
                if !alignment.is_power_of_two() || alignment > MAX_ALIGNMENT {
                    return Err(error(py, "binary alignment is not a power of two"));
                }
                let start = (off + 8 + alignment - 1) & !(alignment - 1);
                charge(&mut self.binary_bytes, size, MAX_INPUT, py)?;
                self.types
                    .class(t)
                    .call1((PyBytes::new(py, self.bytes(start, size)?), alignment))
            }
            0xc0 | 0xc1 | 0x20 | 0x21 => {
                if self.header(raw as usize)?.0 != t {
                    return Err(error(py, "BYML container reference has a different type"));
                }
                self.node(raw as usize)
            }
            0xd0 => Ok((raw != 0).into_pyobject(py)?.to_owned().into_any()),
            0xd1 => self.types.class(t).call1((raw as i32,)),
            0xd3 => self.types.class(t).call1((raw,)),
            0xd2 => self.types.class(t).call1((f32::from_bits(raw) as f64,)),
            0xd4 => self.types.class(t).call1((self.u64(raw as usize)? as i64,)),
            0xd5 => self.types.class(t).call1((self.u64(raw as usize)?,)),
            0xd6 => self
                .types
                .class(t)
                .call1((f64::from_bits(self.u64(raw as usize)?),)),
            0xff => Ok(py.None().into_bound(py)),
            _ => Err(error(
                py,
                format!("unsupported BYML value type 0x{t:02x} in the container at 0x{at:x}"),
            )),
        }
    }
    fn node(&mut self, off: usize) -> PyResult<Bound<'py, PyAny>> {
        let py = self.types.module.py();
        charge(&mut self.nodes, 1, MAX_NODES, py)?;
        if self.active.len() >= MAX_DEPTH || !self.active.insert(off) {
            return Err(error(py, "cyclic or excessively deep BYML"));
        }
        let (t, n) = self.header(off)?;
        if n > MAX_ENTRIES {
            return Err(error(py, "native BYML container count exceeds its budget"));
        }
        let result = match t {
            0xc0 => {
                let vals = off + 4 + align4(n);
                self.bytes(vals, 4 * n)?;
                let out = PyList::empty(py);
                for i in 0..n {
                    out.append(self.value(
                        self.bytes(off + 4 + i, 1)?[0],
                        self.u32(vals + 4 * i)?,
                        off,
                    )?)?;
                }
                out.into_any()
            }
            0xc1 => {
                self.bytes(off + 4, 8 * n)?;
                let out = PyDict::new(py);
                for i in 0..n {
                    let entry = off + 4 + 8 * i;
                    let kv = self.u32(entry)?;
                    let (key, vt) = if self.big {
                        (kv >> 8, (kv & 255) as u8)
                    } else {
                        (kv & 0xffffff, (kv >> 24) as u8)
                    };
                    let key = self
                        .keys
                        .get(key as usize)
                        .cloned()
                        .ok_or_else(|| error(py, "key index out of bounds"))?;
                    out.set_item(key, self.value(vt, self.u32(entry + 4)?, off)?)?;
                }
                out.into_any()
            }
            0x20 | 0x21 => {
                let width = if t == 0x20 { 4 } else { 8 };
                let types = off + 4 + (width + 4) * n;
                self.bytes(off + 4, (width + 5) * n)?;
                let out = self.types.class(t).call0()?;
                let dict = out.downcast::<PyDict>()?;
                for i in 0..n {
                    let pos = off + 4 + (width + 4) * i;
                    let key = if width == 4 {
                        self.u32(pos)? as u64
                    } else {
                        self.u64(pos)?
                    };
                    dict.set_item(
                        key,
                        self.value(self.bytes(types + i, 1)?[0], self.u32(pos + width)?, off)?,
                    )?;
                }
                out
            }
            _ => {
                return Err(error(
                    py,
                    format!("unsupported BYML container type 0x{t:02x} at 0x{off:x}"),
                ))
            }
        };
        self.active.remove(&off);
        Ok(result)
    }
}
fn read<'py>(py: Python<'py>, data: &[u8]) -> PyResult<Bound<'py, PyAny>> {
    if data.len() > MAX_INPUT {
        return Err(error(py, "native BYML input exceeds its byte budget"));
    }
    let big = match data.get(..2) {
        Some(b"YB") => false,
        Some(b"BY") => true,
        _ => return Err(error(py, "not BYML: magic")),
    };
    let mut r = Reader {
        data,
        big,
        types: Types::new(py)?,
        keys: Vec::new(),
        strings: Vec::new(),
        active: HashSet::new(),
        nodes: 0,
        string_bytes: 0,
        binary_bytes: 0,
    };
    let v = r.bytes(2, 2)?;
    let version = if big {
        u16::from_be_bytes(v.try_into().unwrap())
    } else {
        u16::from_le_bytes(v.try_into().unwrap())
    };
    if !matches!(version, 5 | 7) {
        return Err(error(
            py,
            format!("BYML version {version}; only versions (5, 7) are supported"),
        ));
    }
    r.keys = r.table(r.u32(4)? as usize)?;
    r.strings = r.table(r.u32(8)? as usize)?;
    let off = r.u32(12)? as usize;
    if off == 0 {
        return Ok(py.None().into_bound(py));
    }
    r.node(off)
}

#[derive(Clone, PartialEq, Eq, Hash)]
enum Value {
    Atom(u8, u64),
    Str(usize),
    Bin(usize),
    Node(usize),
}
#[derive(PartialEq, Eq, Hash)]
struct Node {
    t: u8,
    entries: Vec<(u64, Value)>,
    expanded_nodes: usize,
    expanded_binary: usize,
}
struct Blob<'py> {
    data: Bound<'py, PyBytes>,
    alignment: usize,
}
struct Writer<'py> {
    types: Types<'py>,
    nodes: Vec<Rc<Node>>,
    intern: HashMap<Rc<Node>, usize>,
    memo: HashMap<usize, usize>,
    active: HashSet<usize>,
    texts: Vec<Rc<str>>,
    text_index: HashMap<Rc<str>, usize>,
    keys: HashSet<usize>,
    strings: HashSet<usize>,
    blobs: Vec<Blob<'py>>,
    blob_index: HashMap<usize, usize>,
    nodes_seen: usize,
    string_bytes: usize,
    binary_bytes: usize,
}
impl<'py> Writer<'py> {
    fn text(&mut self, v: &Bound<'py, PyAny>) -> PyResult<usize> {
        let text = v.downcast::<PyString>()?.to_str()?;
        if let Some(i) = self.text_index.get(text) {
            return Ok(*i);
        }
        if text.len() > MAX_STRING || self.texts.len() >= MAX_ENTRIES {
            return Err(error(v.py(), "native BYML string exceeds its budget"));
        }
        charge(&mut self.string_bytes, text.len(), MAX_STRING_BYTES, v.py())?;
        let i = self.texts.len();
        let text: Rc<str> = Rc::from(text);
        self.texts.push(text.clone());
        self.text_index.insert(text, i);
        Ok(i)
    }
    fn value(&mut self, v: &Bound<'py, PyAny>) -> PyResult<Value> {
        let py = v.py();
        let t = self.types.tag(v)?;
        if container(t) {
            return Ok(Value::Node(self.node(v, t)?));
        }
        let raw = match t {
            0xa0 => {
                let i = self.text(v)?;
                self.strings.insert(i);
                return Ok(Value::Str(i));
            }
            0xa2 => {
                let ptr = v.as_ptr() as usize;
                if let Some(i) = self.blob_index.get(&ptr) {
                    return Ok(Value::Bin(*i));
                }
                let data = v.getattr("data")?.downcast_into::<PyBytes>()?;
                let alignment = v.getattr("alignment")?.extract::<usize>()?;
                if !alignment.is_power_of_two() || alignment > MAX_ALIGNMENT {
                    return Err(error(py, "binary alignment is not a power of two"));
                }
                charge(&mut self.binary_bytes, data.as_bytes().len(), MAX_INPUT, py)?;
                let i = self.blobs.len();
                self.blobs.push(Blob { data, alignment });
                self.blob_index.insert(ptr, i);
                return Ok(Value::Bin(i));
            }
            0xd0 => u64::from(v.extract::<bool>()?),
            0xff => 0,
            0xd1 => v
                .extract::<i32>()
                .map_err(|_| error(py, "value does not fit an int32; use I64 or U32/U64"))?
                as u32 as u64,
            0xd3 => v.extract::<u32>()? as u64,
            0xd4 => v.extract::<i64>()? as u64,
            0xd5 => v.extract::<u64>()?,
            0xd2 => {
                let f = v.extract::<f64>()?;
                let small = f as f32;
                if f.is_finite() && !small.is_finite() {
                    return Err(pyo3::exceptions::PyOverflowError::new_err(
                        "float too large to pack with f format",
                    ));
                }
                small.to_bits() as u64
            }
            0xd6 => v.extract::<f64>()?.to_bits(),
            _ => unreachable!(),
        };
        Ok(Value::Atom(t, raw))
    }
    fn node(&mut self, v: &Bound<'py, PyAny>, t: u8) -> PyResult<usize> {
        let py = v.py();
        let ptr = v.as_ptr() as usize;
        if let Some(i) = self.memo.get(&ptr) {
            return Ok(*i);
        }
        if self.active.len() >= MAX_DEPTH || !self.active.insert(ptr) {
            return Err(error(py, "cyclic or excessively deep BYML"));
        }
        let count = v.len()?;
        if count > MAX_ENTRIES {
            return Err(error(py, "native BYML container count exceeds its budget"));
        }
        charge(&mut self.nodes_seen, count, MAX_NODES, py)?;
        let mut entries = Vec::new();
        entries.try_reserve(count).map_err(|_| {
            pyo3::exceptions::PyMemoryError::new_err("BYML entry allocation failed")
        })?;
        if t == 0xc0 {
            for (i, item) in v.downcast::<PyList>()?.iter().enumerate() {
                entries.push((i as u64, self.value(&item)?));
            }
        } else {
            let dict = v.downcast::<PyDict>()?;
            let mut sorted = Vec::new();
            sorted.try_reserve(count).map_err(|_| {
                pyo3::exceptions::PyMemoryError::new_err("BYML key allocation failed")
            })?;
            for (key, item) in dict.iter() {
                let k = if t == 0xc1 {
                    if !key.is_instance_of::<PyString>() {
                        return Err(error(py, "map key is not a string"));
                    }
                    let i = self.text(&key)?;
                    self.keys.insert(i);
                    i as u64
                } else {
                    let bits = if t == 0x20 { 32 } else { 64 };
                    let k = key
                        .extract::<u64>()
                        .map_err(|_| error(py, format!("hash map key does not fit {bits} bits")))?;
                    if !key.is_instance_of::<PyInt>()
                        || key.is_instance_of::<PyBool>()
                        || (bits == 32 && k > u32::MAX as u64)
                    {
                        return Err(error(py, format!("hash map key does not fit {bits} bits")));
                    }
                    k
                };
                sorted.push((k, item));
            }
            if t == 0xc1 {
                sorted.sort_unstable_by(|a, b| {
                    self.texts[a.0 as usize].cmp(&self.texts[b.0 as usize])
                });
            } else {
                sorted.sort_unstable_by_key(|(k, _)| *k);
            }
            for (k, item) in sorted {
                entries.push((k, self.value(&item)?));
            }
        }
        // Deduplicated bytes can describe exponentially more mutable Python
        // objects. Refuse output the bounded reader could not materialize.
        let mut expanded_nodes = 1;
        let mut expanded_binary = 0;
        for (_, value) in &entries {
            let (nodes, binary) = match value {
                Value::Node(id) => (
                    self.nodes[*id].expanded_nodes,
                    self.nodes[*id].expanded_binary,
                ),
                Value::Bin(id) => (1, self.blobs[*id].data.as_bytes().len()),
                _ => (1, 0),
            };
            charge(&mut expanded_nodes, nodes, MAX_NODES, py)?;
            charge(&mut expanded_binary, binary, MAX_INPUT, py)?;
        }
        let node = Rc::new(Node {
            t,
            entries,
            expanded_nodes,
            expanded_binary,
        });
        let id = if let Some(i) = self.intern.get(&node) {
            *i
        } else {
            let i = self.nodes.len();
            self.intern.insert(node.clone(), i);
            self.nodes.push(node);
            i
        };
        self.memo.insert(ptr, id);
        self.active.remove(&ptr);
        Ok(id)
    }
    fn tag(&self, v: &Value) -> u8 {
        match v {
            Value::Atom(t, _) => *t,
            Value::Str(_) => 0xa0,
            Value::Bin(_) => 0xa2,
            Value::Node(i) => self.nodes[*i].t,
        }
    }
    fn layout(
        &self,
        id: usize,
        placed: &mut HashSet<usize>,
        order: &mut Vec<usize>,
        longs: &mut Vec<(u8, u64)>,
        long_index: &mut HashMap<(u8, u64), usize>,
        blobs: &mut Vec<usize>,
        seen_blobs: &mut HashSet<usize>,
    ) {
        if !placed.insert(id) {
            return;
        }
        order.push(id);
        for (_, v) in &self.nodes[id].entries {
            match v {
                Value::Node(child) => {
                    self.layout(*child, placed, order, longs, long_index, blobs, seen_blobs)
                }
                Value::Atom(t, bits) if matches!(t, 0xd4 | 0xd5 | 0xd6) => {
                    let key = (*t, *bits);
                    if !long_index.contains_key(&key) {
                        long_index.insert(key, longs.len());
                        longs.push(key);
                    }
                }
                Value::Bin(i) if seen_blobs.insert(*i) => blobs.push(*i),
                _ => {}
            }
        }
    }
    fn serialize(&self, root: usize, big: bool, version: u16) -> PyResult<Vec<u8>> {
        let py = self.types.module.py();
        let mut order = Vec::new();
        let mut longs = Vec::new();
        let mut long_index = HashMap::new();
        let mut blobs = Vec::new();
        self.layout(
            root,
            &mut HashSet::new(),
            &mut order,
            &mut longs,
            &mut long_index,
            &mut blobs,
            &mut HashSet::new(),
        );
        let mut keys: Vec<_> = self.keys.iter().copied().collect();
        keys.sort_unstable_by_key(|i| &self.texts[*i]);
        let mut strings: Vec<_> = self.strings.iter().copied().collect();
        strings.sort_unstable_by_key(|i| &self.texts[*i]);
        let mut table_bytes = 0;
        for id in keys.iter().chain(strings.iter()) {
            charge(
                &mut table_bytes,
                self.texts[*id].len(),
                MAX_STRING_BYTES,
                py,
            )?;
        }
        if keys.len() >= 1 << 24 {
            return Err(error(py, "a map key index has 24 bits"));
        }
        let key_index: HashMap<_, _> = keys
            .iter()
            .enumerate()
            .map(|(i, k)| (*k, i as u32))
            .collect();
        let string_index: HashMap<_, _> = strings
            .iter()
            .enumerate()
            .map(|(i, k)| (*k, i as u32))
            .collect();
        let mut out = vec![0; 16];
        let keys_off = if keys.is_empty() {
            0
        } else {
            let off = out.len();
            self.table(&mut out, &keys, big)?;
            off
        };
        let strings_off = if strings.is_empty() {
            0
        } else {
            let off = out.len();
            self.table(&mut out, &strings, big)?;
            off
        };
        let long_base = out.len();
        reserve_output(&mut out, 8 * longs.len(), py)?;
        for (_, bits) in &longs {
            put64(&mut out, *bits, big);
        }
        let mut binary_offsets = vec![0; self.blobs.len()];
        for id in blobs {
            let b = &self.blobs[id];
            let start = (out.len() + 8 + b.alignment - 1) & !(b.alignment - 1);
            let end = start
                .checked_add(b.data.as_bytes().len())
                .filter(|end| *end <= MAX_OUTPUT)
                .ok_or_else(|| error(py, "native BYML binary exceeds its output budget"))?;
            let additional = end - out.len();
            reserve_output(&mut out, additional, py)?;
            out.resize(start - 8, 0);
            binary_offsets[id] = out.len() as u32;
            put32(
                &mut out,
                b.data
                    .as_bytes()
                    .len()
                    .try_into()
                    .map_err(|_| error(py, "binary exceeds u32 size"))?,
                big,
            );
            put32(
                &mut out,
                b.alignment
                    .try_into()
                    .map_err(|_| error(py, "alignment exceeds u32"))?,
                big,
            );
            out.extend_from_slice(b.data.as_bytes());
        }
        out.resize(align4(out.len()), 0);
        let mut offsets = vec![0; self.nodes.len()];
        let mut offset = out.len();
        for id in &order {
            offsets[*id] =
                u32::try_from(offset).map_err(|_| error(py, "BYML exceeds u32 offsets"))?;
            let node = &self.nodes[*id];
            let n = node.entries.len();
            offset += match node.t {
                0xc0 => 4 + align4(n) + 4 * n,
                0xc1 => 4 + 8 * n,
                0x20 => 4 + 8 * n + align4(n),
                _ => 4 + 12 * n + align4(n),
            };
            if offset > MAX_OUTPUT {
                return Err(error(py, "native BYML containers exceed the output budget"));
            }
        }
        out[..2].copy_from_slice(if big { b"BY" } else { b"YB" });
        out[2..4].copy_from_slice(&if big {
            version.to_be_bytes()
        } else {
            version.to_le_bytes()
        });
        for (at, value) in [
            (4, keys_off as u32),
            (8, strings_off as u32),
            (12, offsets[root]),
        ] {
            out[at..at + 4].copy_from_slice(&if big {
                value.to_be_bytes()
            } else {
                value.to_le_bytes()
            });
        }
        let remaining = offset - out.len();
        reserve_output(&mut out, remaining, py)?;
        let raw = |v: &Value| -> u32 {
            match v {
                Value::Node(i) => offsets[*i],
                Value::Str(i) => string_index[i],
                Value::Bin(i) => binary_offsets[*i],
                Value::Atom(t, bits) if matches!(t, 0xd4 | 0xd5 | 0xd6) => {
                    (long_base + 8 * long_index[&(*t, *bits)]) as u32
                }
                Value::Atom(_, bits) => *bits as u32,
            }
        };
        for id in order {
            let node = &self.nodes[id];
            let n = node.entries.len();
            node_header(&mut out, node.t, n, big, py)?;
            if node.t == 0xc0 {
                for (_, v) in &node.entries {
                    out.push(self.tag(v));
                }
                out.resize(align4(out.len()), 0);
                for (_, v) in &node.entries {
                    put32(&mut out, raw(v), big);
                }
            } else if node.t == 0xc1 {
                for (key, v) in &node.entries {
                    let k = key_index[&(*key as usize)];
                    let bytes = if big {
                        k.to_be_bytes()
                    } else {
                        k.to_le_bytes()
                    };
                    out.extend_from_slice(if big { &bytes[1..] } else { &bytes[..3] });
                    out.push(self.tag(v));
                    put32(&mut out, raw(v), big);
                }
            } else {
                for (key, v) in &node.entries {
                    if node.t == 0x20 {
                        put32(&mut out, *key as u32, big);
                    } else {
                        put64(&mut out, *key, big);
                    }
                    put32(&mut out, raw(v), big);
                }
                for (_, v) in &node.entries {
                    out.push(self.tag(v));
                }
                out.resize(align4(out.len()), 0);
            }
        }
        Ok(out)
    }
    fn table(&self, out: &mut Vec<u8>, ids: &[usize], big: bool) -> PyResult<()> {
        let py = self.types.module.py();
        let bytes = ids
            .iter()
            .try_fold(4 + 4 * (ids.len() + 1), |size, i| {
                size.checked_add(self.texts[*i].len() + 1)
            })
            .ok_or_else(|| error(py, "BYML string table size overflow"))?;
        reserve_output(out, align4(bytes), py)?;
        node_header(out, 0xc2, ids.len(), big, py)?;
        let mut pos = 4 + 4 * (ids.len() + 1);
        for i in ids {
            put32(out, pos as u32, big);
            pos += self.texts[*i].len() + 1;
        }
        put32(out, pos as u32, big);
        for i in ids {
            out.extend_from_slice(self.texts[*i].as_bytes());
            out.push(0);
        }
        out.resize(align4(out.len()), 0);
        Ok(())
    }
}
fn put32(out: &mut Vec<u8>, v: u32, big: bool) {
    out.extend_from_slice(&if big {
        v.to_be_bytes()
    } else {
        v.to_le_bytes()
    });
}
fn put64(out: &mut Vec<u8>, v: u64, big: bool) {
    out.extend_from_slice(&if big {
        v.to_be_bytes()
    } else {
        v.to_le_bytes()
    });
}
fn node_header(out: &mut Vec<u8>, t: u8, n: usize, big: bool, py: Python<'_>) -> PyResult<()> {
    if n >= 1 << 24 {
        return Err(error(py, "node count exceeds 24 bits"));
    }
    out.push(t);
    let b = if big {
        (n as u32).to_be_bytes()
    } else {
        (n as u32).to_le_bytes()
    };
    out.extend_from_slice(if big { &b[1..] } else { &b[..3] });
    Ok(())
}
fn write<'py>(
    py: Python<'py>,
    root: &Bound<'py, PyAny>,
    byte_order: &str,
    version: u16,
) -> PyResult<Bound<'py, PyBytes>> {
    if !matches!(version, 5 | 7) {
        return Err(error(
            py,
            format!("BYML version {version}; only versions (5, 7) are supported"),
        ));
    }
    let big = match byte_order {
        "little" => false,
        "big" => true,
        _ => return Err(error(py, "byte order must be 'little' or 'big'")),
    };
    let mut w = Writer {
        types: Types::new(py)?,
        nodes: Vec::new(),
        intern: HashMap::new(),
        memo: HashMap::new(),
        active: HashSet::new(),
        texts: Vec::new(),
        text_index: HashMap::new(),
        keys: HashSet::new(),
        strings: HashSet::new(),
        blobs: Vec::new(),
        blob_index: HashMap::new(),
        nodes_seen: 1,
        string_bytes: 0,
        binary_bytes: 0,
    };
    let t = w.types.tag(root)?;
    if !container(t) {
        return Err(error(py, "the root must be a container"));
    }
    let id = w.node(root, t)?;
    let bytes = w.serialize(id, big, version)?;
    Ok(PyBytes::new(py, &bytes))
}
// Macro-free registration avoids proc-macro dependencies with additional Unicode
// data licences; this spike's dependency graph stays MIT/Apache-2.0 only.
fn initialize(m: &Bound<'_, PyModule>) -> PyResult<()> {
    use pyo3::types::{PyCFunction, PyTuple};
    m.add("API_VERSION", 1)?;
    m.add_function(PyCFunction::new_closure(
        m.py(),
        Some(c"read"),
        None,
        |args: &Bound<'_, PyTuple>, _kwargs: Option<&Bound<'_, PyDict>>| -> PyResult<Py<PyAny>> {
            let (data,): (Bound<'_, PyBytes>,) = args.extract()?;
            Ok(read(args.py(), data.as_bytes())?.unbind())
        },
    )?)?;
    m.add_function(PyCFunction::new_closure(
        m.py(),
        Some(c"write"),
        None,
        |args: &Bound<'_, PyTuple>, _kwargs: Option<&Bound<'_, PyDict>>| -> PyResult<Py<PyBytes>> {
            let (root, order, version): (Bound<'_, PyAny>, Bound<'_, PyString>, u16) =
                args.extract()?;
            Ok(write(args.py(), &root, order.to_str()?, version)?.unbind())
        },
    )?)?;
    Ok(())
}

// SAFETY: CPython holds the GIL during initialization. The definition/C strings
// have process lifetime; no Python objects are cached in process-global state.
struct Definition(std::cell::UnsafeCell<pyo3::ffi::PyModuleDef>);
unsafe impl Sync for Definition {}
static MODULE: Definition = Definition(std::cell::UnsafeCell::new(pyo3::ffi::PyModuleDef {
    m_base: pyo3::ffi::PyModuleDef_HEAD_INIT,
    m_name: c"_native".as_ptr(),
    m_doc: c"Optional Clawshot BYML codec".as_ptr(),
    m_size: 0,
    m_methods: std::ptr::null_mut(),
    m_slots: std::ptr::null_mut(),
    m_traverse: None,
    m_clear: None,
    m_free: None,
}));

#[no_mangle]
pub unsafe extern "C" fn PyInit__native() -> *mut pyo3::ffi::PyObject {
    let py = Python::assume_gil_acquired();
    match std::panic::catch_unwind(|| -> PyResult<Py<PyModule>> {
        let module =
            Py::<PyModule>::from_owned_ptr_or_err(py, pyo3::ffi::PyModule_Create(MODULE.0.get()))?;
        initialize(module.bind(py))?;
        Ok(module)
    }) {
        Ok(Ok(module)) => module.into_ptr(),
        Ok(Err(err)) => {
            err.restore(py);
            std::ptr::null_mut()
        }
        Err(_) => {
            pyo3::exceptions::PyImportError::new_err("panic initializing BYML codec").restore(py);
            std::ptr::null_mut()
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn bounded_spans_reject_truncation_and_offset_overflow() {
        assert_eq!(checked_span(16, 12, 4), Some(12..16));
        assert_eq!(checked_span(16, 12, 5), None);
        assert_eq!(checked_span(16, usize::MAX, 2), None);
        assert_eq!(checked_span(16, 17, 0), None);
    }
}
