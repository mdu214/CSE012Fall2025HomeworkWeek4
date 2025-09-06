import sys, os, importlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

q5 = importlib.import_module("q5")

def test_create_city_data():
    data = q5.create_city_data()
    assert isinstance(data, dict)
    assert len(data) == 3
