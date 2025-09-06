import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q10 = importlib.import_module("q10")

def test_unique_values():
    assert q10.unique_values([1, 2, 2, 3]) == {1, 2, 3}
