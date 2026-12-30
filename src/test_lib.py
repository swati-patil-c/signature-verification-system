import numpy as np
import cv2
import matplotlib.pyplot as plt

print("NumPy:", np.__version__)
print("OpenCV:", cv2.__version__)
print("Libraries imported successfully!")

import os 
import cv2
import matplotlib.pyplot as plt 
import numpy as np


dataset_path = "dataset/BHSig260-Bengali/BHSig260-Bengali"

output_path = "processed_dataset/BHSig260-Bengali"

total_img = 0
failed_img = 0

#threshholding 

def apply_threshold(gray_image):
    _, binary = cv2.threshold(
        gray_image, 
        0,255,cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    return binary

#padding 
def add_padding(crop_img, padding = 20):
    height, width = crop_img.shape

    padded_img = cv2.copyMakeBorder(crop_img, padding, padding, padding, padding, cv2.BORDER_CONSTANT, value=255)
    return padded_img

#aspect-ratio

def resize_img(padded_img, target_size=256):
    height, width = padded_img.shape
    scale = min(target_size/width , target_size/height) #use min because teh smaller factor ensure neither dim exceed 256

    new_width = int(width*scale)
    new_height = int(height*scale)

    resized = cv2.resize(
        padded_img,(new_width, new_height), interpolation=cv2.INTER_AREA
    )

    final_img = np.ones((target_size, target_size), dtype=np.uint8) * 255

    x_offset = (target_size -new_width) // 2
    y_offset = (target_size - new_height) //2

    #image[row_start:row_end, column_start:column_end]
    final_img[
        y_offset: y_offset+new_height,
        x_offset: x_offset+new_width
    ]=resized

    return final_img

#normalization
def normalization(final_img):
    normalized = final_img.astype(np.float32) / 255.0
    return normalized

def preprocess_signature(img):
     gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
     binary = apply_threshold(gray_image)
     coords = cv2.findNonZero(binary)

     if coords is None:
         return None
     x, y, w, h = cv2.boundingRect(coords)
     crop_img = gray_image[y:y+h, x:x+w]
     padded_img = add_padding(crop_img)
     final_img = resize_img(padded_img)
     normalized = normalization(final_img)

     return normalized



# image_path = "dataset/BHSig260-Bengali/BHSig260-Bengali/1/B-S-1-G-01.TIF"

# img = cv2.imread(image_path)

# processed_img = preprocess_signature(img)

# if processed_img is not None:
#     print("Processed shape:", processed_img.shape)
#     print("Data type:", processed_img.dtype)
#     print("Minimum value:", processed_img.min())
#     print("Maximum value:", processed_img.max())

#     plt.imshow(processed_img, cmap="gray")
#     plt.axis("off")
#     plt.show()
# else:
#     print("No signature detected!")


for root, dir, files in os.walk(dataset_path):
    for file in files:
        if file.lower().endswith((".tif", ".tiff", ".png", ".jpg", ".jpeg")):
            img_path = os.path.join(root , file)
            img = cv2.imread(img_path)

            if img is None:
                print("Could not found!", img_path)
                continue

            relative_path = os.path.relpath(root, dataset_path)
            save_folder = os.path.join(output_path, relative_path)
            os.makedirs(save_folder, exist_ok=True)

            processed_img = preprocess_signature(img)

            if processed_img is None:
                failed_img += 1
                print("no signature is detected!", img_path)
                continue
            

            save_name = os.path.splitext(file)[0]+".npy"
            save_path = os.path.join(save_folder, save_name)
            np.save(save_path, processed_img)

            total_img += 1
                
                # gray_image = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)
                # binary = apply_threshold(gray_image)
                # coords = cv2.findNonZero(binary)

                # if coords is not None:
                #     x, y, w, h = cv2.boundingRect(coords)
                #     crop_img = gray_image[y:y+h, x:x+w]
                # else:
                #     print("No signature detected", img_path)
                #     continue
                # # plt.imshow(crop_img, cmap="gray")
                # # plt.axis("off")
                # # plt.show()
                # padded_img = add_padding(crop_img)
                # final_img = resize_img(padded_img)
                # normalized = normalization(final_img)
    
                


# if total_img != 0:
#     plt.imshow(padded_img, cmap="gray")
#     plt.axis("off")
#     plt.show()

# crop_gray = gray_image[y:y+h, x:x+w]
# crop_binary = binary[y:y+h, x:x+w]

# plt.figure(figsize=(12, 4))

# plt.subplot(1, 2, 1)
# plt.imshow(padded_img, cmap="gray")
# plt.title("Grayscale Crop")

# plt.subplot(1, 2, 2)
# plt.imshow(final_img, cmap="gray")
# plt.title("final Crop")

# plt.show()


# print("Image loaded successfully")
# print("Original shape:", img.shape)
# print("Grayscale shape:", gray_image.shape)
# print("Binary shape:", binary.shape)
# print("Unique binary values:", np.unique(binary))
# print("Bounding box:", x, y, w, h)
# print("crop shape : ", crop_img.shape)
# print("Padded image:", padded_img.shape)
# print("Final image:", final_img.shape)

# print("Final image shape:", final_img.shape)
# print("Normalized shape:", normalized.shape)

# print("Before normalization:",
#       final_img.min(), final_img.max())

# print("After normalization:",
#       normalized.min(), normalized.max())

# print("Data type:", normalized.dtype)

print("Successfully processed:", total_img)
print("Failed images:", failed_img)
