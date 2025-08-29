import importlib

def test_favorite_colors():
    mod = importlib.import_module("q_8")
    assert hasattr(mod, "favorite_colors")
    t = mod.favorite_colors()
    assert isinstance(t, tuple) and len(t) == 3
