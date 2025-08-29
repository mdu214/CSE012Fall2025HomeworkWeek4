import importlib

def test_zero_negatives():
    mod = importlib.import_module("q_2")
    assert hasattr(mod, "zero_negatives"), "Define function zero_negatives(nums)"
    assert mod.zero_negatives([1,-2,3,-4,0]) == [1,0,3,0,0]
