import cv2
import mediapipe as mp
import numpy as np
import time
import math

class Button:
    def __init__(self, pos, text, size=[85, 85]):
        self.pos = pos
        self.size = size
        self.text = text

def draw_all(frame, buttons):
    for button in buttons:
        x, y = button.pos
        w, h = button.size
        # Draw key background
        cv2.rectangle(frame, (x, y), (x + w, y + h), (175, 0, 175), cv2.FILLED)
        cv2.putText(frame, button.text, (x + 15, y + 60),
                    cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)
    return frame

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

keys = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
    ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]
]

button_list = []
for i in range(len(keys)):
    for j, key in enumerate(keys[i]):
        button_list.append(Button([100 * j + 50, 100 * i + 50], key))

# Added functional buttons
button_list.append(Button([50, 350], "SPACE", size=[400, 85]))
button_list.append(Button([470, 350], "<", size=[150, 85]))

typed_text = ""
# Counter for non-blocking delay to prevent double-typing
counter = 0

while True:
    success, frame = cap.read()
    if not success:
        break
    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    frame = draw_all(frame, button_list)

    lm_list = []
    if results.multi_hand_landmarks:
        # Focusing on the first hand detected to maintain index stability
        my_hand = results.multi_hand_landmarks[0]
        for id, lm in enumerate(my_hand.landmark):
            h, w, c = frame.shape
            cx, cy = int(lm.x * w), int(lm.y * h)
            lm_list.append([id, cx, cy])
        mp_draw.draw_landmarks(frame, my_hand, mp_hands.HAND_CONNECTIONS)

    if lm_list:
        for button in button_list:
            x, y = button.pos
            w, h = button.size

            # Hover detection (Index finger tip is point 8)
            if x < lm_list[8][1] < x + w and y < lm_list[8][2] < y + h:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), cv2.FILLED)
                cv2.putText(frame, button.text, (x + 15, y + 60),
                            cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)

                # Click detection (Distance between Index tip and Middle tip)
                l = math.hypot(lm_list[8][1] - lm_list[12][1], lm_list[8][2] - lm_list[12][2])
                
                # If distance is small and delay is over
                if l < 30 and counter == 0:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), cv2.FILLED)
                    cv2.putText(frame, button.text, (x + 15, y + 60),
                                cv2.FONT_HERSHEY_PLAIN, 3, (255, 255, 255), 3)
                    
                    if button.text == '<':
                        typed_text = typed_text[:-1]
                    elif button.text == 'SPACE':
                        typed_text += " "
                    else:
                        typed_text += button.text
                    counter = 1

    # Reset counter after a few frames to allow next click
    if counter != 0:
        counter += 1
        if counter > 10: # Adjust this for typing speed
            counter = 0

    # Display result box
    cv2.rectangle(frame, (50, 500), (1200, 600), (175, 0, 175), cv2.FILLED)
    cv2.putText(frame, typed_text, (60, 575), cv2.FONT_HERSHEY_PLAIN, 5, (255, 255, 255), 5)
    
    cv2.imshow("Virtual Keyboard", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()