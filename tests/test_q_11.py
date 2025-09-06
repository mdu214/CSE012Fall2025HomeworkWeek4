import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q11 = importlib.import_module("q11")

def test_set_operations():
    a = {1, 2, 3}
    b = {2, 3, 4}
    union, intersection, difference = q11.set_operations(a, b)
    assert union == {1, 2, 3, 4}
    assert intersection == {2, 3}
    assert difference == {1}
