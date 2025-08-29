import importlib

def test_matrix_3x3():
    mod = importlib.import_module("q_15")
    assert hasattr(mod, "matrix_3x3")
    m = mod.matrix_3x3()
    assert isinstance(m, list) and all(isinstance(r, list) for r in m)
    assert m == [[1,2,3],[4,5,6],[7,8,9]]
