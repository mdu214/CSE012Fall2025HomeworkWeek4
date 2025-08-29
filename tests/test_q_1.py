import importlib
import types

def test_q1_exists():
    mod = importlib.import_module("q_1")
    assert isinstance(mod, types.ModuleType)

def test_sort_foods_contract():
    mod = importlib.import_module("q_1")
    # students should implement: sort_foods(foods: list) -> list
    assert hasattr(mod, "sort_foods"), "Define function sort_foods(foods)"
    res = mod.sort_foods(["pizza","apple","taco","banana","sushi"])
    assert res == ["apple","banana","pizza","sushi","taco"]
