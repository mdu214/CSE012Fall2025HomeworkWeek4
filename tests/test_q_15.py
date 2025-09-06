import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q15 = importlib.import_module("q15")

def test_generate_matrix():
    matrix = q15.generate_matrix()
    assert matrix == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
