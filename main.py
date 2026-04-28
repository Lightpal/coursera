import os
import cv2
import matplotlib.pyplot as plt

dir_non_agri = './images_dataSAT/class_0_non_agri/'
dir_agri = './images_dataSAT/class_1_agri/'

sample_path = os.path.join(dir_non_agri, os.listdir(dir_non_agri)[0])
image_data = cv2.imread(sample_path)
print("Task 1 - Image shape:", image_data.shape)

print("\nTask 2 - Displaying first 4 non-agricultural images")
non_agri_images = os.listdir(dir_non_agri)

plt.figure(figsize=(10,5))
for i in range(4):
    img_path = os.path.join(dir_non_agri, non_agri_images[i])
    img = cv2.imread(img_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.subplot(1,4,i+1)
    plt.imshow(img)
    plt.title(f"Non-Agri {i+1}")
    plt.axis('off')

plt.show()

agri_images_paths = [os.path.join(dir_agri, img) for img in os.listdir(dir_agri)]
agri_images_paths.sort()

print("\nTask 3 - First 5 sorted agricultural image paths:")
print(agri_images_paths[:5])

num_agri_images = len(os.listdir(dir_agri))
print("\nTask 4 - Number of agricultural images:", num_agri_images)

print("\nTask 5 - Displaying first 4 agricultural images")

plt.figure(figsize=(10,5))
for i in range(4):
    img = cv2.imread(agri_images_paths[i])
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.subplot(1,4,i+1)
    plt.imshow(img)
    plt.title(f"Agri {i+1}")
    plt.axis('off')

plt.show()
