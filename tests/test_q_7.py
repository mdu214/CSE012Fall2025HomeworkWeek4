import importlib

def test_dict_views():
    mod = importlib.import_module("q_7")
    assert hasattr(mod, "dict_views")
    keys, values, items = mod.dict_views({"a":1,"b":2})
    assert set(keys) == {"a","b"}
    assert set(values) == {1,2}
    assert set(items) == {("a",1),("b",2)}
