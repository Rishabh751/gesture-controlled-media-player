import cv2 as cv
import mediapipe as mp
import pyautogui
import numpy as np
import time

# --- INITIALIZATION ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

# Styles for drawing (Optional, but looks nice)
landmark_style = mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=5)
connection_style = mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=4, circle_radius=2)

cap = cv.VideoCapture(0)
framewidth = 640
frameheight = 480

last_action_time = 0
cooldown_period = 1 

while True:
    success, frame = cap.read()
    if not success:
        break
    
    frame = cv.resize(frame, (framewidth, frameheight))
    mirrored_frame = cv.flip(frame, 1)
    h, w, _ = mirrored_frame.shape
    rgb_frame = cv.cvtColor(mirrored_frame, cv.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(mirrored_frame, hand_landmarks, mp_hands.HAND_CONNECTIONS, landmark_style, connection_style)

            # --- 1. GET ALL NECESSARY LANDMARKS ---
            # Thumb
            thumb_tip = hand_landmarks.landmark[4]
            # Index
            index_mcp = hand_landmarks.landmark[5]  # Knuckle
            index_tip = hand_landmarks.landmark[8]  # Tip
            # Middle
            middle_mcp = hand_landmarks.landmark[9]
            middle_tip = hand_landmarks.landmark[12]
            # Ring
            ring_mcp = hand_landmarks.landmark[13]
            ring_tip = hand_landmarks.landmark[16]
            # Pinky
            pinky_mcp = hand_landmarks.landmark[17]
            pinky_tip = hand_landmarks.landmark[20]

            # --- 2. CALCULATE PINCH DISTANCE (For later use) ---
            # Convert thumb/index to pixels
            thumb_pixel = (int(thumb_tip.x * w), int(thumb_tip.y * h))
            index_pixel = (int(index_tip.x * w), int(index_tip.y * h))
            distance = np.sqrt((thumb_pixel[0] - index_pixel[0])**2 + (thumb_pixel[1] - index_pixel[1])**2)

            current_time = time.time()
            
            # --- 3. CHECK GESTURES ---
            
            # GESTURE 1: FIST (Mute)
            # Logic: Are all tips BELOW (greater Y value) their knuckles?
            if (index_tip.y > index_mcp.y and 
                middle_tip.y > middle_mcp.y and 
                ring_tip.y > ring_mcp.y and 
                pinky_tip.y > pinky_mcp.y):
                
                if (current_time - last_action_time) > cooldown_period:
                    pyautogui.press('volumemute')
                    print("Action: Mute")
                    last_action_time = current_time

            # GESTURE 2: PINCH (Play/Pause)
            # We use 'elif' so we don't accidentally pinch while making a fist
            elif distance < 30:
                if (current_time - last_action_time) > cooldown_period:
                    pyautogui.press('space')
                    print("Action: Play/Pause")
                    last_action_time = current_time

    cv.imshow("Gesture Controller", mirrored_frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()