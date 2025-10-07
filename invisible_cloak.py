import cv2
import numpy as np
import time

# Open webcam
cap = cv2.VideoCapture(0)

# Allow the camera to warm up
print("Please wait... capturing background.")
time.sleep(3)

# Capture background frame
for i in range(60):
    ret, background = cap.read()
background = np.flip(background, axis=1)  # Flip for mirror effect

print("✅ Background captured.")
print("Available cloak colors: red, blue, green, yellow, purple, orange")
color_choice = input("Enter the cloak color you want to hide: ").strip().lower()

# Define HSV color ranges for multiple colors
color_ranges = {
    "red": [
        (np.array([0, 120, 70]), np.array([10, 255, 255])),
        (np.array([170, 120, 70]), np.array([180, 255, 255]))
    ],
    "blue": [
        (np.array([94, 80, 2]), np.array([126, 255, 255]))
    ],
    "green": [
        (np.array([35, 52, 72]), np.array([90, 255, 255]))
    ],
    "yellow": [
        (np.array([15, 150, 150]), np.array([35, 255, 255]))
    ],
    "purple": [
        (np.array([129, 50, 70]), np.array([158, 255, 255]))
    ],
    "orange": [
        (np.array([10, 150, 150]), np.array([25, 255, 255]))
    ]
}

if color_choice not in color_ranges:
    print("❌ Invalid color! Defaulting to red.")
    color_choice = "red"

print(f"🧥 Cloak color selected: {color_choice}")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = np.flip(frame, axis=1)

    # Convert frame from BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create mask for chosen color
    masks = []
    for (lower, upper) in color_ranges[color_choice]:
        masks.append(cv2.inRange(hsv, lower, upper))

    mask = sum(masks)

    # Clean mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8))

    # Invert mask
    mask_inv = cv2.bitwise_not(mask)

    # Segment cloak and background
    cloak = cv2.bitwise_and(background, background, mask=mask)
    rest = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Final output
    final = cv2.addWeighted(cloak, 1, rest, 1, 0)

    cv2.imshow("🪄 Invisibility Cloak", final)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
