from openpyxl import load_workbook

wb = load_workbook('1 - SINF  101 - GRANT BOT UN.xlsx', data_only=True)
ws = wb.active

print(f'Total rows in Excel: {ws.max_row}\n')

all_data = []
for i, row in enumerate(ws.iter_rows(min_row=9, values_only=True), 9):
    if not row[0]:  # Bo'sh qator
        continue
    
    num = row[0]
    fio = row[1] if row[1] else 'NO NAME'
    kod = row[10]
    grant = row[8]
    
    all_data.append({
        'row': i,
        'num': num,
        'fio': fio,
        'kod': str(kod).strip() if kod else 'YO\'Q',
        'grant': grant
    })
    
    print(f'{num}. {fio:40s} | Kod: {str(kod).strip() if kod else "YO\'Q":8s} | Grant: {grant}')

print(f'\n\nJami: {len(all_data)} ta o\'quvchi')

# Ko'dli va ko'dsiz o'quvchilar
with_code = [d for d in all_data if d['kod'] != 'YO\'Q']
without_code = [d for d in all_data if d['kod'] == 'YO\'Q']

print(f'\nKodli: {len(with_code)} ta')
print(f'Kodsiz: {len(without_code)} ta')

if without_code:
    print(f'\nKodsiz o\'quvchilar:')
    for s in without_code:
        print(f'  {s["num"]}. {s["fio"]} (Qator: {s["row"]})')

