import importlib

def test_word_lengths():
    mod = importlib.import_module("q_14")
    assert hasattr(mod, "word_lengths")
    d = mod.word_lengths(["hello","world","!"])
    assert d == {"hello":5,"world":5,"!":1}
