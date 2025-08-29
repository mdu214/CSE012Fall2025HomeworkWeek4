import importlib

def test_demonstrate_tuple_immutability():
    mod = importlib.import_module("q_9")
    assert hasattr(mod, "demonstrate_tuple_immutability")
    msg = mod.demonstrate_tuple_immutability()
    assert isinstance(msg, str)
    assert "TypeError" in msg or "immutable" in msg.lower()
