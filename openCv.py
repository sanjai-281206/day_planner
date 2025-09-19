import cv2
import mediapipe as mp
import serial
import time

# -------------------- SERIAL SETUP --------------------
# Change COM port and baudrate to match Arduino
arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)  # wait for Arduino to reset

# -------------------- HAND DETECTION SETUP --------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

def count_fingers(hand_landmarks):
    """
    Simple function to detect gesture: thumb+index extended = 1, fist = 0
    """
    tips_ids = [4, 8]  # thumb tip, index tip
    fingers = []

    # For simplicity, only consider y-axis of tips vs lower joint
    if hand_landmarks.landmark[tips_ids[0]].y < hand_landmarks.landmark[tips_ids[0]-2].y:
        fingers.append(1)
    else:
        fingers.append(0)

    if hand_landmarks.landmark[tips_ids[1]].y < hand_landmarks.landmark[tips_ids[1]-2].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Gesture logic: index finger up = "1", fist = "0"
    if fingers == [0, 1]:
        return "1"
    elif fingers == [0, 0]:
        return "0"
    else:
        return None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror image
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    gesture = None
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)
            gesture = count_fingers(handLms)

    if gesture:
        arduino.write(gesture.encode())  # send '1' or '0'
        print("Sent to Arduino:", gesture)

    cv2.imshow("Hand Gesture Control", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
