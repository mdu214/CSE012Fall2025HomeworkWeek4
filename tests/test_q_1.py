import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q1 = importlib.import_module("q1")

def test_favorite_foods_sorted():
    foods = ["pizza", "sushi", "tacos", "ramen", "ice cream"]
    assert q1.favorite_foods_sorted(foods) == sorted(foods)
