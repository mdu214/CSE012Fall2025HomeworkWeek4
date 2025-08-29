import importlib

def test_describe_student():
    mod = importlib.import_module("q_4")
    assert hasattr(mod, "describe_student")
    s = {"name":"Ana","age":20,"major":"CS"}
    txt = mod.describe_student(s)
    assert isinstance(txt, str)
    for k in ("Ana","20","CS"):
        assert k in txt
