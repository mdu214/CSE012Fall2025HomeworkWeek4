import importlib

def test_unique_values():
    mod = importlib.import_module("q_10")
    assert hasattr(mod, "unique_values")
    s = mod.unique_values([1,2,2,3,1,4])
    assert s == {1,2,3,4}
