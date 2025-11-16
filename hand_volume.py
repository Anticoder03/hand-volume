import cv2
import mediapipe as mp
import math
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Setup volume interface
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume_ctrl = cast(interface, POINTER(IAudioEndpointVolume))

# Get volume range
min_vol, max_vol = volume_ctrl.GetVolumeRange()[:2]

# Mediapipe hand setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Open camera
cap = cv2.VideoCapture(0)

def calc_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

while True:
    success, img = cap.read()
    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(img_rgb)

    if result.multi_hand_landmarks:
        for hand_landmark in result.multi_hand_landmarks:
            lm_list = []
            for id, lm in enumerate(hand_landmark.landmark):
                h, w, _ = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((cx, cy))

            # Get thumb tip and index tip
            thumb_tip = lm_list[4]
            index_tip = lm_list[8]

            # Draw landmarks & line between tips
            cv2.circle(img, thumb_tip, 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, index_tip, 10, (255, 0, 255), cv2.FILLED)
            cv2.line(img, thumb_tip, index_tip, (255, 0, 255), 2)

            # Distance between fingers
            length = calc_distance(thumb_tip, index_tip)
            # print(f"Distance: {length}")

            # Convert length to volume level (volume_ctrl expects value in dB)
            vol = min_vol + (length / 150) * (max_vol - min_vol)
            vol = max(min_vol, min(vol, max_vol))  # Clamp it
            # print(vol)
            volume_ctrl.SetMasterVolumeLevel(vol, None)

            # Show volume percentage
            vol_percent = int((vol - min_vol) / (max_vol - min_vol) * 100)
            cv2.putText(img, f'Vol: {vol_percent}%', (20, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            # print(f"Volume: {vol_percent}%")

            # Draw volume bar
            cv2.rectangle(img, (20, 80), (20 + vol_percent * 2, 120), (0, 255, 0), -1)
            cv2.rectangle(img, (20, 80), (220, 120), (255, 255, 255), 2)

            mp_draw.draw_landmarks(img, hand_landmark, mp_hands.HAND_CONNECTIONS)

    cv2.imshow(" Volume Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
