import re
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

def rename(folder_path: Path):

    def natural_sort_key(path: Path) -> list:
        return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', path.stem)]

    files = sorted([f for f in dir_path.iterdir() if f.is_file()], key=natural_sort_key)

    if not files:
        print("No files found in the directory.")
        exit()

    padding = len(str(len(files)))

    for index, file_path in enumerate(files, start=1):
        new_name = f"{str(index).zfill(padding)}{file_path.suffix}"
        new_path = file_path.with_name(new_name)
        
        if not new_path.exists():
            file_path.rename(new_path)
        else:
            print(f"Warning: Skip renaming {file_path.name} -> {new_name} (File already exists)")

    print("Renaming completed successfully.")

if __name__ == "__main__":
    selected_dir = select_directory()
    if selected_dir:
        rename(selected_dir)
    input("\nPress Enter to exit...")