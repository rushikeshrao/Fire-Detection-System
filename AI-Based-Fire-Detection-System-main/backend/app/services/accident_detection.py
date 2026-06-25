import torch
from torchvision import transforms
from app.ai.tadfnet_model import TADFNet
from app.models.alert_model import AlertModel
from app.services.notification_service import find_nearby_users
from app.config import MODEL_PATH
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from app.ai.tadfnet_model import TADFNet

class AccidentDetectionService:

    def __init__(self):

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        self.model = TADFNet(num_classes=3)
        self.model.load_state_dict(
            torch.load(MODEL_PATH, map_location=self.device)
        )
        self.model.to(self.device)
        self.model.eval()

        self.transform = transforms.Compose([
            transforms.ToPILImage(),
            transforms.Resize((224, 224)),
            transforms.ToTensor()
        ])

        self.classes = ["normal", "accident", "fire"]

    def predict(self, frame):

        image = self.transform(frame).unsqueeze(0).to(self.device)

        with torch.no_grad():
            outputs = self.model(image)
            predicted = torch.argmax(outputs, 1)

        return self.classes[predicted.item()]

    def detect_and_alert(self, frame, latitude, longitude):

        label = self.predict(frame)

        if label in ["accident", "fire"]:

            AlertModel.create(latitude, longitude, label)
            nearby = find_nearby_users((latitude, longitude))

            return True, label, nearby

        return False, label, []