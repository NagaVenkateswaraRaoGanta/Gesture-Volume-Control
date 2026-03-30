import cv2
import time
import numpy as np
import HandTrackingModule as htm
from pycaw.pycaw import AudioUtilities
import math

################################
wCam, hCam = 640, 480
################################

# Webcam Setup
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

pTime = 0

# Hand Detector
detector = htm.handDetector(detectionCon=0.7, maxHands=1)

# Audio Setup (FIXED)
devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume

volRange = volume.GetVolumeRange()
minVol = volRange[0]
maxVol = volRange[1]

volBar = 400
volPer = 0
colorVol = (255, 0, 0)

while True:

    success, img = cap.read()
    if not success:
        break

    # Detect hands
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img, draw=True)

    if len(lmList) != 0:

        # Calculate hand area
        area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1]) // 100

        if 250 < area < 1000:

            # Thumb tip = 4, Index tip = 8
            length, img, lineInfo = detector.findDistance(4, 8, img)

            # Convert distance to volume %
            volBar = np.interp(length, [50, 200], [400, 150])
            volPer = np.interp(length, [50, 200], [0, 100])

            # Smooth volume changes
            smoothness = 10
            volPer = smoothness * round(volPer / smoothness)

            fingers = detector.fingersUp()

            # If pinky down → change volume
            if not fingers[4]:

                volume.SetMasterVolumeLevelScalar(volPer / 100, None)

                cv2.circle(img,
                           (lineInfo[4], lineInfo[5]),
                           15,
                           (0, 255, 0),
                           cv2.FILLED)

                colorVol = (0, 255, 0)

            else:
                colorVol = (255, 0, 0)

    # Volume Bar
    cv2.rectangle(img, (50, 150), (85, 400), (255, 0, 0), 3)
    cv2.rectangle(img, (50, int(volBar)), (85, 400),
                  (255, 0, 0), cv2.FILLED)

    cv2.putText(img,
                f'{int(volPer)} %',
                (40, 450),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                (255, 0, 0),
                3)

    # Current system volume
    cVol = int(volume.GetMasterVolumeLevelScalar() * 100)

    cv2.putText(img,
                f'Vol Set: {cVol}',
                (400, 50),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                colorVol,
                3)

    # FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime

    cv2.putText(img,
                f'FPS: {int(fps)}',
                (40, 50),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                (255, 0, 0),
                3)

    cv2.imshow("Gesture Volume Control", img)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()