# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "openpyxl",
# ]
# ///

from openpyxl import load_workbook
from openpyxl.styles import PatternFill

wb = load_workbook(r"your path to the Excel table with .xlsx extension")
ws = wb.active

green = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
yellow = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
red = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

for row in ws.iter_rows(min_row=1, min_col=1, max_col=1):
    cell = row[0]
    word = str(cell.value)

    current_rgb = None
    if cell.fill and getattr(cell.fill, "fill_type", None) == "solid":

        rgb = None
        if getattr(cell.fill, "fgColor", None) is not None:
            rgb = cell.fill.fgColor.rgb
        if not rgb and getattr(cell.fill, "start_color", None) is not None:
            rgb = cell.fill.start_color.rgb

        if rgb:
            rgb = rgb.upper()

            if len(rgb) == 8:
                rgb = rgb[2:]
            current_rgb = rgb

    if current_rgb == "00FF00":
        print(f"'{word}' — Already green, skipping")
        print()
        continue
    elif current_rgb == "FFFF00":
        print(f"'{word}' — Already yellow, skipping")
        print()
        continue
    elif current_rgb == "FF0000":
        print(f"'{word}' — Already red, skipping")
        print()
        continue

    print(word.upper())
    print()
    print("Do you know this word?:")
    answer = input()
    print()
    print("-" * 100)
    print()
    print()

    if answer == "":
        cell.fill = green
    elif answer == "nt":  # nt — not sure
        cell.fill = yellow
    elif answer == "exit":
        wb.save(r"your path to the Excel table with .xlsx extension")
        exit()
    else:
        cell.fill = red

wb.save(r"your path to the Excel table with .xlsx extension")
