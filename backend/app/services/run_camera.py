import cv2
import torch
import requests
import time
import numpy as np
from app.ai.tadfnet_model import TADFNet

# ================= CONFIG =================
MODEL_PATH = "models/tadfnet.pth"
ALERT_API = "http://127.0.0.1:8000/create-alert"
CONFIDENCE_THRESHOLD = 0.92
ALERT_COOLDOWN = 10
FRAMES_CONFIRMATION = 8   # fire must appear in 8 consecutive frames
# ==========================================

# Load Model
print("Loading model...")
model = TADFNet(num_classes=2)
model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
model.eval()
print("Model loaded successfully")

# Open Camera
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

last_alert_time = 0
fire_counter = 0


def send_alert():
    try:
        response = requests.post(
            ALERT_API,
            json={
                "latitude": 17.385,
                "longitude": 78.486,
                "accident_type": "fire"   # ⚠ must match AlertCreate schema
            }
        )

        print("Alert response:", response.status_code, response.text)

    except Exception as e:
        print("Error sending alert:", e)


while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ===== Preprocess Image =====
    img = cv2.resize(frame, (224, 224))
    img = img.astype(np.float32) / 255.0
    img = np.transpose(img, (2, 0, 1))
    img = torch.tensor(img).unsqueeze(0)

    # ===== Prediction =====
    with torch.no_grad():
        output = model(img)
        probs = torch.softmax(output, dim=1)

        # class index 1 = FIRE (assuming [0=non-fire, 1=fire])
        fire_prob = probs[0][1].item()

    # ===== Display Confidence =====
    cv2.putText(frame, f"Fire Confidence: {fire_prob:.2f}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2)

    # ===== Fire Confirmation Logic =====
    if fire_prob > CONFIDENCE_THRESHOLD:
        fire_counter += 1
    else:
        fire_counter = 0

    # Confirm only after consecutive frames
    if fire_counter >= FRAMES_CONFIRMATION:

        cv2.putText(frame, "🔥 FIRE CONFIRMED!",
                    (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    (0, 0, 255),
                    3)

        current_time = time.time()

        if current_time - last_alert_time > ALERT_COOLDOWN:
            print("🔥 Fire confirmed. Sending alert...")
            send_alert()
            last_alert_time = current_time

        fire_counter = 0  # reset after alert

    cv2.imshow("Fire Detection Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()