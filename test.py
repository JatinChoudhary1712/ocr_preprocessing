import cv2
import os
import numpy as np

input_folder = "data/cropped"
output_folder = "data/processed"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):

    if not filename.lower().endswith(".png"):
        continue

    image_path = os.path.join(input_folder, filename)
    image = cv2.imread(image_path)

    if image is None:
        continue

    # -----------------------------
    # Grayscale
    # -----------------------------
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect dark text
    _, text_mask = cv2.threshold(gray, 180, 255, cv2.THRESH_BINARY_INV)

    # Blur background
    blurred = cv2.GaussianBlur(image, (31, 31), 0)

    # Extract text
    text = cv2.bitwise_and(image, image, mask=text_mask)

    # Background mask
    bg_mask = cv2.bitwise_not(text_mask)

    # Blur only background
    background = cv2.bitwise_and(blurred, blurred, mask=bg_mask)

    # Merge
    result = cv2.add(text, background)

    # Convert to grayscale
    gray_result = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)

    # Binary
    _, binary = cv2.threshold(
        gray_result,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # -----------------------------
    # Count Pixels
    # -----------------------------
    black_pixels = np.sum(binary == 0)
    white_pixels = np.sum(binary == 255)
    total_pixels = binary.size
    black_percentage = (black_pixels / total_pixels) * 100

    print(f"{filename}")
    print(f"  Black Pixels : {black_pixels}")
    print(f"  White Pixels : {white_pixels}")
    print(f"  Black %      : {black_percentage:.2f}%")

    # Save
    output_path = os.path.join(output_folder, filename)
    cv2.imwrite(output_path, binary)

    print(f"Saved: {output_path}\n")

print("Processing Complete!")