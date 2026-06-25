import torch
import cv2
from torchvision import transforms
from app.ai.tadfnet_model import TADFNet

model = TADFNet()
model.eval()

transform = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((224,224)),
    transforms.ToTensor()
])

def detect_accident(frame):

    image = transform(frame).unsqueeze(0)

    with torch.no_grad():
        output = model(image)
        prediction = torch.argmax(output)

    if prediction.item() == 1:
        return True

    return False