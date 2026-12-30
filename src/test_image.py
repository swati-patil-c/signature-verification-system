import cv2
import matplotlib.pyplot  as plt
import os

image_path = "dataset/BHSig260-Bengali/BHSig260-Bengali/1/B-S-1-G-01.TIF"
img = cv2.imread(image_path)

if img is None:
    print("Image not found!")
else:
    print("Image printed successfully")
    print("Image shape : " ,img.shape)
    plt.imshow(cv2.cvtColor(img , cv2.COLOR_BGR2RGB))
    plt.axis("off")
    plt.show()