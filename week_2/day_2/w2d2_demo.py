# Let's load a workbook! 

from openpyxl import load_workbook

wb = load_workbook("week_2/spreadsheets/w2d1_demo.xlsx") # relative path
# wb = load_workbook("/Users/chris/workspace/github.com/staticoverdub/vit-py0226/week_2/spreadsheets/w2d1_demo.xlsx")

print(wb.sheetnames) # This should get us all the sheet names.

for sheet in wb:
    print(f"Sheet title: {sheet.title}")
    
cats_ws = wb['Cats']

all_rows = cats_ws.rows
print(list(all_rows))

print(list(cats_ws.values))

for row in list(cats_ws.values):
    print(row)