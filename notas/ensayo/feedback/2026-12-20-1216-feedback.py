"""Etiquetas y conteos del feedback de ensayo (synthetic). Uso: python3 2026-12-20-1216-feedback.py
Una entrada puede mencionar mas de un tema: el primero es el principal y define el tipo."""
import csv, re, collections as C
from pathlib import Path
D = Path(__file__).parent
TEMAS = {  # clave: (nombre, parte, tipo)
 'identidad': ('No saben quien esta del otro lado', 'oferta y pago', 'complaint'),
 'momento':   ('Sin aumento cercano no ven para que pagar', 'oferta y cobro mensual', 'complaint'),
 'demora':    ('Las respuestas tardan', 'atencion', 'complaint'),
 'valor':     ('Aplican el aumento sin cuenta ni discusion', 'aviso y pagos', 'praise'),
 'aviso':     ('El aviso llega tarde', 'aviso del aumento', 'complaint'),
 'inquilino': ('Quieren que el servicio le escriba al inquilino', 'aviso y pagos', 'request'),
 'datos':     ('Miedo a mandar los datos', 'alta', 'complaint'),
 'precio':    ('El precio parece bien', 'precio', 'praise'),
 'alta':      ('El alta es facil', 'alta', 'praise'),
 'error':     ('Error nuestro en indice, fecha o monto', 'alta y aviso', 'bug'),
 'registro':  ('Piden un registro para guardar', 'pagos', 'request'),
 'ajena':     ('Se van porque termina el alquiler', 'baja', 'sin-tipo'),
 'debil':     ('Mencion unica', 'varias', 'request'),
 'fuera':     ('Fuera de alcance', '-', '-'),
}
T = {
 'identidad': '1 3 5 6 11 18 24 27 32 39 42 51 52 58 63 71 73 96',
 'momento': '2 8 14 16 20 25 37 44 45 54 61 64 74 75 77 81 85 86',
 'demora': '21 30 40 48 55 59 62 66 78 82 83 91 99 100 101 104 108',
 'valor': '17 33 36 38 43 46 88 98 110 114 117 119',
 'aviso': '92 93 94 95 97 102 105 112 113 120',
 'inquilino': '23 49 65 67 87 106 111',
 'datos': '9 13 29 35 53 70 79',
 'precio': '7 34 68 84',
 'alta': '4 10 26 57',
 'error': '15 50 60',
 'ajena': '28 116',
 'debil': '56 72 90 109 118',
 'fuera': '12 19 22 31 41 47 69 76 80 89 103 107 115',
}
SEC = {18:['datos'],53:['identidad'],16:['precio'],84:['valor'],114:['precio'],117:['precio'],
       104:['valor'],36:['registro'],57:['registro'],110:['registro']}
TIPO = {49:'usability',72:'bug'}
tag = {}
for k,v in T.items():
    for n in map(int,v.split()):
        assert n not in tag, n
        tag[n] = [k]+SEC.get(n,[])
rows = list(csv.DictReader(open(D/'feedback-synthetic.csv',encoding='utf-8')))
assert len(rows)==120 and {int(r['id'][1:]) for r in rows}==set(tag)
for r in rows:
    n=int(r['id'][1:]); r['t']=tag[n]; r['tipo']=TIPO.get(n,TEMAS[tag[n][0]][2])
    m=re.search(r'(\d) unidades',r['autor']); r['u']=int(m[1]) if m else None
with open(D/'2026-12-20-1216-feedback-etiquetado.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','fuente','fecha','user_id','tema','temas_secundarios','parte','tipo'])
    for r in rows: w.writerow([r['id'],r['fuente'],r['fecha'],r['user_id'],r['t'][0],'|'.join(r['t'][1:]),TEMAS[r['t'][0]][1],r['tipo']])
IN=[r for r in rows if r['t'][0]!='fuera']; N=len(IN)
print('total',len(rows),'en alcance',N,'periodo',min(r['fecha'] for r in rows),max(r['fecha'] for r in rows))
print('fuentes total',C.Counter(r['fuente'] for r in rows)); print('fuentes alcance',C.Counter(r['fuente'] for r in IN))
print('tipos',C.Counter(r['tipo'] for r in IN)); print('mes',sorted(C.Counter(r['fecha'][:7] for r in IN).items()))
U={r['user_id']:r['u'] for r in IN if r['user_id'] and r['u']}
print('duenos en alcance',len(U),'por unidades',sorted(C.Counter(U.values()).items()))
print('entradas por dueno',C.Counter(r['user_id'] for r in IN if r['user_id']).most_common(12))
for k in TEMAS:
    x=[r for r in rows if k in r['t']]
    d=sorted({r['user_id'] for r in x if r['user_id']})
    print(f"\n{k}: {len(x)} ({len(x)/N:.1%}) principal={sum(r['t'][0]==k for r in x)} duenos={len(d)} {[(i,U.get(i)) for i in d]}")
    print('  ',dict(C.Counter(r['fuente'] for r in x)),sorted(C.Counter(r['fecha'][:7] for r in x).items()),x[0]['fecha'],x[-1]['fecha'])
print('\nbajas',C.Counter(r['t'][0] for r in rows if r['fuente'].startswith('motivo')))
# Cruces por segmento. "Activos" = duenos cuyo texto muestra que pagaron o usan el servicio (lectura nuestra).
ACT={'D01','D03','D06','D11','D14','D18','D19','D26','D33','D37'}
conf={r['user_id'] for r in IN if r['user_id'] and {'identidad','datos'}&set(r['t'])}
mom={r['user_id'] for r in IN if r['user_id'] and 'momento' in r['t']}
for nom,g in (('activos',ACT),('no activos',set(U)-ACT),('desconfianza',conf),('momento sin alta',mom-ACT)):
    print(nom,len(g),'con 2 unidades:',sum(U[i]==2 for i in g),sorted(g))
print('desconfianza entradas',sum(bool({'identidad','datos'}&set(r['t'])) for r in IN))
