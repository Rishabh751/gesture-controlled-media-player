# Gesture-Controlled Media Player

A real-time computer vision application that lets you control media playback and system audio hands-free using your webcam. Built with Python, OpenCV, MediaPipe, and PyAutoGUI, it tracks 21 hand landmarks in real time and maps hand gestures to native keyboard and media controls.

## Features

- **Real-Time Hand Tracking:** Uses MediaPipe Hands (`min_detection_confidence=0.7`, `min_tracking_confidence=0.7`) to detect and draw hand landmarks and skeletal connections live.
- **Mirrored Webcam Feed:** Displays a horizontally flipped `640x480` camera feed for natural, mirror-like interaction.
- **Debounced Gesture Execution:** Built-in 1-second cooldown period between actions to prevent accidental rapid-fire triggers.
- **Universal Media Compatibility:** Simulates OS-level key presses via PyAutoGUI, working across YouTube, VLC, Spotify, and local media players.

## Supported Gestures

| Gesture | Detection Logic | Key Triggered | Action |
| :--- | :--- | :--- | :--- |
| **Closed Fist** | Index, middle, ring, and pinky tips positioned below their respective MCP knuckles | `volumemute` | Mute / Unmute Audio |
| **Thumb–Index Pinch** | Euclidean pixel distance between thumb tip (landmark `4`) and index tip (landmark `8`) is less than `30 px` | `space` | Play / Pause Media |

> **Note:** Fist detection takes priority over pinch detection (`if / elif` logic) to avoid triggering Play/Pause while closing your hand into a fist.

## Tech Stack

- **Language:** Python 3.x
- **Computer Vision:** OpenCV (`opencv-python`)
- **Hand Landmark Detection:** MediaPipe (`mediapipe`)
- **Math & Distance Calculation:** NumPy (`numpy`)
- **System Input Automation:** PyAutoGUI (`pyautogui`)

## Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/Rishabh751/gesture-controlled-media-player.git](https://github.com/Rishabh751/gesture-controlled-media-player.git)
cd gesture-controlled-media-player
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python Gesture_Controller.py
```

- Keep your target media player window focused for the `space` (Play/Pause) gesture.
- Press **`q`** while the **Gesture Controller** window is active to quit and release the webcam.

## Configuration

Tune sensitivity directly inside `Gesture_Controller.py`:
- `cooldown_period = 1` — Delay (in seconds) between consecutive gesture triggers.
- `distance < 30` — Pixel threshold for the thumb–index pinch gesture.
- `cv.VideoCapture(0)` — Change `0` to `1` if using an external webcam.

## Planned Improvements

- Continuous volume control mapped to thumb–index pinch distance
- Next / Previous track switching via swipe or multi-finger gestures
- On-screen HUD showing active gesture and cooldown status
