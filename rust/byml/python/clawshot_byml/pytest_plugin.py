"""Run existing format contract tests against the native codec in each worker."""


def pytest_configure():
    from clawshot.formats import byml

    from . import read, write

    byml.read = read
    byml.write = write
