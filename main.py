import cv2
import mediapipe as mp
import serial
import time

# Configuration du modèle IA
options = mp.tasks.vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
    num_hands=1
)

detector = mp.tasks.vision.HandLandmarker.create_from_options(options)

# Connexion Arduino
port = input("Entrer le port Arduino (ex: COM3): ").strip()
arduino = serial.Serial(port, 9600, timeout=1)
time.sleep(2)

# Connexions entre les points de la main
connections = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)
]

cap = cv2.VideoCapture(0)
last_timestamp = -1
last_data = ""

try:

    while True:

        success, img = cap.read()

        if not success:
            break

        img = cv2.flip(img, 1)

        rgb = cv2.cvtColor(
            img, cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = max(
            last_timestamp + 1,
            time.monotonic_ns() // 1000000
        )

        last_timestamp = timestamp

        result = detector.detect_for_video(
            mp_image, timestamp
        )

        fingers = [0, 0, 0, 0, 0]

        for hand in result.hand_landmarks:

            h, w, _ = img.shape

            points = [
                (int(p.x * w), int(p.y * h))
                for p in hand
            ]

            # Dessiner les lignes
            for a, b in connections:
                cv2.line(
                    img, points[a], points[b],
                    (255, 0, 255), 2
                )

            # Dessiner les points
            for point in points:
                cv2.circle(
                    img, point, 5,
                    (255, 0, 255), -1
                )

            # Détection du pouce
            if points[5][0] > points[17][0]:
                fingers[0] = int(
                    points[4][0] > points[3][0]
                )
            else:
                fingers[0] = int(
                    points[4][0] < points[3][0]
                )

            # Détection des autres doigts
            tips = [8, 12, 16, 20]

            for i, tip in enumerate(tips):
                fingers[i + 1] = int(
                    points[tip][1] < points[tip - 2][1]
                )

        # Communication avec Arduino
        data = "".join(map(str, fingers))

        if data != last_data:
            arduino.write((data + "\n").encode())
            last_data = data
            print("Arduino:", data)

        # Nombre de doigts ouverts
        total = sum(fingers)

        # Interface graphique
        cv2.rectangle(
            img, (10, 10), (300, 100),
            (0, 0, 0), -1
        )

        cv2.putText(
            img, f"Fingers: {total}",
            (25, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.4, (0, 255, 0), 3
        )

        names = ["THU", "IND", "MID", "RIN", "PIN"]

        for i in range(5):

            x = 40 + i * 80

            color = (0, 255, 0) if fingers[i] else (0, 0, 255)

            cv2.circle(
                img, (x, 130), 15, color, -1
            )

            cv2.putText(
                img, names[i], (x - 18, 165),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (255, 255, 255), 1
            )

        # Affichage de la connexion Arduino
        cv2.putText(
            img, "Arduino Connected",
            (20, 205),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (0, 255, 0), 2
        )

        cv2.putText(
            img, f"Data: {data}",
            (20, 235),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (255, 255, 0), 2
        )

        cv2.imshow("Hand Gesture Control", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:

    # Éteindre les LEDs en quittant
    try:
        arduino.write(b"00000\n")
    finally:
        arduino.close()
        cap.release()
        detector.close()
        cv2.destroyAllWindows()