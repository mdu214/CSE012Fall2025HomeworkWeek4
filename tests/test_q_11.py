import importlib

def test_set_ops():
    mod = importlib.import_module("q_11")
    assert hasattr(mod, "set_ops")
    u, i, d = mod.set_ops({1,2,3},{3,4,5})
    assert u == {1,2,3,4,5}
    assert i == {3}
    assert d == {1,2}
