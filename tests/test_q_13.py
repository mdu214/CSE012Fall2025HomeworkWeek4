import importlib
def test_count_iterable():
    mod = importlib.import_module("q_13")
    assert hasattr(mod, "count_iterable")
    assert mod.count_iterable([1,2,3]) == 3
    assert mod.count_iterable((1,2,3,4)) == 4
    assert mod.count_iterable({1,2}) == 2
    gen = (x for x in range(7))
    assert mod.count_iterable(gen) == 7
