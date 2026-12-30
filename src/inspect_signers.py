import os

dataset_path = "dataset/BHSig260-Bengali/BHSig260-Bengali"

signer_folder = os.listdir(dataset_path)
# print("total enteries :", len(signer_folder))
# print("first 5 entries :")

# for folder in signer_folder[:5]:
#     print(folder)

signer_path = os.path.join(dataset_path, "1")
# print("Signer folder exists:", os.path.isdir(signer_path))

# for file in os.listdir(signer_path)[:10]:
#     print(file)


genuine = 0
forged = 0

for file in os.listdir(signer_path):
    if "-G" in file:
        genuine += 1
    elif "-F" in file:
        forged += 1


print("Genuine signatures:", genuine)
print("Forged signatures:", forged)
print("Total signatures:", genuine + forged)