# IPL Win Probability Predictor

A small Streamlit app that predicts the win probability for an IPL match given match state (batting team, bowling team, city, runs/overs/wickets). The app uses a pre-trained scikit-learn pipeline saved as `pipe.pkl`.

**Status:** Minimal prototype — model file (`pipe.pkl`) is required to run the UI. The repository contains the Streamlit app and helper files.

## Requirements
- Python 3.8+
- See `requirements.txt` for Python dependencies (`streamlit`, `pandas`, `numpy`, `sklearn`).

## Run locally (development)

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # PowerShell
# or
.\.venv\Scripts\activate.bat   # cmd.exe
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Place the trained pipeline file `pipe.pkl` in the project folder `ipl-win-probability-predictor-main/` (next to `app.py`). This project does not include the trained model — either train a model yourself or obtain `pipe.pkl` from the original author.

4. Run the Streamlit app:

```bash
streamlit run app.py
```

The UI will open in your browser at the address printed by Streamlit (usually http://localhost:8501).

## Quick notes
- The app file is `app.py` and the model loader expects `pipe.pkl` in the same folder.
- A minimal test and CI workflow were added to verify presence of README metadata and run tests on push.

## Deployment
- The repository includes a `Procfile` and `setup.sh` that can be adapted for Heroku-like deployments. For Streamlit Cloud, follow Streamlit Cloud docs and ensure `pipe.pkl` is available in the deployed project.

## License
This project is provided as-is. Check the original repository for licensing details.
