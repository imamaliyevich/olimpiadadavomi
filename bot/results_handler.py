"""
Olimpiada natijalarini Excel fayldan o'qish va yuborish
"""
import os
import logging
from openpyxl import load_workbook

logger = logging.getLogger(__name__)

MONTHLY_FEE = 1700000  # Oylik kontrakt summasi


def load_results_from_excel(file_path):
    """Load results from Excel file"""
    try:
        # Load workbook with data_only=True to get calculated values
        wb = load_workbook(file_path, data_only=True)
        ws = wb.active
        
        # Get subject names from row 2
        subject1_name = ws.cell(row=2, column=4).value or "Fan 1"  # Column D (index 3+1)
        subject2_name = ws.cell(row=2, column=6).value or "Fan 2"  # Column F (index 5+1)
        
        results = {}
        
        # Excel'dan ma'lumotlarni o'qish (4-qatordan boshlanadi - header 3-qatorda)
        for row in ws.iter_rows(min_row=4, values_only=True):
            if not row[0]:  # Bo'sh qator
                continue
            
            # Row tuzilishi: №, F.I.O, Sinf, Fan1(to'g'ri), Fan1(ball), Fan2(to'g'ri), Fan2(ball), Umumiy ball, Grant %, Maktab, Maxsus kod
            try:
                num = row[0]
                fio = row[1]
                sinf = row[2]
                fan1_togri = row[3]
                fan1_ball = row[4]
                fan2_togri = row[5]
                fan2_ball = row[6]
                umumiy_ball = row[7]
                grant_foiz = row[8]
                maktab = row[9]
                maxsus_kod = row[10]
                
                # Skip if no code or if it's a formula result
                if not maxsus_kod or str(maxsus_kod).startswith('='):
                    continue
                
                # Maxsus kod bo'yicha saqlash
                maxsus_kod_str = str(maxsus_kod).strip()
                
                results[maxsus_kod_str] = {
                    'fio': fio or '',
                    'sinf': sinf or '',
                    'subject1_name': subject1_name,
                    'subject2_name': subject2_name,
                    'fan1_togri': int(fan1_togri) if fan1_togri else 0,
                    'fan1_ball': float(fan1_ball) if fan1_ball and not str(fan1_ball).startswith('=') else 0,
                    'fan2_togri': int(fan2_togri) if fan2_togri else 0,
                    'fan2_ball': float(fan2_ball) if fan2_ball and not str(fan2_ball).startswith('=') else 0,
                    'umumiy_ball': float(umumiy_ball) if umumiy_ball and not str(umumiy_ball).startswith('=') else 0,
                    'grant_foiz': grant_foiz if grant_foiz else None,
                    'maktab': maktab or 'Kiritilmagan'
                }
                
            except Exception as e:
                logger.error(f"Error parsing row: {e}")
                continue
        
        logger.info(f"Loaded {len(results)} results from Excel")
        return results
        
    except Exception as e:
        logger.error(f"Error loading Excel file: {e}")
        return {}


