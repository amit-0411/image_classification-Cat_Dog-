# commit check push in git
import os
import random
import shutil
from PIL import Image

# Original dataset folders
cat_folder = "raw_dataset/petImages/Cat"
dog_folder = "raw_dataset/petImages/Dog"

# Destination folders
base_folder = "dataset"

# Create training and testing folders
for folder in ["train/cats", "train/dogs", "test/cats", "test/dogs"]:
    os.makedirs(os.path.join(base_folder, folder), exist_ok=True)

# Function to divide images
def prepare_data(source_folder, category):

    images = os.listdir(source_folder)

    # Shuffle images randomly
    random.shuffle(images)

    # 80% training and 20% testing
    split = int(len(images) * 0.8)

    train_images = images[:split]
    test_images = images[split:]

    # Copy valid images
    for image_list, destination in [
        (train_images, f"train/{category}"),
        (test_images, f"test/{category}")
    ]:

        for image_name in image_list:

            source_path = os.path.join(source_folder, image_name)
            destination_path = os.path.join(base_folder, destination, image_name)

            try:
                with Image.open(source_path) as img:
                    img.verify()

                shutil.copy2(source_path, destination_path)

            except Exception:
                print("Skipping invalid image:", image_name)

    print(category, "dataset prepared successfully!")


# Prepare Cat and Dog datasets
random.seed(42)

prepare_data(cat_folder, "cats")
prepare_data(dog_folder, "dogs")

print("Dataset preparation completed!")