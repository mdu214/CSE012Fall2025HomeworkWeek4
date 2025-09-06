import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q13 = importlib.import_module("q13")

def test_count_iterable():
    assert q13.count_iterable([1, 2, 3]) == 3
    assert q13.count_iterable((x for x in range(5))) == 5
