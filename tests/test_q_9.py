import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q9 = importlib.import_module("q9")

def test_demonstrate_immutability():
    result = q9.demonstrate_immutability()
    assert isinstance(result, str)
    assert "TypeError" in result or "cannot" in result.lower()
