from pathlib import Path


def test_readme_mentions_streamlit_and_model():
    root = Path(__file__).resolve().parent.parent / 'ipl-win-probability-predictor-main'
    readme = (root / 'README.md').read_text(encoding='utf8').lower()
    assert 'streamlit' in readme
    assert 'pipe.pkl' in readme
