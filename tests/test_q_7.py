import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q7 = importlib.import_module("q7")

def test_extract_dict_parts():
    d = {"a": 1, "b": 2}
    keys, values, items = q7.extract_dict_parts(d)
    assert keys == ["a", "b"]
    assert values == [1, 2]
    assert items == [("a", 1), ("b", 2)]
