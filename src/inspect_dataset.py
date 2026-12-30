import os

dataset_path = "dataset"

img_extension = (".jpeg", ".png", ".jpg" , ".tif", ".tiff", ".bmp")

for dataset_name in os.listdir(dataset_path):
    dataset_folder = os.path.join(dataset_path, dataset_name)
    if not os.path.isdir(dataset_folder):
        continue
    print("\n Dataset :" , dataset_name)


    total_image = 0
    total_folder = 0

    for root , dir , files in os.walk(dataset_folder):
        images = [
            file for file in files
            if file.lower().endswith(img_extension)
        ]

        total_image += len(images)
        total_folder += len(dir)

    print("total folder: ",  total_folder)


