"""
Utility functions
"""
import re
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

def validate_phone(phone: str) -> bool:
    """Validate phone number format"""
    # Remove spaces and dashes
    phone = phone.replace(' ', '').replace('-', '')
    
    # Check if it matches Uzbekistan phone format
    pattern = r'^\+?998\d{9}$'
    return bool(re.match(pattern, phone))

def format_datetime(dt_string: str) -> str:
    """Format datetime string to Tashkent timezone (UTC+5) for display only"""
    if not dt_string:
        return ''
    
    try:
        from datetime import timedelta
        
        # Parse ISO format datetime
        if isinstance(dt_string, str):
            # Remove microseconds and timezone suffix if present
            dt_clean = dt_string.split('.')[0].split('+')[0].split('Z')[0]
            
            if 'T' in dt_clean:
                # Parse datetime
                dt = datetime.fromisoformat(dt_clean)
                
                # Database stores UTC, add 5 hours for Tashkent display
                tashkent_dt = dt + timedelta(hours=5)
                
                return tashkent_dt.strftime('%Y-%m-%d %H:%M:%S')
            return dt_clean
        return str(dt_string)
    except Exception as e:
        return str(dt_string)

def export_to_excel(registrations: list, filename_prefix: str) -> str:
    """Export registrations to Excel file with organized sheets"""
    wb = Workbook()
    
    # Remove default sheet
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    
    # Group registrations by grade
    grades_dict = {}
    for reg in registrations:
        grade = reg.get('grade', 'Noma\'lum')
        if grade not in grades_dict:
            grades_dict[grade] = []
        grades_dict[grade].append(reg)
    
    # Sort grades in logical order
    grade_order = ['1-sinf (UZ)', '1-sinf (RU)', '2-sinf (UZ)', '2-sinf (RU)', 
                   '3-sinf', '4-sinf (UZ)', '4-sinf (RU)', '5-sinf', '6-sinf', 
                   '7-sinf', '8-sinf', '9-sinf', '10-sinf']
    
    sorted_grades = []
    for grade in grade_order:
        if grade in grades_dict:
            sorted_grades.append(grade)
    
    # Add any other grades not in the order
    for grade in grades_dict:
        if grade not in sorted_grades:
            sorted_grades.append(grade)
    
    # Style for headers
    header_fill = PatternFill(start_color='4CAF50', end_color='4CAF50', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=12)
    header_alignment = Alignment(horizontal='center', vertical='center')
    
    # Create sheet for each grade
    for grade in sorted_grades:
        grade_regs = grades_dict[grade]
        
        # Check if grade has specialty subjects (8-10)
        has_specialty = any(char in grade for char in ['8-sinf', '9-sinf', '10-sinf'])
        
        # Sort by specialty subjects if applicable
        if has_specialty:
            grade_regs.sort(key=lambda x: (
                x.get('specialty_subject1', ''), 
                x.get('specialty_subject2', '')
            ))
        
        # Create sheet
        sheet_name = grade.replace('sinf', 's')[:31]  # Excel sheet name limit
        ws = wb.create_sheet(title=sheet_name)
        
        # Define headers based on grade
        if has_specialty:
            headers = ['#', 'F.I.SH', 'Sinf', "Ta'lim tili", 'Maktab', 
                      '1-fan', '2-fan', 'Ota-ona F.I.SH', 'Telefon', 
                      "Qo'shimcha telefon", 'Sana']
        else:
            headers = ['#', 'F.I.SH', 'Sinf', "Ta'lim tili", 'Maktab', 
                      'Ota-ona F.I.SH', 'Telefon', "Qo'shimcha telefon", 'Sana']
        
        # Write headers
        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_alignment
        
        # Write data
        for idx, reg in enumerate(grade_regs, start=2):
            ws.cell(row=idx, column=1, value=idx-1)
            ws.cell(row=idx, column=2, value=reg.get('fullname', ''))
            ws.cell(row=idx, column=3, value=reg.get('grade', ''))
            ws.cell(row=idx, column=4, value=reg.get('education_language', ''))
            ws.cell(row=idx, column=5, value=reg.get('school', ''))
            
            if has_specialty:
                ws.cell(row=idx, column=6, value=reg.get('specialty_subject1', ''))
                ws.cell(row=idx, column=7, value=reg.get('specialty_subject2', ''))
                ws.cell(row=idx, column=8, value=reg.get('parent', ''))
                ws.cell(row=idx, column=9, value=reg.get('phone', ''))
                ws.cell(row=idx, column=10, value=reg.get('extra_phone', ''))
                ws.cell(row=idx, column=11, value=format_datetime(reg.get('created_at', '')))
            else:
                ws.cell(row=idx, column=6, value=reg.get('parent', ''))
                ws.cell(row=idx, column=7, value=reg.get('phone', ''))
                ws.cell(row=idx, column=8, value=reg.get('extra_phone', ''))
                ws.cell(row=idx, column=9, value=format_datetime(reg.get('created_at', '')))
        
        # Adjust column widths
        if has_specialty:
            column_widths = [5, 30, 12, 12, 25, 15, 15, 30, 18, 18, 20]
        else:
            column_widths = [5, 30, 12, 12, 25, 30, 18, 18, 20]
        
        for col, width in enumerate(column_widths, start=1):
            ws.column_dimensions[chr(64 + col)].width = width
    
    # Save file
    filename = f"{filename_prefix}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.xlsx"
    wb.save(filename)
    
    return filename
