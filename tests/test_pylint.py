import importlib.util
import subprocess
import sys
import pytest
from pathlib import Path

FILES = [f"q_{i}.py" for i in range(1,16)]

def _has_pylint():
    return importlib.util.find_spec("pylint") is not None

@pytest.mark.skipif(not _has_pylint(), reason="pylint not installed")
@pytest.mark.parametrize("fname", FILES)
def test_pylint(fname):
    # Basic score threshold; empty files will not pass, which is fine for instructors to adjust.
    # You may lower/raise this threshold in Classroom CI.
    proc = subprocess.run([sys.executable, "-m", "pylint", "--score=y", "--disable=C0114,C0116", fname],
                          cwd=Path(__file__).resolve().parent.parent,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = proc.stdout
    # If pylint runs, we at least assert it completed; instructors may change to assert score>=x
    assert "Your code has been rated at" in out
