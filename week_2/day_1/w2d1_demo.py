# Openpyxl!

import openpyxl
from openpyxl import Workbook

wb = Workbook()
# Let's access our default sheet:
ws = wb.active
ws.title = "First Sheet"

ws1 = wb.create_sheet("Second Sheet") # Our iterrows will be here :) 
ws2 = wb.create_sheet("APPLE teams")
ws3 = wb.create_sheet("Cats", 1)

for row in ws1.iter_rows(min_row=1, max_row=10, min_col=5, max_col=10):
    for cell in row:
        cell.value = 'HI!'

# for name in wb.sheetnames:
#     print(f"you have a sheet named {name}")

ws['A1'] = "Hello!"
ws.cell(row=1, column=2, value="There!")

ws3.cell(row=6, column=9, value = 72)
ws2['H6'] = "HELLO FROM H6 IN APPLE TEAMS"

wb.save("week_2/spreadsheets/w2d1_demosheet.xlsx")