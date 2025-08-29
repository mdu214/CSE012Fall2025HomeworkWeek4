import importlib

def test_squares_1_to_20():
    mod = importlib.import_module("q_3")
    assert hasattr(mod, "squares_1_to_20")
    res = mod.squares_1_to_20()
    assert isinstance(res, list)
    assert res[:5] == [1,4,9,16,25]
    assert res[-1] == 400 and len(res) == 20
