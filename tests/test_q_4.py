import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q4 = importlib.import_module("q4")

def test_describe_student():
    student = {"name": "Alice", "age": 20, "major": "CS"}
    result = q4.describe_student(student)
    assert isinstance(result, str)
    assert "Alice" in result
