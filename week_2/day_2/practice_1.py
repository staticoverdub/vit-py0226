# ITP Week 2 Day 2 (In-Class) Practice 1
# 
# You will continue to work on the inventory spreadsheet that you created from yesterday's exercise
# import the appropriate method from the correct module

from openpyxl import load_workbook

# Import the workbook that you created in yesterday's exercise from
# "./spreadsheets/inventory.xlsx" NOTE your directory might differ :) 

wb = load_workbook("week_2/spreadsheets/inventory.xlsx")

# verify what sheet names are available

def sheet_searcher(workbook):
    print(" IM HERE IN SHEET SEARCHER")
    for sheet in workbook:
        print(f"Sheet title: {sheet.title}")

sheet_searcher(wb)


# access and store the appropriate worksheet to the variable 'ws'

ws = wb['Sheet']

# Print out the cell values for each row

for row in list(ws.values):
    print(row)

# Create a new column within that worksheet called order_amount

ws['F1'] = 'order_amount'

# save the latest changes
wb.save("week_2/spreadsheets/inventory.xlsx")