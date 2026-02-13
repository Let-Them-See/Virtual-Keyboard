Virtual Keyboard 🖐️⌨️
A real-time virtual keyboard application that uses Computer Vision to allow users to type by hovering their fingers in front of a webcam. Built with OpenCV and MediaPipe.
✨ Features
Touchless Typing: Use hand gestures to interact with a virtual UI.
Hand Tracking: Real-time detection using MediaPipe's high-fidelity hand landmark model.
Visual Feedback: * Purple: Idle state.Green: Hovering over a key.
Red: Key pressed (Index and Middle finger pinch).Functional Keys: Includes a working Backspace (<) and SPACE bar.
Anti-Double-Tap: Built-in frame counter to prevent accidental duplicate characters.
🛠️ Installation1. 
Clone the repository 
1. gitclone https://github.com/Let-Them-See/Virtual-Keyboard.git
cd Virtual-Keyboard
2. Set up a Virtual Environment (Recommended) 
python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
# Activate on Mac/Linux:
source .venv/bin/activate
3. Install Dependencies
pip install opencv-python mediapipe numpy
🚀 How to Use
Run the script:
python virtual_keyboard.py
To Hover: Move your Index Finger over a key (it will turn Green).
To Click: Bring your Index Finger and Middle Finger close together (it will turn Red and type the letter).
To Exit: Press q on your physical keyboard.
🔍 How it WorksThe system tracks 21 hand landmarks. 
Specifically, it monitors:Landmark 8: Index Finger Tip (used for cursor position).
Landmark 12: Middle Finger Tip (used to calculate distance for "clicking").
When the Euclidean distance ($l = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$) between these two tips falls below a threshold (30 pixels), a "click" event is triggered.