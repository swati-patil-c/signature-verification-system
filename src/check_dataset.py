import os

dataset_path = "dataset/BHSig260-Bengali/BHSig260-Bengali"

total_genuine = 0
total_forged = 0

for signer in os.listdir(dataset_path):
    signer_path = os.path.join(dataset_path , signer)


    if not os.path.isdir(signer_path):
        continue
    genuine = 0
    forged = 0

    for file in os.listdir(signer_path):
        if "-G" in file :
            genuine += 1
        elif "-F" in file :
            forged  += 1

    total_genuine += genuine
    total_forged += forged

    print(signer, "Genuie:", genuine , "Forged" , forged)

    
print("\nDataset Summary")
print("Total genuine:", total_genuine)
print("Total forged:", total_forged)
print("Total images:", total_genuine + total_forged)