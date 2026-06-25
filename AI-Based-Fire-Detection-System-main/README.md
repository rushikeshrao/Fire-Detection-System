# AI-Based Fire Detection System for Blind and Visually Impaired Individuals

## Project Overview

This project is an AI-powered indoor fire detection and alert system specially designed for blind and visually impaired individuals. The system uses deep learning models to detect fire in real time using surveillance camera input and provides instant popup alerts and voice notifications through a mobile application.

Traditional fire detection systems based on smoke and heat sensors often suffer from delayed response and limited coverage. This project improves safety by using vision-based fire detection with advanced deep learning architectures like CDAC-Net and TADFNet.

The system is deployed using FastAPI, MongoDB, and Flutter for real-time monitoring and mobile alert generation.

---

## Features

* Real-time indoor fire detection
* AI-based fire and non-fire classification
* Popup notification alerts
* Voice alert system for visually impaired users
* Mobile application using Flutter
* Backend integration using FastAPI
* MongoDB database for alert storage
* Reduced false positives using temporal modeling
* High accuracy detection using TADFNet model

---

## Technologies Used

### Frontend

* Flutter

### Backend

* FastAPI
* MongoDB

### AI / ML

* Python
* TensorFlow / PyTorch
* CNN
* ConvLSTM
* Transformer
* ConvNeXt Tiny
* Swin Transformer Tiny

### Dataset

* Fire Detection Dataset from Kaggle

---

## Models Used

### Base Model

EFDBVC-AIDCNN

### Improved Models

* CDAC-Net (Cross-Scale Dual Attention Convolutional Network)
* TADFNet (Temporal Attention Dual Fusion Network)

### Final Accuracy

| Model         | Accuracy |
| ------------- | -------: |
| EFDBVC-AIDCNN |   96.60% |
| CDAC-Net      |   98.79% |
| TADFNet       |   99.39% |

---

## System Workflow

1. Camera captures real-time indoor frames
2. Images are preprocessed
3. TADFNet model detects fire presence
4. Fire confirmation is done using temporal smoothing
5. Alert sent to FastAPI backend
6. Data stored in MongoDB
7. Flutter mobile app fetches alert
8. Popup + voice alert generated for the user

---

## Note

Model weight files (.pth) are not uploaded to GitHub because GitHub has file size limitations. The trained model is stored locally for deployment and testing.

---

## Future Enhancements

* Smoke detection integration
* IoT sensor support
* Emergency contact auto-calling
* GPS-based rescue location sharing
* Smart wearable device integration

---

## Conclusion

This project improves indoor safety for blind and visually impaired users by combining deep learning, mobile deployment, and assistive alert systems. The proposed TADFNet model provides highly accurate fire detection and supports practical real-time deployment for safety-critical environments.
