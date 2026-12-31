
import cv2
import mediapipe as mp
import numpy as np
import screen_brightness_control as sbc

from pycaw.pycaw import AudioUtilities


# ==========================================
# 1. INITIALIZE MEDIAPIPE
# ==========================================

if not hasattr(mp, "solutions"):
    raise RuntimeError(
        "MediaPipe Solutions API is unavailable. "
        "Check that MediaPipe 0.10.21 is installed."
    )

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

THUMB_TIP = mp_hands.HandLandmark.THUMB_TIP
INDEX_TIP = mp_hands.HandLandmark.INDEX_FINGER_TIP


# ==========================================
# 2. INITIALIZE WINDOWS VOLUME CONTROL
# ==========================================

try:
    speaker = AudioUtilities.GetSpeakers()
    volume_control = speaker.EndpointVolume

    current_volume = int(
        volume_control.GetMasterVolumeLevelScalar() * 100
    )

    print("Volume control initialized successfully.")

except Exception as e:
    hands.close()
    raise RuntimeError(f"Pycaw initialization failed: {e}")


# ==========================================
# 3. INITIALIZE WEBCAM
# ==========================================

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    cap.release()
    cap = cv2.VideoCapture(0)

if not cap.isOpened():
    hands.close()
    raise RuntimeError("Webcam is not accessible.")

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


# ==========================================
# 4. SETTINGS
# ==========================================

WINDOW_NAME = "Hand Gesture Volume & Brightness Control"

MIN_DISTANCE = 30
MAX_DISTANCE = 250

current_brightness = 50

last_volume = -1
last_brightness = -1

volume_error_shown = False
brightness_error_shown = False

cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)


# ==========================================
# 5. FUNCTION TO DRAW CONTROL BAR
# ==========================================

def draw_bar(img, x, value, color, title):

    top = 150
    bottom = 380
    bar_width = 30

    value = max(0, min(100, int(value)))

    fill_position = int(
        bottom - (value / 100) * (bottom - top)
    )

    cv2.rectangle(
        img,
        (x, top),
        (x + bar_width, bottom),
        color,
        2
    )

    cv2.rectangle(
        img,
        (x, fill_position),
        (x + bar_width, bottom),
        color,
        cv2.FILLED
    )

    cv2.putText(
        img,
        title,
        (x - 30, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        color,
        2
    )

    cv2.putText(
        img,
        f"{value}%",
        (x - 12, 415),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        color,
        2
    )


# ==========================================
# 6. MAIN PROGRAM
# ==========================================

print("\nHand Gesture Control Started!")
print("RIGHT HAND = Volume Control")
print("LEFT HAND  = Brightness Control")
print("Press Q or ESC to exit.\n")

try:

    while cap.isOpened():

        success, img = cap.read()

        if not success:
            print("Failed to capture webcam frame.")
            break

        # Mirror the webcam image
        img = cv2.flip(img, 1)

        height, width = img.shape[:2]

        # Convert BGR to RGB
        rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Process hands
        results = hands.process(rgb_img)

        # ==================================
        # HAND DETECTION
        # ==================================

        if results.multi_hand_landmarks:

            for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness
            ):

                # Get hand label
                label = handedness.classification[0].label

                # Draw hand landmarks
                mp_draw.draw_landmarks(
                    img,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                lm = hand_landmarks.landmark

                # Get thumb and index finger coordinates
                thumb = (
                    int(lm[THUMB_TIP].x * width),
                    int(lm[THUMB_TIP].y * height)
                )

                index = (
                    int(lm[INDEX_TIP].x * width),
                    int(lm[INDEX_TIP].y * height)
                )

                # Calculate distance
                distance = float(
                    np.hypot(
                        index[0] - thumb[0],
                        index[1] - thumb[1]
                    )
                )

                # Draw finger points and connecting line
                cv2.circle(
                    img, thumb, 10, (255, 0, 0), cv2.FILLED
                )

                cv2.circle(
                    img, index, 10, (255, 0, 0), cv2.FILLED
                )

                cv2.line(
                    img, thumb, index, (0, 255, 0), 3
                )

                # Convert distance into percentage
                percentage = int(
                    np.interp(
                        distance,
                        [MIN_DISTANCE, MAX_DISTANCE],
                        [0, 100]
                    )
                )

                percentage = max(0, min(100, percentage))

                # ==================================
                # RIGHT HAND = VOLUME CONTROL
                # ==================================

                if label == "Right":

                    if abs(percentage - last_volume) >= 1:

                        try:

                            volume_control.SetMasterVolumeLevelScalar(
                                percentage / 100.0,
                                None
                            )

                            last_volume = percentage
                            current_volume = percentage

                        except Exception as e:

                            if not volume_error_shown:
                                print("Volume error:", e)
                                volume_error_shown = True

                    cv2.putText(
                        img,
                        f"RIGHT HAND - VOLUME: {current_volume}%",
                        (120, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (255, 0, 0),
                        2
                    )

                # ==================================
                # LEFT HAND = BRIGHTNESS CONTROL
                # ==================================

                elif label == "Left":

                    if (
                        last_brightness == -1
                        or abs(percentage - last_brightness) >= 2
                    ):

                        try:

                            sbc.set_brightness(percentage)

                            last_brightness = percentage
                            current_brightness = percentage

                        except Exception as e:

                            if not brightness_error_shown:
                                print("Brightness error:", e)
                                brightness_error_shown = True

                    cv2.putText(
                        img,
                        f"LEFT HAND - BRIGHTNESS: {current_brightness}%",
                        (120, 75),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )

        # ==================================
        # DISPLAY CONTROL BARS
        # ==================================

        draw_bar(
            img,
            35,
            current_volume,
            (255, 0, 0),
            "VOLUME"
        )

        draw_bar(
            img,
            width - 65,
            current_brightness,
            (0, 255, 0),
            "BRIGHTNESS"
        )

        cv2.putText(
            img,
            "Press Q or ESC to Exit",
            (180, height - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            2
        )

        # Show webcam output
        cv2.imshow(WINDOW_NAME, img)

        # Exit conditions
        key = cv2.waitKey(1) & 0xFF

        if key == ord("q") or key == 27:
            break

        # Detect manual window closure
        if cv2.getWindowProperty(
            WINDOW_NAME,
            cv2.WND_PROP_VISIBLE
        ) < 1:
            break

except KeyboardInterrupt:
    print("\nProgram stopped by user.")

finally:

    # Release resources
    cap.release()
    hands.close()
    cv2.destroyAllWindows()

    print("Hand Gesture Control Stopped.")