"""Offline extraction of the author-compiled October 2014 workbook. No interpolation or refresh."""
import csv,hashlib,json,math,pathlib,warnings
import openpyxl
warnings.filterwarnings('ignore',message='Unknown extension is not supported')
ROOT=pathlib.Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'archive/manifest.json').read_text())
raw=ROOT/'archive/great-acceleration-data.xlsx'
assert hashlib.sha256(raw.read_bytes()).hexdigest()==manifest['files'][0]['sha256'],'Archive changed'
w=openpyxl.load_workbook(raw,data_only=True,read_only=True)
meta=json.loads((ROOT/'scripts/series.json').read_text()); assert len(meta)==24 and len(w.sheetnames)==25
out=[];ind=[];coverage=[]
for m in meta:
 rows=list(w[m['sheet']].values)
 heads=[(i,r) for i,r in enumerate(rows) if any(isinstance(v,str) and v.strip().lower() in ('year','year ad') for v in r)]
 assert len(heads)==1,m['sheet'];h,header=heads[0]
 yc=next(i for i,v in enumerate(header) if isinstance(v,str) and v.strip().lower() in ('year','year ad'))
 cm={}
 if m['domain']=='earth-system':cm={'world':1}
 else:
  for i,v in enumerate(header):
   t=str(v or '').lower()
   for region,token in [('oecd','oecd'),('oecd','oedc'),('brics','brics'),('rest','rest'),('world','world')]:
    if token in t:cm[region]=i
  if not cm: cm={'world':yc+1}
 assert 'world' in cm,m['sheet']
 unit=m['unit']
 if m['id']=='domesticated-land':unit='fraction of land area (source values; caption says Percentage)'
 notes=' '.join(str(v) for r in rows[:h] for v in r[:1] if v is not None).strip()
 ind.append([m['id'],m['domain'],m['name'],unit,m['sheet'],notes])
 count=0
 for row in rows[h+1:]:
  yr=row[yc]
  if yr is None:continue
  year_note=''
  if m['id']=='international-tourism' and yr=='2010*':
   yr=2010;year_note='asterisk on year in source' 
  assert isinstance(yr,(int,float)) and not isinstance(yr,bool),(m['sheet'],yr)
  assert 1700<=yr<=2050 and math.isfinite(yr)
  for region,col in cm.items():
   v=row[col]
   if v is None or v=='#N/A':continue
   assert isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v),(m['sheet'],yr,region,v)
   note='projection beyond compilation year' if yr>2014 else year_note
   if m['id']=='n2o' and len(row)>2 and row[2]: note=str(row[2])+' (source note)'
   out.append([m['id'],region,yr,v,unit,note]);count+=1
 assert count>0
 for region in cm:
  rr=[r for r in out if r[0]==m['id'] and r[1]==region]
  if rr:coverage.append([m['id'],region,len(rr),min(r[2] for r in rr),max(r[2] for r in rr)])
keys=[tuple(r[:3]) for r in out];assert len(set(keys))==len(keys)
assert len(set(r[0] for r in out))==24
assert next(r[3] for r in out if r[:3]==['co2','world',2013.5])==392.8
assert next(r[3] for r in out if r[:3]==['nitrogen','world',1700])==0
assert next(r[3] for r in out if r[:3]==['population','world',2010])==6.908492945999999
assert sum(r[2]>2014 for r in out)==2
expected=ROOT/'scripts/coverage-expected.json'
if expected.exists():assert coverage==json.loads(expected.read_text()),'Series coverage changed'
else:expected.write_text(json.dumps(coverage,indent=2)+'\n')
def write(name,head,rows):
 with (ROOT/'data'/name).open('w',newline='',encoding='utf-8') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(head);wr.writerows(rows)
write('observations.csv',['indicator_id','region','year','value','unit','note'],sorted(out,key=lambda r:tuple(r[:3])))
write('indicators.csv',['indicator_id','domain','indicator','unit','source_sheet','source_caption'],ind)
write('coverage.csv',['indicator_id','region','observations','first_year','last_year'],coverage)
print(f'{len(out)} observations; 24 indicators; {len(coverage)} indicator-region series; range {min(r[2] for r in out)}–{max(r[2] for r in out)}; 2 source projections beyond 2014')
