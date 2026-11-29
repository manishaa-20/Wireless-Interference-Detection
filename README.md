# 📡 Wireless Interference Detection System

SignalGuard is an ECE mini-project prototype built with Python and Streamlit.

## Features
- Polished dark dashboard
- Simulated normal, interference and high-noise scenarios
- Time-domain waveform and FFT frequency spectrum
- Signal RMS, noise estimate and configurable threshold
- CSV analysis report download

## Project structure
```text
app.py
requirements.txt
README.md
.gitignore
.streamlit/config.toml
data/sample_signal.csv
```

## Run locally (Windows)
```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL shown in the terminal, usually http://localhost:8501.

## Upload to GitHub
Create a new GitHub repository. Open this folder in VS Code, then run:
```bash
git init
git add .
git commit -m "Initial commit - Wireless Interference Detection System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/wireless-interference-detection.git
git push -u origin main
```
Replace `YOUR-USERNAME` and use the repository URL from GitHub.

## Publish as a live website
GitHub stores your code; to publish the Streamlit app, sign in to Streamlit Community Cloud with GitHub, select **Create app**, choose this repository, branch `main`, main file `app.py`, then deploy.

## Important limitation
This starter app uses simulated samples. It demonstrates signal analysis but does not measure live radio-frequency activity or identify a real interferer. Real monitoring requires a compatible SDR receiver (for example, RTL-SDR), calibrated measurements and validation with known test signals. Follow local radio regulations.

## Technologies
Python · Streamlit · NumPy · Pandas · Matplotlib · FFT
