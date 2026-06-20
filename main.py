import argparse
import math
import sys
from collections import deque

if sys.version_info >= (3, 13):
    raise RuntimeError(
        "Project ini membutuhkan Python 3.9 sampai 3.12 karena MediaPipe belum "
        "menyediakan package untuk Python 3.13+."
    )

import cv2
import mediapipe as mp


FINGER_POINTS = {
    "index": (5, 6, 8),
    "middle": (9, 10, 12),
    "ring": (13, 14, 16),
    "pinky": (17, 18, 20),
}


def landmark_distance(a, b):
    return math.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2)


def joint_angle(a, b, c):
    ab = (a.x - b.x, a.y - b.y, a.z - b.z)
    cb = (c.x - b.x, c.y - b.y, c.z - b.z)
    dot = sum(ab[i] * cb[i] for i in range(3))
    ab_len = math.sqrt(sum(value * value for value in ab))
    cb_len = math.sqrt(sum(value * value for value in cb))

    if ab_len == 0 or cb_len == 0:
        return 0

    cosine = max(-1, min(1, dot / (ab_len * cb_len)))
    return math.degrees(math.acos(cosine))


def is_finger_extended(landmarks, finger_name):
    wrist = landmarks[0]
    mcp_id, pip_id, tip_id = FINGER_POINTS[finger_name]
    mcp = landmarks[mcp_id]
    pip = landmarks[pip_id]
    tip = landmarks[tip_id]

    angle = joint_angle(mcp, pip, tip)
    tip_from_wrist = landmark_distance(tip, wrist)
    pip_from_wrist = landmark_distance(pip, wrist)

    return angle > 155 and tip_from_wrist > pip_from_wrist * 1.08


def is_peace_sign(hand_landmarks):
    landmarks = hand_landmarks.landmark

    index_up = is_finger_extended(landmarks, "index")
    middle_up = is_finger_extended(landmarks, "middle")
    ring_up = is_finger_extended(landmarks, "ring")
    pinky_up = is_finger_extended(landmarks, "pinky")

    index_tip = landmarks[8]
    middle_tip = landmarks[12]
    index_mcp = landmarks[5]
    middle_mcp = landmarks[9]

    tip_gap = landmark_distance(index_tip, middle_tip)
    base_gap = landmark_distance(index_mcp, middle_mcp)
    fingers_are_split = tip_gap > base_gap * 1.15

    return index_up and middle_up and not ring_up and not pinky_up and fingers_are_split


def odd_kernel_size(value):
    value = max(3, value)
    return value if value % 2 == 1 else value + 1


def parse_args():
    parser = argparse.ArgumentParser(
        description="Blur webcam output while a peace/V hand gesture is detected."
    )
    parser.add_argument("--camera", type=int, default=0, help="Camera index. Default: 0")
    parser.add_argument(
        "--blur",
        type=int,
        default=71,
        help="Gaussian blur kernel size. Higher means blurrier. Default: 71",
    )
    parser.add_argument(
        "--no-landmarks",
        action="store_true",
        help="Hide hand landmarks on the preview window.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    blur_kernel = odd_kernel_size(args.blur)

    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    mp_styles = mp.solutions.drawing_styles

    capture = cv2.VideoCapture(args.camera)
    if not capture.isOpened():
        raise RuntimeError(
            f"Camera index {args.camera} tidak bisa dibuka. Coba --camera 1 atau cek izin kamera."
        )

    gesture_history = deque(maxlen=5)

    with mp_hands.Hands(
        model_complexity=1,
        max_num_hands=2,
        min_detection_confidence=0.65,
        min_tracking_confidence=0.65,
    ) as hands:
        while True:
            ok, frame = capture.read()
            if not ok:
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False
            results = hands.process(rgb_frame)
            rgb_frame.flags.writeable = True

            peace_detected = False
            if results.multi_hand_landmarks:
                peace_detected = any(
                    is_peace_sign(hand_landmarks)
                    for hand_landmarks in results.multi_hand_landmarks
                )

            gesture_history.append(peace_detected)
            should_blur = sum(gesture_history) >= 3

            output = (
                cv2.GaussianBlur(frame, (blur_kernel, blur_kernel), 0)
                if should_blur
                else frame.copy()
            )

            if results.multi_hand_landmarks and not args.no_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        output,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_styles.get_default_hand_landmarks_style(),
                        mp_styles.get_default_hand_connections_style(),
                    )

            cv2.imshow("Peace Gesture Blur Camera", output)
            key = cv2.waitKey(1) & 0xFF
            if key in (27, ord("q")):
                break

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
