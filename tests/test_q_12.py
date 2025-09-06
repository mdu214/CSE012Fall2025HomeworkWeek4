import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q12 = importlib.import_module("q12")

def test_remove_duplicates():
    assert q12.remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]
