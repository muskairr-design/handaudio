import cv2
import mediapipe as mp

from hand import palm_openness
from sound import SoundEngine
from utils import normalize

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

cap = cv2.VideoCapture(0)
sound = SoundEngine()

MIN_OPEN, MAX_OPEN = 0.05, 0.25

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        lm = result.multi_hand_landmarks[0]
        landmarks = [(p.x, p.y, p.z) for p in lm.landmark]

        open_val = palm_openness(landmarks)
        open_norm = normalize(open_val, MIN_OPEN, MAX_OPEN)

        sound.update(open_norm)

        cv2.putText(
            frame,
            f"Open: {open_norm:.2f}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Hand → Sound", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
