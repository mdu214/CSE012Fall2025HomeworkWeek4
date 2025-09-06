import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q2 = importlib.import_module("q2")

def test_replace_negatives():
    assert q2.replace_negatives([1, -2, 3, -4]) == [1, 0, 3, 0]
