"""Gate-reported Broad failures: canonical native inputs, fill only, no patch builds."""

from dataclasses import replace

import pytest

import clawshot.patch as patch
from clawshot.generate import Settings, generate
from clawshot.patch import gifts
from clawshot.world import Search, load_spec
from clawshot.world.softlocks import audit

pytestmark = pytest.mark.dump

# Claude's batch-2 c68ee2a8 en-on recipe and first-attempt failures, 2026-12-01.
BROAD = (
    "CS1.eNpNj8FOxDAMRP_F535BjyABd7ghFHkbp7WatSMnWUCr_XecIrSc7Hg0My9XiKoWNIXGZ4IZtJDABLHLSiqBpBnK"
    "QtWlgmwU_4nc6DwEzDmgfH9uZORywtpCbWgN5neItPfQjIbCnqY-d6Sihr5VNEb4cJMa1XYHyLryAvMVklsPOA_BC2W"
    "Ym3W6uXWxfgrF-Jcu8dcBVzct9ysmD454ynRIPSXfnOpBa32hgTjB4zaaJ3jyJseWyLL685nTuL6OmjE918eb7s7nwFV"
    "lPRr-Pn77Aez_crs"
)
FAILED_SEEDS = (
    25008022,
    25008061,
    25008062,
    25008067,
    25008086,
    25008087,
    25008095,
    25008113,
    25008131,
    25008132,
    25008135,
    25008167,
    25008186,
    25008193,
    25008198,
)


class _Prepared(Exception):
    pass


@pytest.fixture(scope="module")
def broad_inputs(romfs):
    # Same preparation boundary as make_seed and the orchestrator's sweep. Raising
    # before generation prevents ALL patch steps/writers from running in this fixture.
    spec, settings, step = gifts.seed_setup(romfs, load_spec(), Settings.from_string(BROAD))
    captured = {}

    def capture(spec, number, effective, **kwargs):
        captured.update(spec=spec, settings=effective, vanilla=kwargs["vanilla"])
        raise _Prepared

    with pytest.MonkeyPatch.context() as monkeypatch:
        monkeypatch.setattr(patch, "generate", capture)
        with pytest.raises(_Prepared):
            patch.make_seed(romfs, 0, settings, spec, extra_steps=(step,))
    return captured


@pytest.mark.parametrize("number", FAILED_SEEDS)
def test_reported_broad_seeds_generate_on_first_attempt_without_crater_traps(broad_inputs, number):
    seed = generate(
        broad_inputs["spec"],
        number,
        broad_inputs["settings"],
        attempts=1,
        vanilla=broad_inputs["vanilla"],
    )
    search = Search(seed.world)
    search.collect_spheres(seed.placements)
    assert search.won(), (number, seed.spheres)
    # Explicit scope: narrowing the production certificate cannot hide this failure.
    assert not audit(
        seed.world,
        seed.placements,
        regions=(
            "DMC Central Local",
            "DMC Fire Temple Entrance",
            "Fire Temple Lower",
            "Forest Temple Lobby",
        ),
    ), number


@pytest.mark.parametrize("number", [25008022, 25008052, 25008087])
def test_native_bolero_exposure_seeds_generate_with_verified_returns(broad_inputs, number):
    # Mouth routing never changes the native pool/palettes captured by the shared fixture.
    settings = replace(broad_inputs["settings"], dungeon_entrances="off")
    seed = generate(broad_inputs["spec"], number, settings, attempts=1, vanilla=broad_inputs["vanilla"])
    assert not seed.world.entrances
    assert not audit(
        seed.world,
        seed.placements,
        regions=("DMC Central Local", "DMC Fire Temple Entrance", "Fire Temple Lower"),
    ), number
