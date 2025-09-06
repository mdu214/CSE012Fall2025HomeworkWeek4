import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q14 = importlib.import_module("q14")

def test_word_lengths():
    words = ["apple", "banana"]
    assert q14.word_lengths(words) == {"apple": 5, "banana": 6}
