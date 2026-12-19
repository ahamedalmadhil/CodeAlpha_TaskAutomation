# CodeAlpha Task Automation - JPG Organizer

This script moves `.jpg` and `.jpeg` files from one folder into a destination folder.

## Run
1. Install Python 3.
2. Create a test folder and place a few JPG/JPEG files inside it.
3. Run `python main.py`.
4. Enter the source folder path and destination folder path when asked.

## Concepts
`pathlib`, `shutil`, loops, conditions, input, and file handling.

## Safety
Test with copies of files first. The script moves matching files, so they will no longer remain in the source folder. It skips destination name conflicts instead of overwriting them.
