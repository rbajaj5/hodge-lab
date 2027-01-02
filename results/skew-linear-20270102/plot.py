"""Render the counts recorded in jets, sweep, pairs and branches."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent
klein = base.parent / 'klein-five-20270102'
read = lambda p: json.loads(p.read_text(encoding="utf-8"))
data = read(base/'jets.json')
r = data["records"]
assert len(r)==291 and all(row[j]['gap']==0 for j in ['1','5'] for row in r)
assert data['controls'][0]['1']['gap']==1
stages = read(klein/'sweep.json')['counts']
pairs = read(klein/'pairs.json')['counts']
final = read(klein/'branches.json')['counts']
fig = plt.figure(figsize=(11,6.8),dpi=170)
ink,grey,green,navy,light = '#102e46','#486172','#087e72','#325b8d','#dce4eb'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
                     'ytick.color':ink,'xtick.color':grey,'font.size':10})
fig.text(.05,.937,"Divisor tests and septic supports",weight='bold',size=20)
fig.text(.05,.885,"01   /   SKEW     •     TWO ORDINARY POINTS",weight='bold',size=10,color=green)
fig.text(.05,.838,"No rank increase in either row. The separate Fermat control rises from 15 to 16 in row 1.",size=11)
ax=fig.add_axes([.219,.61,.727,.184])
legend=['Empty input','Only multiples of f','Inputs outside (f)']
for i,w in enumerate(([6],[12],[6,6])):
    a = [row for row in r if row['weights']==w]
    c = [sum(not row['dim_L'] for row in a),
         sum(row['dim_L']>0 and not row['off_f'] for row in a),
         sum(row['off_f']>0 for row in a)]
    assert sum(c)==len(a)
    left=0
    for j,v in enumerate(c):
        if v:
            ax.barh(2-i,v,left=left,height=.69,color=[light,navy,green][j])
            ax.text(left+v/2,2-i,str(v),ha='center',va='center',color='white' if j else ink,weight='bold')
        left+=v
ax.set_yticks([2,1,0],['Weight 6','Weight 12','Two weights of 6'])
ax.set_xticks([])
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=12)
ax.set_xlim(0,99)
for j,l in enumerate(legend):
    fig.text(.225+j*.23,.559,'■',color=[light,navy,green][j],size=13)
    fig.text(.243+j*.23,.56,l,size=10)
fig.text(.05,.48,"02   /   COUPLED KLEIN     •     DEGREE SEVEN",weight='bold',size=10,color=green)
fig.text(.05,.434,"Undecided exact supports by size after each exclusion. Eight of the remaining 248 have size nine.",size=11)
tab=fig.add_axes([.05,.12,.9,.265])
tab.set_axis_off()
rows = [[t[f] for t in stages[4:]] for f in ['previous','remaining']]
rows += [[o.get(str(j),0) for j in range(5,15)] for o in (pairs,final)]
assert list(map(sum,rows))==[8289,432,305,248]
for i,(name,values) in enumerate(zip(['Weights','Previous','Squares','Products','One split'], [list(range(5,15))]+rows)):
    y=4-i
    if i in (0,2,4):
        tab.axhspan(y-.48,y+.48, color=['#e4edf2','','#f2f6f9','','#def3ed'][i])
    color=green if i==4 else ink
    tab.text(.18,y,name,va='center',weight='bold',color=color)
    vals=[str(v) if i==0 else f'{v:,}' for v in values]+['Total' if i==0 else f'{sum(values):,}']
    for j,v in enumerate(vals):
        tab.text(2.8+j*.93+(.3 if j==10 else 0),y,v,va='center',ha='center',
                 color=color if v!='0' else '#687f8d',weight='bold' if i in (0,4) or j==10 else 'normal')
tab.set_xlim(0,13.2)
tab.set_ylim(-.5,4.5)
fig.text(.05,.052,"HODGE LAB     /     02 JAN 2027       •       A surviving input or support does not establish a certificate.",size=9,color=grey)
fig.savefig(base/'search.png',facecolor='white')
