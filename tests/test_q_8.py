import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q8 = importlib.import_module("q8")

def test_favorite_colors():
    result = q8.favorite_colors()
    assert isinstance(result, tuple)
    assert len(result) == 3
