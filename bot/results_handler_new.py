"""
Yangi Excel format uchun natijalarni o'qish - Tayyori 101 ta grant
"""
import os
import logging
from openpyxl import load_workbook

logger = logging.getLogger(__name__)

MONTHLY_FEE = 1700000  # Oylik kontrakt summasi


def load_results_from_excel(file_path):
    """Load results from new Excel format - supports multiple sheets with different structures"""
    try:
        # Load workbook with data_only=True to get calculated values
        wb = load_workbook(file_path, data_only=True)
        
        results = {}
        
        # Process all sheets
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            
            logger.info(f"Processing sheet: {sheet_name} (rows: {ws.max_row}, cols: {ws.max_column})")
            
            # Determine structure based on column count
            if ws.max_column >= 13:
                # 8-10 sinf struktura (13 ustun)
                # Struktura: №, F.I.O, Sinf, FAN1, To'g'ri1, Ball1, FAN2, To'g'ri2, Ball2, Umumiy, Grant%, Maktab, Kod
                for row in ws.iter_rows(min_row=4, values_only=True):
                    if not row or not row[0]:
                        continue
                    
                    if len(row) < 13:
                        continue
                    
                    try:
                        maxsus_kod = row[12]  # Column M (index 12)
                        if not maxsus_kod or maxsus_kod == 'MAXSUS KOD':
                            continue
                        
                        # Get fan names from row 3 or use from data
                        fan1_name = row[3] or 'Fan 1'
                        fan2_name = row[6] or 'Fan 2'
                        
                        # Skip formula results
                        fan1_ball = row[5] if not (isinstance(row[5], str) and row[5].startswith('=')) else 0
                        fan2_ball = row[8] if not (isinstance(row[8], str) and row[8].startswith('=')) else 0
                        umumiy_ball = row[9] if not (isinstance(row[9], str) and row[9].startswith('=')) else 0
                        
                        maxsus_kod_str = str(maxsus_kod).strip()
                        
                        # Parse grant percentage
                        grant_foiz = row[10]
                        grant_percent = 0
                        if grant_foiz is not None and grant_foiz != '':
                            try:
                                if isinstance(grant_foiz, str):
                                    grant_percent = float(grant_foiz.replace('%', '').strip())
                                elif isinstance(grant_foiz, (int, float)):
                                    if grant_foiz <= 1:
                                        grant_percent = grant_foiz * 100
                                    else:
                                        grant_percent = grant_foiz
                            except:
                                grant_percent = 0
                        
                        results[maxsus_kod_str] = {
                            'fio': str(row[1] or ''),
                            'sinf': str(row[2] or ''),
                            'subject1_name': str(fan1_name),
                            'subject2_name': str(fan2_name),
                            'fan1_togri': int(row[4]) if row[4] else 0,
                            'fan1_ball': float(fan1_ball) if fan1_ball else 0,
                            'fan2_togri': int(row[7]) if row[7] else 0,
                            'fan2_ball': float(fan2_ball) if fan2_ball else 0,
                            'umumiy_ball': float(umumiy_ball) if umumiy_ball else 0,
                            'grant_foiz': grant_percent / 100 if grant_percent > 1 else grant_percent,
                            'maktab': str(row[11] or 'Kiritilmagan')
                        }
                    except Exception as e:
                        logger.error(f"Error parsing 13-col row in {sheet_name}: {e}")
                        continue
            
            elif ws.max_column >= 11:
                # 1-7 sinf struktura (11 ustun)
                # Struktura: №, F.I.O, Sinf, To'g'ri1, Ball1, To'g'ri2, Ball2, Umumiy, Grant%, Maktab, Kod
                # Fan nomlari row 2'da
                fan1_name = ws.cell(row=2, column=4).value or 'MATEMATIKA'
                fan2_name = ws.cell(row=2, column=6).value or 'INGLIZ TILI'
                
                for row in ws.iter_rows(min_row=4, values_only=True):
                    if not row or not row[0]:
                        continue
                    
                    if len(row) < 11:
                        continue
                    
                    try:
                        maxsus_kod = row[10]  # Column K (index 10)
                        if not maxsus_kod or maxsus_kod == 'MAXSUS KOD':
                            continue
                        
                        # Skip formula results
                        fan1_ball = row[4] if not (isinstance(row[4], str) and row[4].startswith('=')) else 0
                        fan2_ball = row[6] if not (isinstance(row[6], str) and row[6].startswith('=')) else 0
                        umumiy_ball = row[7] if not (isinstance(row[7], str) and row[7].startswith('=')) else 0
                        
                        maxsus_kod_str = str(maxsus_kod).strip()
                        
                        # Parse grant percentage
                        grant_foiz = row[8]
                        grant_percent = 0
                        if grant_foiz is not None and grant_foiz != '':
                            try:
                                if isinstance(grant_foiz, str):
                                    grant_percent = float(grant_foiz.replace('%', '').strip())
                                elif isinstance(grant_foiz, (int, float)):
                                    if grant_foiz <= 1:
                                        grant_percent = grant_foiz * 100
                                    else:
                                        grant_percent = grant_foiz
                            except:
                                grant_percent = 0
                        
                        results[maxsus_kod_str] = {
                            'fio': str(row[1] or ''),
                            'sinf': str(row[2] or ''),
                            'subject1_name': str(fan1_name),
                            'subject2_name': str(fan2_name),
                            'fan1_togri': int(row[3]) if row[3] else 0,
                            'fan1_ball': float(fan1_ball) if fan1_ball else 0,
                            'fan2_togri': int(row[5]) if row[5] else 0,
                            'fan2_ball': float(fan2_ball) if fan2_ball else 0,
                            'umumiy_ball': float(umumiy_ball) if umumiy_ball else 0,
                            'grant_foiz': grant_percent / 100 if grant_percent > 1 else grant_percent,
                            'maktab': str(row[9] or 'Kiritilmagan')
                        }
                    except Exception as e:
                        logger.error(f"Error parsing 11-col row in {sheet_name}: {e}")
                        continue
        
        logger.info(f"Loaded {len(results)} results from new Excel format")
        return results
        
    except Exception as e:
        logger.error(f"Error loading Excel file: {e}")
        return {}


