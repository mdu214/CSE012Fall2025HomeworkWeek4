import importlib

def test_cubes_1_to_10():
    mod = importlib.import_module("q_6")
    assert hasattr(mod, "cubes_1_to_10")
    d = mod.cubes_1_to_10()
    assert isinstance(d, dict)
    assert d[1] == 1 and d[10] == 1000
