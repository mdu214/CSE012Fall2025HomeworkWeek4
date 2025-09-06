import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q3 = importlib.import_module("q3")

def test_generate_squares():
    assert q3.generate_squares() == [i**2 for i in range(1, 21)]
