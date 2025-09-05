Real-Time Face Recognition with OpenCV & face_recognition

Overview
This project performs **real-time face detection and recognition** using the `face_recognition` library and OpenCV.  
It encodes faces from stored images and matches them against faces detected through a live webcam feed.  

Features
- Detects faces in real time using your webcam.  
- Recognizes and labels known individuals from a stored dataset.  
- Displays bounding boxes and names for identified faces.  
- Labels unidentified people as **"unknown person"**.  

Requirements
- Python 3.x  
- OpenCV  
- face_recognition (requires `dlib`)  
- NumPy  

Install dependencies:
bash
pip install opencv-python face-recognition numpy
