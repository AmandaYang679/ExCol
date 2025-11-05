# ExCol — Coloring Excel cells

This script allows you to change the color of Excel cells by your choice. In my interpretation, you choose between 3 colors: green, yellow and red.

I wrote it to mark words as learned, in progress and unknown faster. You can adapt it whatever you like.

# Usage

1. Download the file main.py
2. Install `uv` by running the following command in PowerShell:
    `powershell -c "irm https://astral.sh/uv/install.ps1 | more"`
3. Download python >= 3.13 version
4. Open the `main.py` file and paste the path to your Excel file instead of *"your path to the Excel table with .xlsx extension"*
5. Go to the folder with `main.py` file and type in path field `cmd`
6. Write the command: `uv run main.py`

# Commands

* If you know the word, just click `Enter` to mark it **green**
* If you are not sure, print `nt` which means "not sure" to mark it **yellow**
* If you don't know the word, enter whatever you like except the commands above to mark it **red**
* If you want to stop and exit, enter `exit` and your progress will be saved