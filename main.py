import cv2
import mediapipe as mp
import numpy as np


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    hands.close()
    raise RuntimeError("Cannot access webcam")

canvas = None
previous_x, previous_y = 0, 0

brush_color = (0, 255, 255)
brush_size = 8
eraser_size = 45

colors = [
    (0, 255, 255),  # Yellow
    (255, 0, 0),  # Blue
    (0, 255, 0),  # Green
    (0, 0, 255),  # Red
    (255, 255, 255),  # White
]

color_index = 0
previous_gesture = ""


def fingers_up(landmarks):
    index = landmarks[8].y < landmarks[6].y
    middle = landmarks[12].y < landmarks[10].y
    ring = landmarks[16].y < landmarks[14].y
    pinky = landmarks[20].y < landmarks[18].y

    return index, middle, ring, pinky


try:
    while True:
        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        if canvas is None:
            canvas = np.zeros_like(frame)

        height, width, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        gesture = "NO HAND"
        mode = "READY"

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                )

                landmarks = hand_landmarks.landmark
                index, middle, ring, pinky = fingers_up(landmarks)

                x = int(landmarks[8].x * width)
                y = int(landmarks[8].y * height)
                thumb_x = int(landmarks[4].x * width)
                thumb_y = int(landmarks[4].y * height)

                distance = np.hypot(x - thumb_x, y - thumb_y)

                if distance < 35:
                    gesture = "ERASER"
                    mode = "ERASING"
                    cv2.circle(
                        canvas,
                        (x, y),
                        eraser_size,
                        (0, 0, 0),
                        -1,
                    )
                    previous_x, previous_y = 0, 0

                elif index and not middle and not ring and not pinky:
                    gesture = "DRAW"
                    mode = "WRITING"

                    if previous_x == 0 and previous_y == 0:
                        previous_x, previous_y = x, y

                    cv2.line(
                        canvas,
                        (previous_x, previous_y),
                        (x, y),
                        brush_color,
                        brush_size,
                    )
                    previous_x, previous_y = x, y

                elif not index and not middle and not ring and not pinky:
                    gesture = "FIST"
                    mode = "CLEAR CANVAS"

                    if previous_gesture != "FIST":
                        canvas[:] = 0

                    previous_x, previous_y = 0, 0

                elif index and middle and not ring and not pinky:
                    gesture = "PEACE"
                    mode = "CHANGE COLOR"

                    if previous_gesture != "PEACE":
                        color_index = (color_index + 1) % len(colors)
                        brush_color = colors[color_index]

                    previous_x, previous_y = 0, 0

                else:
                    gesture = "OPEN HAND"
                    mode = "STOP DRAWING"
                    previous_x, previous_y = 0, 0

                previous_gesture = gesture
        else:
            previous_x, previous_y = 0, 0
            previous_gesture = ""

        output = cv2.addWeighted(frame, 0.7, canvas, 1.0, 0)

        cv2.rectangle(output, (0, 0), (width, 105), (25, 25, 25), -1)
        cv2.putText(
            output,
            "AI GESTURE WRITING SYSTEM",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2,
        )
        cv2.putText(
            output,
            f"Gesture: {gesture}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2,
        )
        cv2.putText(
            output,
            f"Mode: {mode}",
            (350, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
        )
        cv2.circle(output, (width - 40, 45), 15, brush_color, -1)
        cv2.putText(
            output,
            "Index: Draw | Pinch: Erase | Fist: Clear | V: Color | C: Clear | Q: Quit",
            (15, height - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.48,
            (255, 255, 255),
            1,
        )

        cv2.imshow("AI Gesture Writing System", output)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break
        elif key == ord("c"):
            canvas[:] = 0
        elif key == ord("v"):
            color_index = (color_index + 1) % len(colors)
            brush_color = colors[color_index]
finally:
    cap.release()
    hands.close()
    cv2.destroyAllWindows()
