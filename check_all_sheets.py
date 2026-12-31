import openpyxl

wb = openpyxl.load_workbook('Tayyori - 101 ta grant - kodli - grant foizili.xlsx', data_only=True)

total = 0
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    count = 0
    for row in ws.iter_rows(min_row=4, values_only=True):
        if row and row[0] and len(row) > 12 and row[12]:
            count += 1
    print(f'{sheet_name}: {count} ta o\'quvchi')
    total += count

print(f'\n✅ JAMI: {total} ta o\'quvchi')
