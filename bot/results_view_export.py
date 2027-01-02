"""
Export results view statistics to Excel
"""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


def export_results_view_to_excel(users_data):
    """
    Export users who viewed results to Excel file
    
    Args:
        users_data: List of dict with user info
        
    Returns:
        str: File path of created Excel file
    """
    try:
        wb = Workbook()
        ws = wb.active
        ws.title = "Natijani Ko'rganlar"
        
        # Title
        ws.merge_cells('A1:K1')
        title_cell = ws['A1']
        title_cell.value = "NATIJANI KO'RGANLAR RO'YXATI"
        title_cell.font = Font(size=16, bold=True)
        title_cell.alignment = Alignment(horizontal='center', vertical='center')
        title_cell.fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        title_cell.font = Font(size=16, bold=True, color='FFFFFF')
        ws.row_dimensions[1].height = 30
        
        # Headers
        headers = ['№', 'F.I.SH', 'Telefon', 'Maktab', 'Maxsus Kod', 'Grant %', 'Tekshirish', 'Limit', 'Foydalanasizmi?', 'Qatnashganmi?', 'Oxirgi tekshirish']
        header_fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
        header_font = Font(bold=True, size=11)
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=2, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
        
        # Data rows
        for idx, user in enumerate(users_data, 1):
            row = idx + 2
            
            # Limit holati
            check_count = user.get('result_check_count', 0)
            if check_count >= 3:
                limit_status = '🔴 Limitga yetdi'
                fill_color = 'FFE6E6'
            elif check_count >= 2:
                limit_status = '🟡 2 marta'
                fill_color = 'FFF9E6'
            else:
                limit_status = '🟢 1 marta'
                fill_color = 'E6FFE6'
            
            # Oxirgi tekshirish
            last_check = user.get('last_check_time', '—')
            if last_check and last_check != '—':
                try:
                    last_check = last_check.strftime('%Y-%m-%d %H:%M')
                except:
                    pass
            
            # Grant foizi
            grant_percent = user.get('grant_percent', None)
            if grant_percent is not None:
                grant_text = f"{grant_percent}%"
            else:
                grant_text = '—'
            
            # Foydalanasizmi?
            will_use = user.get('will_use_grant', None)
            if will_use is None:
                foydalan_text = '—'
                foydalan_color = 'FFFFFF'
            elif will_use:
                foydalan_text = '✅ Ha'
                foydalan_color = 'C6EFCE'
            else:
                foydalan_text = '❌ Yo\'q'
                foydalan_color = 'FFC7CE'
            
            # Qatnashganmi?
            qatnash_text = '✅ Ha' if will_use is not None else '❌ Yo\'q'
            qatnash_color = 'C6EFCE' if will_use is not None else 'FFC7CE'
            
            data = [
                idx,
                user.get('fullname', '—') or '—',
                user.get('phone', '—') or '—',
                user.get('school', '—') or '—',
                user.get('maxsus_kod', '—') or '—',
                grant_text,
                check_count,
                limit_status,
                foydalan_text,
                qatnash_text,
                last_check
            ]
            
            for col, value in enumerate(data, 1):
                cell = ws.cell(row=row, column=col, value=value)
                cell.alignment = Alignment(horizontal='center' if col in [1, 6, 7, 8] else 'left', vertical='center')
                cell.border = Border(
                    left=Side(style='thin'),
                    right=Side(style='thin'),
                    top=Side(style='thin'),
                    bottom=Side(style='thin')
                )
                
                # Color based on column
                if col == 9:  # Foydalanasizmi?
                    cell.fill = PatternFill(start_color=foydalan_color, end_color=foydalan_color, fill_type='solid')
                elif col == 10:  # Qatnashganmi?
                    cell.fill = PatternFill(start_color=qatnash_color, end_color=qatnash_color, fill_type='solid')
                else:
                    cell.fill = PatternFill(start_color=fill_color, end_color=fill_color, fill_type='solid')
        
        # Column widths
        ws.column_dimensions['A'].width = 5   # №
        ws.column_dimensions['B'].width = 30  # F.I.SH
        ws.column_dimensions['C'].width = 18  # Telefon
        ws.column_dimensions['D'].width = 30  # Maktab
        ws.column_dimensions['E'].width = 15  # Maxsus Kod
        ws.column_dimensions['F'].width = 10  # Grant %
        ws.column_dimensions['G'].width = 12  # Tekshirish
        ws.column_dimensions['H'].width = 18  # Limit
        ws.column_dimensions['I'].width = 16  # Foydalanasizmi?
        ws.column_dimensions['J'].width = 16  # Qatnashganmi?
        ws.column_dimensions['K'].width = 20  # Oxirgi tekshirish
        
        # Summary statistics at the bottom
        summary_row = len(users_data) + 4
        
        ws.merge_cells(f'A{summary_row}:K{summary_row}')
        summary_cell = ws[f'A{summary_row}']
        summary_cell.value = "UMUMIY STATISTIKA"
        summary_cell.font = Font(size=12, bold=True)
        summary_cell.alignment = Alignment(horizontal='center', vertical='center')
        summary_cell.fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        summary_cell.font = Font(size=12, bold=True, color='FFFFFF')
        
        # Statistics
        total_users = len(users_data)
        total_checks = sum(u.get('result_check_count', 0) for u in users_data)
        limit_reached = len([u for u in users_data if u.get('result_check_count', 0) >= 3])
        avg_checks = total_checks / total_users if total_users > 0 else 0
        
        # Grant feedback statistics
        qatnashgan = len([u for u in users_data if u.get('will_use_grant') is not None])
        foydalanadi = len([u for u in users_data if u.get('will_use_grant') is True])
        foydalanmaydi = len([u for u in users_data if u.get('will_use_grant') is False])
        qatnashmagan = total_users - qatnashgan
        
        stats_data = [
            ['Jami foydalanuvchilar:', total_users],
            ['Jami tekshirishlar:', total_checks],
            ['Limitga yetganlar:', limit_reached],
            ['O\'rtacha tekshirish:', f"{avg_checks:.1f} marta"],
            ['', ''],
            ['Savol javobi berganlar:', qatnashgan],
            ['✅ Foydalanadi:', foydalanadi],
            ['❌ Foydalanmaydi:', foydalanmaydi],
            ['❌ Javob bermagan:', qatnashmagan]
        ]
        
        for i, (label, value) in enumerate(stats_data):
            row = summary_row + 1 + i
            ws.merge_cells(f'A{row}:F{row}')
            label_cell = ws[f'A{row}']
            label_cell.value = label
            label_cell.font = Font(bold=True)
            label_cell.alignment = Alignment(horizontal='right', vertical='center')
            
            ws.merge_cells(f'G{row}:K{row}')
            value_cell = ws[f'G{row}']
            value_cell.value = value
            value_cell.font = Font(size=11)
            value_cell.alignment = Alignment(horizontal='left', vertical='center')
        
        # Save file
        filename = f"natijani_korgan_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.xlsx"
        wb.save(filename)
        
        logger.info(f"✅ Excel file created: {filename}")
        return filename
        
    except Exception as e:
        logger.error(f"Error creating Excel: {e}")
        return None
