from openpyxl import load_workbook

wb = load_workbook('1 - SINF  101 - GRANT BOT UN.xlsx', data_only=True)
ws = wb.active

print('Checking all rows from 1-20:\n')

for i in range(1, 35):
    row = list(ws[i])
    values = [cell.value for cell in row[:11]]  # First 11 columns
    
    if any(v for v in values):  # Agar biron-bir ustunda ma'lumot bo'lsa
        print(f'Row {i}: {values}')
        
print('\n\nLooking for student data:')
print('=' * 100)

for i in range(1, 35):
    row_data = list(ws.iter_rows(min_row=i, max_row=i, values_only=True))[0]
    
    # Check if this looks like student data
    if row_data[0] and isinstance(row_data[0], int) and row_data[1]:
        num = row_data[0]
        fio = row_data[1]
        sinf = row_data[2]
        kod = row_data[10] if len(row_data) > 10 else None
        
        print(f'Row {i:2d}: #{num:2d} | {str(fio):40s} | Sinf: {sinf} | Kod: {kod}')
