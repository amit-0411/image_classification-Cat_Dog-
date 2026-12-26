
import os
import numpy as np
from PIL import Image

# Select our training Cat folder
folder = "dataset/train/cats"

# Get image filenames
images = os.listdir(folder)
# print(images[0:2])  # Print the first two image filenames


# Find and open the first valid image
for image_name in images:
    image_path = os.path.join(folder, image_name)

    try:
        with Image.open(image_path) as img:

            # Convert image into RGB format
            img = img.convert("RGB")
            

            # Convert image into numerical array
            image_array = np.array(img)
            # print(image_array,'--------1')

            print("Image name:", image_name)
            print("Image dimensions:", img.size)
            print("Image format:", img.mode)
            print("Array shape:", image_array.shape)
            print("First pixel RGB values:", image_array[0, 0])

            break

    except Exception:
        continue

