import os
import shutil


def clear_folder(folder_path):
    """
    Deletes all files and subfolders inside folder_path
    but keeps the folder itself.
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        return

    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)

        if os.path.isfile(item_path) or os.path.islink(item_path):
            os.remove(item_path)
        elif os.path.isdir(item_path):
            shutil.rmtree(item_path)


def filter_images_by_keyword(
    input_folder,
    output_folder,
    keyword,
    extensions=(".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp")
):
    """
    Copies images from input_folder to output_folder
    if the filename contains the given keyword.
    """

    keyword = keyword.lower()

    # Ensure output folder exists and is empty
    clear_folder(output_folder)

    copied = 0

    for filename in os.listdir(input_folder):
        file_lower = filename.lower()

        if keyword in file_lower and file_lower.endswith(extensions):
            src = os.path.join(input_folder, filename)
            dst = os.path.join(output_folder, filename)
            shutil.copy2(src, dst)
            copied += 1

    print(f"Done. Copied {copied} image(s) to '{output_folder}'.")


if __name__ == "__main__":
    input_folder = r"InputImages" # input folder of images
    output_folder = r"OutputImages" # output folder of image
    keyword = "weapon_battleaxe"   # CHANGE THIS

    filter_images_by_keyword(input_folder, output_folder, keyword)


    """
    Under keyword put the word you want to find (for weapons put weapon_ + Keywords to use):
    Keywoards to use:
    - axe
    - battleaxe
    - scythe
    - halberd
    - club
    - flail
    - arm
    - leg
    - crossbow
    - daggers
    - gun
    - saber
    - longsword
    - mace
    - bow
    - spear
    - staff
    - sword
    - wand
    """
