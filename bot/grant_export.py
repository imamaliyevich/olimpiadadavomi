"""
Export grant feedback to Excel
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime
import os

def export_grant_feedback_to_excel(feedback_data, grade_name="Barcha"):
    """Export grant feedback data to Excel file"""
    
    if not feedback_data or len(feedback_data) == 0:
        return None
    
    # Create workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Grant Feedback"
    
    # Header style
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    # Headers
    headers = [
        "№",
        "F.I.O",
        "Telefon",
        "Sinf",
        "Maxsus kod",
        "Grant %",
        "Foydalanadi?",
        "Sabab",
        "Izoh",
        "Sana"
    ]
    
    # Write headers
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Write data
    for row_num, data in enumerate(feedback_data, 2):
        ws.cell(row=row_num, column=1).value = row_num - 1
        ws.cell(row=row_num, column=2).value = data.get('fullname', 'N/A')
        ws.cell(row=row_num, column=3).value = data.get('phone', 'N/A')
        ws.cell(row=row_num, column=4).value = data.get('sinf', 'N/A')
        ws.cell(row=row_num, column=5).value = data.get('maxsus_kod', 'N/A')
        ws.cell(row=row_num, column=6).value = data.get('grant_percent', 0)
        ws.cell(row=row_num, column=7).value = "Ha" if data.get('will_use_grant') else "Yo'q"
        ws.cell(row=row_num, column=8).value = data.get('reason', '') or ''
        ws.cell(row=row_num, column=9).value = data.get('custom_reason', '') or ''
        
        # Format date
        created_at = data.get('created_at')
        if created_at:
            if isinstance(created_at, str):
                ws.cell(row=row_num, column=10).value = created_at
            else:
                ws.cell(row=row_num, column=10).value = created_at.strftime('%Y-%m-%d %H:%M')
        else:
            ws.cell(row=row_num, column=10).value = ''
    
    # Adjust column widths
    column_widths = [5, 30, 15, 15, 12, 10, 12, 30, 40, 20]
    for col_num, width in enumerate(column_widths, 1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(col_num)].width = width
    
    # Save file
    filename = f"grant_feedback_{grade_name}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.xlsx"
    wb.save(filename)
    
    return filename
