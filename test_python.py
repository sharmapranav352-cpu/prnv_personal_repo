import os
import shutil

def organize_folder(target_path):
    # Dictionary mapping extensions to folder names
    extension_map = {
        '.jpg': 'Images', '.png': 'Images', '.jpeg': 'Images',
        '.pdf': 'Documents', '.docx': 'Documents', '.txt': 'Documents',
        '.mp3': 'Audio', '.wav': 'Audio',
        '.mp4': 'Video', '.mkv': 'Video',
        '.zip': 'Archives', '.tar': 'Archives'
    }

    if not os.path.exists(target_path):
        print("Path does not exist.")
        return

    # Iterate through all files in the directory
    for filename in os.listdir(target_path):
        file_path = os.path.join(target_path, filename)
        
        # Skip if it is a directory
        if os.path.isdir(file_path):
            continue

        # Get the file extension
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Determine the target folder
        folder_name = extension_map.get(extension, 'Others')
        folder_path = os.path.join(target_path, folder_name)

        # Create the folder if it doesn't exist
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        # Move the file
        try:
            shutil.move(file_path, os.path.join(folder_path, filename))
            print(f"Moved: {filename} -> {folder_name}/")
        except Exception as e:
            print(f"Error moving {filename}: {e}")

if __name__ == "__main__":
    # Update this path to the folder you want to organize
    path_to_organize = './Downloads'
    organize_folder(path_to_organize)
