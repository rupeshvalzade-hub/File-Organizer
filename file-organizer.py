import os
import shutil
import logging
import argparse
from pathlib import Path


# File extension category mapping
CATEGORY = {

    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp"
    ],

    "Documents": [
        ".pdf", ".docx", ".doc", ".txt", ".xlsx"
    ],

    "Videos": [
        ".mp4", ".mkv", ".avi"
    ],

    "Music": [
        ".mp3", ".wav", ".flac"
    ],

    "Code": [
        ".py", ".js", ".html", ".css", ".java", ".cpp"
    ]
}



# Logging setup
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)



def get_category(extension):

    extension = extension.lower()

    for folder, extensions in CATEGORY.items():

        if extension in extensions:
            return folder

    return "Others"



def unique_filename(path):

    if not path.exists():
        return path


    counter = 1

    while True:

        new_name = f"{path.stem}_{counter}{path.suffix}"

        new_path = path.parent / new_name


        if not new_path.exists():
            return new_path


        counter += 1




def organize_files(source, dry_run):


    source = Path(source)


    moved = 0



    for file in source.iterdir():


        # skip folders
        if file.is_dir():
            continue


        # skip hidden files
        if file.name.startswith("."):
            continue



        category = get_category(file.suffix)



        target_folder = source / category


        if not target_folder.exists():

            target_folder.mkdir()



        destination = target_folder / file.name



        destination = unique_filename(destination)



        if dry_run:

            print(
                f"[DRY RUN] {file.name} --> {category}"
            )


        else:


            shutil.move(
                str(file),
                str(destination)
            )


            logging.info(
                f"Moved {file.name} to {category}"
            )


            print(
                f"Moved {file.name} --> {category}"
            )


            moved += 1




    print("\n===== SUMMARY =====")

    print(
        f"Total files moved: {moved}"
    )





# Command line arguments

parser = argparse.ArgumentParser(
    description="Automatic File Organizer"
)


parser.add_argument(
    "directory",
    help="Source directory path"
)



parser.add_argument(
    "--dry-run",
    action="store_true",
    help="Preview changes without moving files"
)



args = parser.parse_args()



organize_files(
    args.directory,
    args.dry_run
)