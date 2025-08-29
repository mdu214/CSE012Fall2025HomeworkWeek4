import importlib

def test_dedupe_with_set():
    mod = importlib.import_module("q_12")
    assert hasattr(mod, "dedupe_with_set")
    out = mod.dedupe_with_set([1,1,2,2,3,4,4,5])
    assert set(out) == {1,2,3,4,5}
    assert len(out) == 5
