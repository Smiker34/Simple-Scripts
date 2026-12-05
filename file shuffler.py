import random
from pathlib import Path
import tkinter as tk
from tkinter import filedialog


def select_directory():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    
    directory = filedialog.askdirectory(
        title="Choose the root folder"
    )
    
    root.destroy()
    
    if not directory:
        print("Choose folder canceled. Exiting.")
        return None
    return directory

image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff'}

def shuffle_and_rename(folder: Path):
    if not folder.exists():
        print(f"Error: Folder {folder} not found!")
        return

    files = [f for f in folder.iterdir() if f.is_file() and f.suffix.lower() in image_extensions]

    if not files:
        print("No images found in the folder.")
        return

    print(f"Found images: {len(files)}. Shuffling...")
    
    random.shuffle(files)

    temp_files = []
    for i, file in enumerate(files):
        temp_name = f"__temp_{i}{file.suffix}"
        file.rename(folder / temp_name)
        temp_files.append(folder / temp_name)

    for i, temp_file in enumerate(temp_files, start=1):
        final_name = f"{i}{temp_file.suffix}"
        temp_file.rename(folder / final_name)

    print(f"Done! Successfully shuffled and renamed {len(files)} files.")

if __name__ == "__main__":
    selected_dir = select_directory()
    if selected_dir:
        shuffle_and_rename(selected_dir)
    input("\nPress Enter to exit...")
