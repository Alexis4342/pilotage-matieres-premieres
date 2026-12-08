import csv, io, json, datetime, urllib.request, statistics
from pathlib import Path
def series(code):
    url='https://fred.stlouisfed.org/graph/fredgraph.csv?id='+code+'&cosd=2022-01-01'
    with urllib.request.urlopen(url,timeout=60) as r:
        rows=csv.DictReader(io.StringIO(r.read().decode()))
        return [(list(row.values())[0],float(row[code])) for row in rows if row.get(code) not in (None,'','.')]
fx={}
for date,value in series('DEXUSEU'):
    if value>0: fx.setdefault(date[:7],[]).append(value)
today=datetime.date.today()
nickel=[{'month':date[:7],'usd_t':value,'eurkg':value/1000/statistics.mean(fx[date[:7]])} for date,value in series('PNICKUSDM') if date[:7] in fx and date[:7]<today.strftime('%Y-%m') and value>0][-36:]
if len(nickel)<24: raise RuntimeError('Historique insuffisant')
Path('market.json').write_text(json.dumps({'checked':today.isoformat(),'nickel':nickel},indent=2))
