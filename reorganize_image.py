import os
import shutil
import re
import tkinter as tk
from tkinter import filedialog


image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif', '.webp'}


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


def find_folder_case_insensitive(parent_path, folder_name):
    if not os.path.exists(parent_path):
        return None
    for item in os.listdir(parent_path):
        item_path = os.path.join(parent_path, item)
        if os.path.isdir(item_path) and item.lower() == folder_name.lower():
            return item_path
    return None


def get_page_number(filename):
    name_without_ext = os.path.splitext(filename)[0]
    digits = re.sub(r'[^0-9]', '', name_without_ext)
    return digits



def main(root_dir):

    os.makedirs(os.path.join(root_dir, 'Raw'), exist_ok=True)
    os.makedirs(os.path.join(root_dir, 'Mask'), exist_ok=True)

    authors = [
        item for item in os.listdir(root_dir)
        if os.path.isdir(os.path.join(root_dir, item)) and item.lower() not in ('raw', 'mask')
    ]
    authors.sort()

    print(f"Selected folder: {root_dir}")
    print(f"Found authors for processing: {len(authors)}")

    for author in authors:
        author_path = os.path.join(root_dir, author)

        raw_folder = find_folder_case_insensitive(author_path, 'Raw')
        mask_folder = find_folder_case_insensitive(author_path, 'Mask')

        if not raw_folder or not mask_folder:
            print(f"SKIPPING: Author '{author}' is missing Raw or Mask folder.")
            continue

        raw_files = [f for f in os.listdir(raw_folder) if os.path.splitext(f)[1].lower() in image_extensions]
        mask_files = [f for f in os.listdir(mask_folder) if os.path.splitext(f)[1].lower() in image_extensions]

        raw_dict = {get_page_number(f): f for f in raw_files}
        mask_dict = {get_page_number(f): f for f in mask_files}

        raw_pages = set(raw_dict.keys())
        mask_pages = set(mask_dict.keys())

        if raw_pages != mask_pages:
            print(f"WARNING: Author '{author}' has mismatched page numbers!")
            if raw_pages - mask_pages:
                print(f"  Only in Raw: {sorted(raw_pages - mask_pages)}")
            if mask_pages - raw_pages:
                print(f"  Only in Mask: {sorted(mask_pages - raw_pages)}")

        common_pages = sorted(raw_pages & mask_pages)

        for page_num in common_pages:
            raw_file = raw_dict[page_num]
            mask_file = mask_dict[page_num]

            raw_ext = os.path.splitext(raw_file)[1]
            mask_ext = os.path.splitext(mask_file)[1]

            new_raw_name = f"{author}_{page_num}{raw_ext}"
            new_mask_name = f"{author}_{page_num}_mask{mask_ext}"

            src_raw = os.path.join(raw_folder, raw_file)
            dst_raw = os.path.join(root_dir, 'Raw', new_raw_name)
            
            src_mask = os.path.join(mask_folder, mask_file)
            dst_mask = os.path.join(root_dir, 'Mask', new_mask_name)

            shutil.copy2(src_raw, dst_raw)
            shutil.copy2(src_mask, dst_mask)

        print(f"DONE: {author}: processed {len(common_pages)} pages.")

    print("\n=== ALL AUTHORS PROCESSED SUCCESSFULLY ===")


if __name__ == "__main__":
    selected_dir = select_directory()
    if selected_dir:
        main(selected_dir)
    input("\nPress Enter to exit...")