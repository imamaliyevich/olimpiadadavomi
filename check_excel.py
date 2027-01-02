"""
Check created Excel file structure
"""
from openpyxl import load_workbook

filename = "natijani_korgan_2027-01-02_13-13-47.xlsx"

wb = load_workbook(filename)
ws = wb.active

print("=" * 80)
print("Excel File Structure Check")
print("=" * 80)

# Print headers (row 2)
print("\nHeaders (Row 2):")
for col in range(1, 12):
    value = ws.cell(row=2, column=col).value
    print(f"  {chr(64+col)}: {value}")

# Print first 5 data rows
print("\nFirst 5 Data Rows:")
for row in range(3, 8):
    print(f"\nRow {row-2}:")
    for col in range(1, 12):
        value = ws.cell(row=row, column=col).value
        col_name = ws.cell(row=2, column=col).value
        print(f"  {col_name}: {value}")

print("\n" + "=" * 80)
