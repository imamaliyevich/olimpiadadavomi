from openpyxl import load_workbook

wb = load_workbook('1 - SINF  101 - GRANT BOT UN.xlsx', data_only=True)
ws = wb.active

# Check header row
header_row = list(ws[2])  # Row 2 has subject headers
print('Row 2 (Subject headers):')
for i, cell in enumerate(header_row[:15]):
    print(f'  Column {i}: {cell.value}')

print('\n\nRow 3 (Column headers):')
header_row3 = list(ws[3])
for i, cell in enumerate(header_row3[:15]):
    print(f'  Column {i}: {cell.value}')

# Check a sample data row
print('\n\nSample data row (Row 4):')
data_row = list(ws[4])
for i, cell in enumerate(data_row[:15]):
    print(f'  Column {i}: {cell.value}')
