from pathlib import Path
from streamlit.testing.v1 import AppTest


def test_interface_streamlit():
    app_path = Path(__file__).resolve().parent.parent / "app.py"
    at = AppTest.from_file(str(app_path)).run()
    assert not at.exception