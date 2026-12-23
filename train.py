# Run this in Google Colab (Runtime > Change runtime type > GPU)
# First: !pip install ultralytics
from ultralytics import YOLO

model = YOLO("yolo11n.pt")  # small pretrained model
model.train(data="construction-ppe.yaml", epochs=50, imgsz=640)  # dataset downloads itself
# When done, download runs/detect/train/weights/best.pt and keep it next to app.py
