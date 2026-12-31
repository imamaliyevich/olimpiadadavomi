import openpyxl

wb = openpyxl.load_workbook('Tayyori - 101 ta grant - kodli - grant foizili.xlsx', data_only=True)

print("=" * 70)
print("📊 YANGI EXCEL FAYL - BATAFSIL STATISTIKA")
print("=" * 70)

total = 0
details = []

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    # Count rows with data (row[0] exists and row has code at correct position)
    count = 0
    
    if ws.max_column >= 13:
        # 8-10 sinf format (13 columns, code at index 12)
        for row in ws.iter_rows(min_row=4, values_only=True):
            if row and row[0] and len(row) > 12 and row[12]:
                count += 1
    elif ws.max_column >= 11:
        # 1-7 sinf format (11 columns, code at index 10)
        for row in ws.iter_rows(min_row=4, values_only=True):
            if row and row[0] and len(row) > 10 and row[10]:
                count += 1
    
    details.append({
        'name': sheet_name,
        'count': count,
        'cols': ws.max_column
    })
    total += count

# Print results
for item in details:
    print(f"{item['name']:<20} | {item['count']:>3} ta o'quvchi | {item['cols']} ustun")

print("=" * 70)
print(f"✅ JAMI: {total} ta o'quvchi")
print("=" * 70)

# Check some grant percentages
print("\n🎯 GRANT FOIZLARI NAMUNAVIY:")
print("=" * 70)

# Check 8-sinf (13 columns)
ws8 = wb["8 - sinf"]
print("\n8-SINF (birinchi 5 ta):")
for i, row in enumerate(ws8.iter_rows(min_row=4, max_row=8, values_only=True), 1):
    if row and row[0]:
        name = row[1] if len(row) > 1 else 'N/A'
        grant = row[10] if len(row) > 10 else 'N/A'
        code = row[12] if len(row) > 12 else 'N/A'
        print(f"{i}. {name[:30]:<30} | Grant: {grant} | Kod: {code}")

# Check 1-sinf (11 columns)
ws1 = wb["1 - sinf o'z.ru "]
print("\n1-SINF (birinchi 5 ta):")
for i, row in enumerate(ws1.iter_rows(min_row=4, max_row=8, values_only=True), 1):
    if row and row[0]:
        name = row[1] if len(row) > 1 else 'N/A'
        grant = row[8] if len(row) > 8 else 'N/A'
        code = row[10] if len(row) > 10 else 'N/A'
        print(f"{i}. {name[:30]:<30} | Grant: {grant} | Kod: {code}")

print("=" * 70)
