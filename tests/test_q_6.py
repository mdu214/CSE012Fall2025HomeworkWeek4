import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q6 = importlib.import_module("q6")

def test_cube_map():
    assert q6.cube_map() == {i: i**3 for i in range(1, 11)}
