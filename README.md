

# 🔊 Hand Gesture Volume Control

Control your **system volume** using only your **hand gestures**, powered by **OpenCV**, **Mediapipe**, and **Pycaw**.

Pinch your **thumb and index finger** closer or farther apart to **decrease or increase volume** — just like magic, but geekier. 😄

---

## 🚀 Features

* 🖐️ Real-time hand tracking using Mediapipe
* 🔊 Control **Windows system volume** using finger distance
* 🎚️ Smooth volume bar and percentage display
* 🎥 Webcam-based — no special hardware needed
* ⚡ Fast, responsive and fun to use

---

## 🛠️ Requirements

Install the required libraries:

```bash
pip install opencv-python mediapipe comtypes pycaw
```

> ⚠️ **Note:**
> Pycaw works only on **Windows**, since it uses Windows Core Audio APIs.

---

## ▶️ How to Run

```bash
python volume_control.py
```

Press **Q** to exit the program.

---

## 🎯 How It Works

### 1️⃣ Hand detection

Mediapipe detects hand landmarks and returns 21 points.

### 2️⃣ We use two landmarks:

* **Thumb tip** → ID **4**
* **Index finger tip** → ID **8**

### 3️⃣ Calculate distance

The distance between thumb & index finger controls volume.

Closer → Lower volume
Farther → Higher volume

### 4️⃣ Map Distance → System Volume

Using Pycaw:

```
min_vol → max_vol  (system dB range)
```

### 5️⃣ Display UI

* Shows volume percentage
* Shows dynamic volume bar
* Shows the line between thumb & index finger

---

## 📁 File Overview

### `volume_control.py`

* Camera input
* Mediapipe hand tracking
* Finger distance calculation
* Volume mapping & setting
* UI drawing




---

## 💡 Future Upgrades

If you want to push this further:

* Add gesture for **mute/unmute**
* Add gesture for **play/pause music**
* Add **hand switch** (left/right)
* Create a **UI panel** with volume history
* Add pose smoothing for stability


