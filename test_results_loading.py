import sys
sys.path.insert(0, 'bot')
from results_handler import load_results_from_excel

results = load_results_from_excel('1 - SINF  101 - GRANT BOT UN.xlsx')
print(f'Total results loaded: {len(results)}')
print('\nFirst 10 maxsus kodlar:')
for i, (kod, data) in enumerate(list(results.items())[:10], 1):
    print(f'{i}. Kod: "{kod}" -> {data["fio"]} (Grant: {data["grant_foiz"]})')

print('\n\nChecking specific codes:')
test_codes = ['4472', '9442', '1111']
for code in test_codes:
    if code in results:
        print(f'✓ Code {code} found: {results[code]["fio"]}')
    else:
        print(f'✗ Code {code} NOT found')
        
print(f'\n\nAll keys in results: {list(results.keys())[:10]}')
