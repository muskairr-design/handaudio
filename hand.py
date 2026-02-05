import numpy as np

FINGERTIPS = [4, 8, 12, 16, 20]

def palm_openness(landmarks):
    wrist = np.array(landmarks[0])

    distances = []
    for i in FINGERTIPS:
        tip = np.array(landmarks[i])
        distances.append(np.linalg.norm(tip - wrist))

    return np.mean(distances)
