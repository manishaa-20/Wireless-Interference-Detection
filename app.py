import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="SignalGuard | Wireless Interference Monitor", page_icon="📡", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#0b1020;color:#e8eefc}
.block-container{padding-top:2rem;max-width:1450px}
[data-testid="stSidebar"]{background:#0e1729;border-right:1px solid #26344c}
.hero{background:linear-gradient(115deg,#172b4d,#173b52 55%,#173b42);border:1px solid #31536c;border-radius:22px;padding:28px 30px;margin-bottom:22px}
.eyebrow{color:#7dd3fc;letter-spacing:2px;font-size:11px;font-weight:700}
.hero h1{font-family:'Space Grotesk',sans-serif;color:#f8fbff;font-size:35px;margin:8px 0}
.hero p{color:#c5d5e8;margin:0}
.metric{background:linear-gradient(145deg,#151f35,#111a2d);border:1px solid #273650;border-radius:16px;padding:17px;min-height:108px}
.metric-label{color:#91a4c2;font-size:12px;text-transform:uppercase;letter-spacing:1px}
.metric-value{color:#f5f8ff;font-size:27px;font-weight:700;margin-top:8px}
.metric-note{color:#6ee7b7;font-size:11px}
.panel{background:#111a2d;border:1px solid #273650;border-radius:16px;padding:16px}
.section-title{font-size:20px;font-weight:700;color:#eef5ff;margin:18px 0 8px}
</style>
""", unsafe_allow_html=True)

def make_signal(n, scenario, noise):
    rng = np.random.default_rng(42)
    i = np.arange(n)
    y = .85*np.sin(2*np.pi*.075*i)
    if scenario == "Interference present":
        y += .58*np.sin(2*np.pi*.215*i) + .34*np.sin(2*np.pi*.325*i)
    if scenario == "High noise":
        noise *= 2.4
    return y + rng.normal(0, noise, n)

with st.sidebar:
    st.markdown("## 📡 SignalGuard")
    st.caption("Wireless spectrum intelligence")
    st.markdown("---")
    scenario = st.selectbox("Signal scenario", ["Normal signal", "Interference present", "High noise"])
    samples = st.select_slider("Sample count", [512,1024,2048,4096,8192], value=2048)
    noise = st.slider("Noise level", .01, .80, .15, .01)
    threshold = st.slider("Peak threshold", .05, 1.0, .45, .05)
    run = st.button("⚡ Run signal analysis", type="primary", use_container_width=True)

if "result" not in st.session_state or run:
    st.session_state.result = {
        "x": make_signal(samples, scenario, noise),
        "scenario": scenario, "samples": samples, "threshold": threshold,
        "time": datetime.now().strftime("%d %b %Y, %I:%M:%S %p")
    }

r = st.session_state.result
x = r["x"]
windowed = x*np.hanning(len(x))
spec = np.abs(np.fft.rfft(windowed))**2
freq = np.fft.rfftfreq(len(x), d=1.0)
power_db = 10*np.log10(spec+1e-12)
strong = int(np.sum(spec/(spec.max()+1e-12) > r["threshold"]))
rms = float(np.sqrt(np.mean(x**2)))
noise_est = float(np.std(x))
alert = r["scenario"] == "Interference present" or (r["scenario"] == "High noise" and noise_est > .35)

st.markdown("""
<div class="hero">
 <div class="eyebrow">ECE MINI PROJECT · RF SIGNAL ANALYTICS</div>
 <h1>Wireless Interference Detection</h1>
 <p>Monitor signal behaviour, inspect frequency components and identify potential interference patterns.</p>
</div>""", unsafe_allow_html=True)

a,b,c = st.columns(3)
a.markdown(f"<div class='panel'><small>ANALYSIS SCENARIO</small><br><b>{r['scenario']}</b><br><small>{r['time']}</small></div>",unsafe_allow_html=True)
b.markdown(f"<div class='panel'><small>DETECTION STATUS</small><br><b style='color:{'#fb7185' if alert else '#6ee7b7'}'>{'⚠ Potential interference' if alert else '✓ No pattern detected'}</b><br><small>Rule-based demo assessment</small></div>",unsafe_allow_html=True)
c.markdown(f"<div class='panel'><small>SAMPLE WINDOW</small><br><b>{r['samples']:,} samples</b><br><small>Normalized frequency axis</small></div>",unsafe_allow_html=True)

st.markdown("<div class='section-title'>Signal overview</div>",unsafe_allow_html=True)
cols = st.columns(4)
for col,(label,value,note) in zip(cols,[("Signal RMS",f"{rms:.3f}","Amplitude"),("Noise estimate",f"{noise_est:.3f}","Standard deviation"),("Strong spectral bins",str(strong),"Above threshold"),("Peak threshold",f"{r['threshold']:.2f}","Relative power")]):
    col.markdown(f"<div class='metric'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>",unsafe_allow_html=True)

st.markdown("<div class='section-title'>Signal visualisation</div>",unsafe_allow_html=True)
left,right = st.columns(2)
with left:
    st.markdown("**01 / Time-domain waveform**")
    fig,ax=plt.subplots(figsize=(7,3))
    fig.patch.set_facecolor("#111a2d"); ax.set_facecolor("#111a2d")
    ax.plot(np.arange(min(len(x),600)),x[:600],color="#38bdf8",lw=1)
    ax.set_xlabel("Sample index"); ax.set_ylabel("Amplitude"); ax.grid(alpha=.2)
    ax.tick_params(colors="#a9bad3")
    st.pyplot(fig); plt.close(fig)
with right:
    st.markdown("**02 / Frequency spectrum (FFT)**")
    fig,ax=plt.subplots(figsize=(7,3))
    fig.patch.set_facecolor("#111a2d"); ax.set_facecolor("#111a2d")
    ax.plot(freq,power_db,color="#a78bfa",lw=1)
    ax.set_xlabel("Normalized frequency"); ax.set_ylabel("Relative power (dB)"); ax.grid(alpha=.2)
    ax.tick_params(colors="#a9bad3")
    st.pyplot(fig); plt.close(fig)

st.markdown("<div class='section-title'>Analysis report</div>",unsafe_allow_html=True)
report=pd.DataFrame([
 ["Scenario",r["scenario"]],["Number of samples",r["samples"]],["Signal RMS",round(rms,4)],
 ["Noise estimate (std)",round(noise_est,4)],["Strong spectral bins",strong],
 ["Assessment","Potential interference pattern" if alert else "No pattern detected"],["Analysis time",r["time"]]
],columns=["Parameter","Result"])
st.dataframe(report,use_container_width=True,hide_index=True)
st.download_button("⬇ Download analysis report (CSV)",report.to_csv(index=False).encode(), "wireless_interference_report.csv","text/csv")
st.markdown("---")
st.markdown("<center><small>SignalGuard · ECE Mini Project · Python + Streamlit<br>Educational simulation only — live RF monitoring requires compatible SDR hardware and validated measurements.</small></center>",unsafe_allow_html=True)
