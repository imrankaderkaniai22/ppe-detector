from collections import Counter
from datetime import datetime
from pathlib import Path

import streamlit as st
from PIL import Image
from ultralytics import YOLO

st.title("PPE Detector")
MODEL = Path(__file__).with_name("best.pt")
if not MODEL.exists():
    st.error("best.pt not found. Train with train.py and put best.pt in this folder.")
    st.stop()

model = st.cache_resource(YOLO)(str(MODEL))
conf = st.slider("Confidence", 0.1, 0.9, 0.4)
file = st.file_uploader("Upload a site photo", type=["jpg", "jpeg", "png"])

if file:
    result = model.predict(Image.open(file).convert("RGB"), conf=conf)[0]
    st.image(result.plot()[..., ::-1])  # BGR to RGB

    count = Counter(result.names[int(c)] for c in result.boxes.cls)
    people, helmets, vests = count["Person"], count["helmet"], count["vest"]
    issues = {k: v for k, v in count.items() if k.startswith("no_")}
    if people > vests and "no_vest" not in issues:
        issues["vest not detected (please check)"] = people - vests

    st.subheader("Report")
    st.write(f"People: {people} | Helmets: {helmets} | Vests: {vests}")
    lines = [f"PPE report - {datetime.now():%d-%m-%Y %H:%M}", f"Photo: {file.name}",
             f"People: {people}, Helmets: {helmets}, Vests: {vests}"]
    lines += [f"{k}: {v}" for k, v in issues.items()] or ["No issues detected"]
    if issues:
        st.warning("\n\n".join(f"{k}: {v}" for k, v in issues.items()))
    else:
        st.info("No issues detected. Still verify manually.")
    st.download_button("Download report", "\n".join(lines), "ppe_report.txt")