def format_result_message(result_data, maxsus_kod):
    """Format result message for user"""
    
    fio = result_data['fio']
    sinf = result_data['sinf']
    maktab = result_data['maktab']
    subject1 = result_data.get('subject1_name', 'Fan 1')
    subject2 = result_data.get('subject2_name', 'Fan 2')
    fan1_togri = result_data['fan1_togri']
    fan1_ball = result_data['fan1_ball']
    fan2_togri = result_data['fan2_togri']
    fan2_ball = result_data['fan2_ball']
    umumiy_ball = result_data['umumiy_ball']
    grant_foiz = result_data['grant_foiz']
    
    # Format ball numbers to 1 decimal place
    fan1_ball_formatted = f"{fan1_ball:.1f}"
    fan2_ball_formatted = f"{fan2_ball:.1f}"
    umumiy_ball_formatted = f"{umumiy_ball:.1f}"
    
    # Grant foizi yo'q bo'lsa
    if grant_foiz is None or grant_foiz == '' or str(grant_foiz).strip() == '':
        message = f"""🎓 O'QUVCHI MA'LUMOTLARI

👤 F.I.Sh.: {fio}
🏫 Maktab: {maktab}
📚 Sinf: {sinf}

1️⃣ {subject1}
• To'g'ri javoblar: {fan1_togri} ta
• Ball: {fan1_ball_formatted}

2️⃣ {subject2}
• To'g'ri javoblar: {fan2_togri} ta
• Ball: {fan2_ball_formatted}

📊 NATIJALAR

• Jami ball: {umumiy_ball_formatted}
• Grant: 0%

💰 TO'LOV MA'LUMOTLARI

• Oylik kontrakt: 1 700 000 so'm
• Grant chegirmasi: 0%
• O'quvchi to'laydigan summa: 1 700 000 so'm/oy

━━━━━━━━━━━━━━
🔐 Maxsus kod: {maxsus_kod}
📌 Eljas School"""
        
        return message
    
    # Grant foizini parse qilish
    try:
        if isinstance(grant_foiz, str):
            # Agar string bo'lsa va % belgisi bo'lsa
            grant_percent = float(grant_foiz.replace('%', '').strip())
        elif isinstance(grant_foiz, (int, float)):
            # Agar raqam bo'lsa
            if grant_foiz <= 1:
                # 0.5 -> 50%, 0.3 -> 30% (Excel kasr formatida)
                grant_percent = grant_foiz * 100
            else:
                # 50, 30 (to'g'ridan-to'g'ri foiz)
                grant_percent = grant_foiz
        else:
            grant_percent = 0
    except:
        grant_percent = 0
    
    # To'lov hisoblash
    grant_chegirma = MONTHLY_FEE * (grant_percent / 100)
    tolaydigan_summa = MONTHLY_FEE - grant_chegirma
    
    # Format numbers
    monthly_fee_formatted = f"{MONTHLY_FEE:,}".replace(',', ' ')
    grant_chegirma_formatted = f"{int(grant_chegirma):,}".replace(',', ' ')
    tolaydigan_formatted = f"{int(tolaydigan_summa):,}".replace(',', ' ')
    
    message = f"""🎓 O'QUVCHI MA'LUMOTLARI

👤 F.I.Sh.: {fio}
🏫 Maktab: {maktab}
📚 Sinf: {sinf}

1️⃣ {subject1}
• To'g'ri javoblar: {fan1_togri} ta
• Ball: {fan1_ball_formatted}

2️⃣ {subject2}
• To'g'ri javoblar: {fan2_togri} ta
• Ball: {fan2_ball_formatted}

📊 NATIJALAR

• Jami ball: {umumiy_ball_formatted}
• Grant: {int(grant_percent)}%

💰 TO'LOV MA'LUMOTLARI

• Oylik kontrakt: {monthly_fee_formatted} so'm
• Grant chegirmasi: {int(grant_percent)}%
• O'quvchi to'laydigan summa: {tolaydigan_formatted} so'm/oy

━━━━━━━━━━━━━━
🔐 Maxsus kod: {maxsus_kod}
📌 Eljas School"""
    
    return message


def get_grade_statistics(results, grade):
    """Get statistics for specific grade"""
    
    grade_results = {k: v for k, v in results.items() if grade.lower() in str(v['sinf']).lower()}
    
    if not grade_results:
        return None
    
    # Sort by ball (descending)
    sorted_results = sorted(grade_results.items(), key=lambda x: x[1]['umumiy_ball'], reverse=True)
    
    message = f"""📊 {grade.upper()} - UMUMIY NATIJALAR

Jami ishtirokchilar: {len(sorted_results)}

━━━━━━━━━━━━━━
🏆 TOP O'QUVCHILAR:

"""
    
    for i, (kod, data) in enumerate(sorted_results[:10], 1):  # Top 10
        grant_text = f"{data['grant_foiz']}" if data['grant_foiz'] else "❌"
        
        message += f"{i}. {data['fio']}\n"
        message += f"   🏫 {data['maktab']}\n"
        message += f"   📊 Ball: {data['umumiy_ball']}\n"
        message += f"   🏆 Grant: {grant_text}\n\n"
    
    message += "━━━━━━━━━━━━━━\n"
    message += "📌 Eljas School"
    
    return message