def format_result_message(result_data, maxsus_kod):
    """Format result message for user with HTML formatting"""
    from .messages import get_message
    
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
    
    # Grant foizini format qilish
    grant_percent = 0
    if grant_foiz is not None:
        if grant_foiz <= 1:
            grant_percent = grant_foiz * 100
        else:
            grant_percent = grant_foiz
    
    # Grant foiziga mos kontrakt summasi
    if grant_percent > 0:
        discount_amount = MONTHLY_FEE * (grant_percent / 100)
        monthly_payment = MONTHLY_FEE - discount_amount
        
        grant_message = (
            f"🎉 <b>TABRIKLAYMIZ! </b> 🎉\n\n"
            f"✨ Siz {int(grant_percent)}% li GRANT yutib oldingiz! ✨\n\n"
            f"💰 Standart oylik to'lov: <b>1 700 000</b> so'm\n\n"
            f"💰 Siz uchun maxsus oylik to'lov: <b>{int(monthly_payment):,}</b> so'm\n\n"
            f"💵 <b>Farzandingiz o'z bilimi orqali sizga har oy {int(discount_amount):,} so'm tejash imkoniyatini yaratdi! </b>"
        )
    else:
        monthly_payment = MONTHLY_FEE
        grant_message = f"💰 Oylik to'lov: <b>{int(monthly_payment):,}</b> so'm"
    
    # Xabarni formatlash
    message = (
        f"📊 <b>ELJAS SCHOOL 101 GRANT TANLOVI NATIJALARI</b>\n"
        f"━━━━━━━━━━━━━━\n\n"
        f"👤 <b>F.I.SH:</b> {fio}\n"
        f"🎓 <b>Sinf:</b> {sinf}\n"
        f"🏫 <b>Maktab:</b> {maktab}\n"
        f"🔑 <b>Maxsus kod:</b> {maxsus_kod}\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"📚 <b>FANLAR</b>\n\n"
        f"<b>{subject1}:</b>\n"
        f"   ✓ To'g'ri javoblar: {fan1_togri} ta\n"
        f"   📊 Ball: {fan1_ball_formatted}\n\n"
        f"<b>{subject2}:</b>\n"
        f"   ✓ To'g'ri javoblar: {fan2_togri} ta\n"
        f"   📊 Ball: {fan2_ball_formatted}\n\n"
        f"━━━━━━━━━━━━━━\n"
        f"🎯 <b>UMUMIY BALL:</b> {umumiy_ball_formatted}\n\n"
        f"{grant_message}\n"
        f"━━━━━━━━━━━━━━\n\n"
        f"📞 <b>Aloqa:</b> 732002010"
    )
    
    # Agar grant 0% bo'lsa, qo'shimcha xabar qo'shamiz
    if grant_percent == 0:
        no_grant_msg = get_message('uz', 'no_grant')
        message += f"\n\n{no_grant_msg}"
    
    return message
