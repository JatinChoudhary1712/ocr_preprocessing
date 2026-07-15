import cv2
import os

input_folder = "data/output"
output_folder = "data/cropped"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):

    if not filename.lower().endswith(".png"):
        continue

    image_path = os.path.join(input_folder, filename)

    image = cv2.imread(image_path)

    if image is None:
        print(f"Couldn't read {image_path}")
        continue

    crop = image[260:, :]

    output_path = os.path.join(output_folder, filename)

    cv2.imwrite(output_path, crop)

    print(f"Saved: {output_path}")