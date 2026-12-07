import json
from pathlib import Path

DATA = Path('data')

print('=== VERIFICACION DE DATOS ===')

# 1. Verificar books.json
try:
    books = json.loads((DATA / 'books.json').read_text(encoding='utf-8'))
    print('books.json:', len(books.get('libros', [])), 'libros')
except Exception as e:
    print('books.json ERROR:', e)

# 2. Verificar reading-routes.json
try:
    routes = json.loads((DATA / 'reading-routes.json').read_text(encoding='utf-8'))
    print('reading-routes.json:', len(routes.get('rutas', [])), 'rutas')
except Exception as e:
    print('reading-routes.json ERROR:', e)

# 3. Verificar factions.json
try:
    factions = json.loads((DATA / 'factions.json').read_text(encoding='utf-8'))
    facs = factions.get('facciones', [])
    total = len(facs)
    solo_40k = [f for f in facs if f.get('universo') == '40k' and not f.get('parent')]
    solo_aos = [f for f in facs if f.get('universo') == 'aos' and not f.get('parent')]
    subfacciones = [f for f in facs if f.get('parent')]
    print('factions.json:', total, 'entradas')
    print('  - 40K matrices:', len(solo_40k))
    print('  - AoS matrices:', len(solo_aos))
    print('  - Subfacciones:', len(subfacciones))
    print()
    print('Primeras 5 facciones 40K:')
    for f in solo_40k[:5]:
        print('  -', f.get('slug'), ':', f.get('nombre'))
except Exception as e:
    print('factions.json ERROR:', e)