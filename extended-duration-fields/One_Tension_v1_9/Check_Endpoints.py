"""Check reported one-square endpoints by reverse exact elimination.
Run with no argument for the saved receipt or give a fresh replay JSON path.
This tests the reported endpoints under the stated tail inequality.
"""
from fractions import Fraction as F
import json
from pathlib import Path as P
import sys
if not __debug__:
 raise SystemExit("Use Python without -O. The checks require assertions.")
source=P(sys.argv[1]) if len(sys.argv)>1 else P(__file__).resolve().parent/'One_Tension_Receipt_v1_9.json'
r=json.loads(source.read_text())
rows=r['spectral']['enclosures']
assert len(rows)==5 and {F(x['g']) for x in rows}=={F(1,k) for k in (1,5,10,20)}|{F(2,5)}
assert all(F(x['a'])==1 for x in rows)

for row in r['spectral']['enclosures']:
 g,a=map(F,[row['g'],row['a']]);d=g*g/(2*a);t=2/(a*g*g)
 assert all(len(row[b])==2 and F(row[b][0])<F(row[b][1]) for b in ('ground','first','gap'))
 if g==1: assert row['gap']==['3.26909918549','3.26909918555']
 for k,b in enumerate(['ground','first']):
  m=row['retained_modes'][k]
  for j,x in enumerate(map(F,row[b])):
   tail=d*m*(m+2)-x
   assert tail>0
   for corr in [0,t*t/tail]:
    neg=0;sub=0
    for n in reversed(range(m)):
     pivot=d*n*(n+2)+2*t-x-sub-(corr if n==m-1 else 0)
     assert pivot
     neg+=pivot<0;sub=t*t/pivot
    assert neg==k+j,(g,x,neg)
 assert all(F(row['first'][i])-F(row['ground'][1-i])==F(row['gap'][i]) for i in (0,1))
 assert F(row['gap'][0])>=3*d==F(row['one_tension_floor'])
 print(g,m,row['gap'])
