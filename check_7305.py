from openpyxl import load_workbook

wb = load_workbook('1 - SINF  101 - GRANT BOT UN.xlsx', data_only=True)
ws = wb.active

print(f'Total rows in Excel: {ws.max_row}')

all_students = []
for row in ws.iter_rows(min_row=9, values_only=True):
    if row[0] and row[10]:  # Agar № va maxsus kod bo'lsa
        all_students.append({
            'num': row[0],
            'fio': row[1],
            'kod': str(row[10]).strip()
        })

print(f'\nTotal students with codes: {len(all_students)}')

# Check for 7305
kod_7305 = [s for s in all_students if s['kod'] == '7305']
if kod_7305:
    print(f'\n✓ Kod 7305 TOPILDI!')
    print(f'  F.I.O: {kod_7305[0]["fio"]}')
else:
    print(f'\n✗ Kod 7305 TOPILMADI!')

# Show all codes
print(f'\n\nBarcha maxsus kodlar ({len(all_students)} ta):')
for i, s in enumerate(all_students, 1):
    print(f'{i}. Kod: {s["kod"]:6s} - {s["fio"]}')
