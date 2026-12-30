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
        
        results = {}
        
        # Excel'dan ma'lumotlarni o'qish (9-qatordan boshlanadi)
        for row in ws.iter_rows(min_row=9, values_only=True):
            if not row[0]:  # Bo'sh qator
                continue
            
            # Row tuzilishi: №, F.I.O, Sinf, Mat(to'g'ri), Mat(ball), Ing(to'g'ri), Ing(ball), Umumiy ball, Grant %, Maktab, Maxsus kod
            try:
                num = row[0]
                fio = row[1]
                sinf = row[2]
                mat_togri = row[3]
                mat_ball = row[4]
                ing_togri = row[5]
                ing_ball = row[6]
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
                    'mat_togri': int(mat_togri) if mat_togri else 0,
                    'mat_ball': float(mat_ball) if mat_ball and not str(mat_ball).startswith('=') else 0,
                    'ing_togri': int(ing_togri) if ing_togri else 0,
                    'ing_ball': float(ing_ball) if ing_ball and not str(ing_ball).startswith('=') else 0,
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
    mat_togri = result_data['mat_togri']
    mat_ball = result_data['mat_ball']
    ing_togri = result_data['ing_togri']
    ing_ball = result_data['ing_ball']
    umumiy_ball = result_data['umumiy_ball']
    grant_foiz = result_data['grant_foiz']
    
    # Grant foizi yo'q bo'lsa
    if grant_foiz is None or grant_foiz == '' or str(grant_foiz).strip() == '':
        message = f"""❌ OLIMPIADA NATIJALARI

🎓 O'QUVCHI MA'LUMOTLARI

👤 F.I.Sh.: {fio}
🏫 Maktab: {maktab}
📚 Sinf: {sinf}

📊 NATIJALAR

1️⃣ Matematika:
• To'g'ri javoblar: {mat_togri} ta
• Ball: {mat_ball}

2️⃣ Ingliz tili:
• To'g'ri javoblar: {ing_togri} ta
• Ball: {ing_ball}

• Jami ball: {umumiy_ball}

━━━━━━━━━━━━━━

😔 Afsuski, sizning ko'rsatkichlaringiz grant yutish uchun yetarli emas.

Ammo siz 100% to'lovni amalga oshirib, Eljas School'da o'qishingiz mumkin!

💰 TO'LOV MA'LUMOTLARI:
• Oylik kontrakt: 1,700,000 so'm

📞 Bizga murojaat qiling va biz sizni kutamiz!

━━━━━━━━━━━━━━
🔐 Maxsus kod: {maxsus_kod}
📌 Eljas School"""
        
        return message
    
    # Grant foizi bor bo'lsa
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
    
    message = f"""✅ OLIMPIADA NATIJALARI

🎓 O'QUVCHI MA'LUMOTLARI

👤 F.I.Sh.: {fio}
🏫 Maktab: {maktab}
📚 Sinf: {sinf}

📊 NATIJALAR

1️⃣ Matematika:
• To'g'ri javoblar: {mat_togri} ta
• Ball: {mat_ball}

2️⃣ Ingliz tili:
• To'g'ri javoblar: {ing_togri} ta
• Ball: {ing_ball}

• Jami ball: {umumiy_ball}
🏆 Grant: {int(grant_percent)}%

💰 TO'LOV MA'LUMOTLARI

• Oylik kontrakt: {monthly_fee_formatted} so'm
• Grant chegirmasi: -{grant_chegirma_formatted} so'm ({int(grant_percent)}%)
• O'quvchi to'laydigan summa: {tolaydigan_formatted} so'm/oy

━━━━━━━━━━━━━━
🔐 Maxsus kod: {maxsus_kod}
📌 Eljas School

🎉 TABRIKLAYMIZ! Siz grantga sazovor bo'ldingiz!"""
    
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
