import os
import shutil

#FOLDER_PATH YOU WANT TO ORGANIZE
FOLDER_PATH = os.getcwd()

#file types and their corresponding folders
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif",".heic"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "PPT": [".ppt", ".pptx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"]
}

#create folders for each file type if they don't exist
for folder in FILE_TYPES.keys():
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)    

#move files to their corresponding folders
for file in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH, file)
    if os.path.isfile(file_path):
        file_ext = os.path.splitext(file)[1].lower()
        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                shutil.move(file_path, os.path.join(FOLDER_PATH, folder, file))
                break
