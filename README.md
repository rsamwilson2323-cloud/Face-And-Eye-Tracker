# 👁️ Face and Eye Tracker (Computer Vision)

Face and Eye Tracker is a real-time computer vision system built using **Python 🐍, OpenCV 🎥, and MediaPipe 🧠**.

The system uses a webcam to detect faces and track important **eye landmarks** using MediaPipe Face Mesh. It draws facial mesh connections and highlights eye points in real time for visualization and analysis.

---

# ✨ Features

👤 **Face Detection**

* Detects multiple faces in real time using MediaPipe

🧠 **Face Mesh Mapping**

* Draws detailed **facial mesh connections** across the detected face

👁 **Eye Landmark Tracking**

* Highlights important **eye landmarks** for both eyes

📷 **Real-Time Webcam Processing**

* Processes frames directly from the system webcam

🎯 **Multiple Face Support**

* Can track **up to 5 faces simultaneously**

---

# 📂 Project Structure

```
Face-And-Eye-Tracker
│
├── face_eye_tracker.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```
git clone https://github.com/rsamwilson2323-cloud/Face-And-Eye-Tracker.git
cd Face-And-Eye-Tracker
```

---

## 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# 📦 Requirements

Main libraries used:

```
opencv-python
mediapipe
```

---

# ▶️ Usage

Run the program using:

```
python face_eye_tracker.py
```

📷 The webcam will start automatically and begin detecting faces.

To stop the program:

**Press ENTER ⏎**

---

# 🧠 How It Works

👤 **Face Detection**

MediaPipe detects faces from the webcam feed.

🧠 **Face Mesh**

468 facial landmarks are generated and connected to create a full facial mesh.

👁 **Eye Landmark Detection**

Specific landmark indices are used to highlight **left and right eye points**.

🎥 **Real-Time Visualization**

OpenCV displays the processed video frame with mesh connections and eye points.

---

# 📸 Example Output

```
Face Mesh: ACTIVE
Eye Tracking: ACTIVE
Faces Detected: 1
```

---

# 🚀 Future Improvements

👁 Eye blink detection  
😴 Drowsiness detection system  
🎯 Head pose estimation  
📊 Face tracking analytics  
🤖 Integration with driver monitoring systems  

---

# ⚠️ Disclaimer

This project is intended for **educational and research purposes only**.

---

# 👨‍💻 Author

**Sam Wilson**

🌐 GitHub  
https://github.com/rsamwilson2323-cloud

💼 LinkedIn  
https://www.linkedin.com/in/sam-wilson-14b554385

---

# 📜 License

This project is licensed under the **MIT License**.
