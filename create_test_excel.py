#!/usr/bin/env python3
"""
Create test Excel file with olimpiada results
"""
from openpyxl import Workbook

# Create workbook
wb = Workbook()
ws = wb.active
ws.title = "Лист1"

# Headers (row 9)
headers = ["", " ELJAS SCHOOL  da o'tkazilgan GRANT tanlovi natijalari"]
ws.append(headers)

# Sub-headers (rows 2-8 empty for formatting)
for _ in range(7):
    ws.append([])

# Column headers (row 9)
column_headers = ["", "F.I.O", "Sinf", "Tog'ri javob", "Ball", "Tog'ri javob", "Ball", "Umumiy ball", "Grant foizi", "MAKTAB", "MAXSUS KOD"]
ws.append(column_headers)

# Data rows (starting from row 10)
data = [
    [1, "RO'ZMATOVA LAZIZA", "1 - O'Z", 29, 60.9, 23, 48.3, 109.2, "100%", "26 - M", "7305"],
    [2, "YO'LDOSHALIYEV MUHAMMADUMAR", "1 - O'Z", 29, 60.9, 17, 35.7, 96.6, "50%", "43 - M", "3761"],
    [3, "FARXODOV BILOL", "1 - O'Z", 28, 58.8, 10, 21, 79.8, "50%", "27 - M", "6858"],
    [4, "ALISHEROV HUMOYUN", "1 - O'Z", 28, 58.8, 7, 14.7, 73.5, "50%", "1-IDUM", "4721"],
    [5, "SOBIROV HUMOYUN", "1 - O'Z", 27, 56.7, 8, 16.8, 73.5, "50%", "9 - M", "1457"],
    [6, "SOYIPOV JASURBEK", "2 - O'Z", 15, 31.5, 15, 31.5, 63, "40%", "19 - m", "1111"],
    [7, "TO'YCHIBOYEV NURMUHAMMAD", "1 - O'Z", 8, 16.8, 8, 16.8, 33.6, "", "21 - M", "4831"],
]

for row_data in data:
    ws.append(row_data)

# Save
filename = "1 - SINF 101 - GRANT BOT UN.xlsx"
wb.save(filename)

print(f"✅ Excel fayl yaratildi: {filename}")
print(f"   Jami {len(data)} ta natija")
print()
print("Test kodlari:")
for i, row in enumerate(data, 1):
    print(f"   {i}. {row[1]} - Kod: {row[10]} - Grant: {row[8]}")
