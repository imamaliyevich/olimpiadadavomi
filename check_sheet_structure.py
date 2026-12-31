import openpyxl

wb = openpyxl.load_workbook('Tayyori - 101 ta grant - kodli - grant foizili.xlsx', data_only=True)

# Check 1-sinf sheet
print("=" * 60)
print("1-SINF SHEET STRUKTURA:")
print("=" * 60)
ws1 = wb["1 - sinf o'z.ru "]
print(f"Max row: {ws1.max_row}, Max col: {ws1.max_column}")
print("\nFirst 5 rows:")
for i in range(1, min(6, ws1.max_row + 1)):
    row_data = [ws1.cell(i, j).value for j in range(1, min(14, ws1.max_column + 1))]
    print(f"Row {i}: {row_data}")

print("\n" + "=" * 60)
print("8-SINF SHEET STRUKTURA (working):")
print("=" * 60)
ws8 = wb["8 - sinf"]
print(f"Max row: {ws8.max_row}, Max col: {ws8.max_column}")
print("\nFirst 5 rows:")
for i in range(1, min(6, ws8.max_row + 1)):
    row_data = [ws8.cell(i, j).value for j in range(1, min(14, ws8.max_column + 1))]
    print(f"Row {i}: {row_data}")

# Check all sheets for data
print("\n" + "=" * 60)
print("BARCHA SHEET'LAR:")
print("=" * 60)
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    total_rows = sum(1 for row in ws.iter_rows(min_row=4, values_only=True) if row and row[0])
    print(f"{sheet_name}: {ws.max_row} qator, {ws.max_column} ustun, {total_rows} ta ma'lumot")
