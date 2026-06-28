# File Organizer

## Project Description

File Organizer is a Python command-line application that automatically organizes a cluttered directory by sorting files into different folders based on their file types.

The tool scans a given folder, identifies file extensions, creates category folders, and moves files automatically.

## Features

* Scan selected directory
* Automatically organize files
* File categories:

  * Images
  * Documents
  * Videos
  * Music
  * Code
  * Others
* Handle duplicate file names
* Skip hidden files
* Skip subdirectories
* Create folders automatically
* Log all file movements
* Dry-run mode to preview changes
* Generate summary report after completion

## Technologies Used

* Python 3.x

## Python Modules Used

* pathlib
* os
* shutil
* logging
* argparse

## Project Structure

```
File-Organizer

│
├── file_organizer.py
├── organizer.log
├── README.md
│
└── test_folder
```

## How To Run

Open terminal inside project folder.

Run:

```
python file_organizer.py test_folder
```

## Dry Run Mode

To preview changes without moving files:

```
python file_organizer.py test_folder --dry-run
```

## Example

Before organizing:

```
test_folder

photo.jpg
notes.pdf
song.mp3
program.py
```

After organizing:

```
test_folder

├── Images
│     └── photo.jpg
│
├── Documents
│     └── notes.pdf
│
├── Music
│     └── song.mp3
│
└── Code
      └── program.py
```

## Duplicate File Handling

If a file with the same name already exists, the program automatically renames the file.

Example:

```
photo.jpg
photo_1.jpg
photo_2.jpg
```

## Category Configuration

File extensions can be modified in the CATEGORY dictionary inside the Python file.

Example:

```python
"Images": [
    ".jpg",
    ".png"
]
```

## Logging

All file movements are stored in:

```
organizer.log
```

Example:

```
Moved photo.jpg to Images
Moved program.py to Code
```

## Output

The program displays a summary report:

```
===== SUMMARY =====

Total files moved: 5
```

## Author

Python File Organizer Project
