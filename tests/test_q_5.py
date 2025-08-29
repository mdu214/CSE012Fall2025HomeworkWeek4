import importlib

def test_build_cities():
    mod = importlib.import_module("q_5")
    assert hasattr(mod, "build_cities")
    d = mod.build_cities()
    assert isinstance(d, dict) and len(d) >= 3
    # check required fields in one city entry
    sample = next(iter(d.values()))
    assert all(k in sample for k in ("country","population","fact"))
