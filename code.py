import os

folder = "clutters_folder"  

files = os.listdir(folder)

i = 1

for file in files:
    file_path = os.path.join(folder, file)

    
    if os.path.isdir(file_path):
        continue

    if file.endswith(".png"):
        print(file)

        new_name = f"{i}.png"
        new_path = os.path.join(folder, new_name)

        os.rename(file_path, new_path)

        i += 1

print(" Renaming completed!")