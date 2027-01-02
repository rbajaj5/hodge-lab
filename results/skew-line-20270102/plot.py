"""Joint figure. Run from the notebook checkout with Matplotlib."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from math import comb

here = Path(__file__).resolve().parent
klein = here.parent / 'klein-octic-20270102'
def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

tests = load(klein/'sharing.json')['tests']
ranks = load(here/'reverse.json')['affine_rank']
assert set(ranks.values()) == {60}
assert len(load(here/'line.json')['sections']) == 2
points = [x['coordinates'] for x in load(klein/'colon.json')['checks']]
open_counts = {0:points[0]}
for x in load(klein/'partial.json')['checks']:
    assert x['steps'][-1]['unresolved']
    open_counts[x['weight']] = len(x['steps'][-1]['active'])
assert set(open_counts) == {0,1,9,11}
ink, teal, gold, pale, gray = '#152d40','#007667','#b65416','#dce5ed','#496075'
fig = plt.figure(figsize=(13,6.2),facecolor='#fcfbf6')
plt.rcParams.update({'text.color':ink, 'font.family':'DejaVu Sans','font.size':10,
                     'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray})
fig.text(.055,.91,'Two points on the line',fontsize=19,weight='bold')
fig.text(.055,.85,r'Skew  /  allowed powers of $v=c-a$ and $a$ for $d_0=5,\ \delta=7$',color=gray)
fig.text(.55,.91,'Pure degree-eight weights',fontsize=19,weight='bold')
fig.text(.55,.85,'Coupled Klein  /  coordinates before and after elimination',color=gray)
for i,D,loc in [(1,2,.062),(5,6,.294)]:
    ax=fig.add_axes([loc,.39,.192,.374],frameon=False)
    A,C=5+i-2,7+i-2
    j=12-(4 if i==1 else 2)
    ok=[s for s in range(j+1) if s<=A and j-s<=C]
    assert len(ok)>=D
    # A basis after reduction by (v+a)^D. Its determinant is a unit.
    from sympy import Matrix
    assert abs(Matrix([[(-1)**(s-h)*comb(s,h) if s>=h else 0
                        for s in ok[:D]] for h in range(D)]).det())==1
    ax.add_patch(Rectangle((-.48,-.48),A+.96,C+.96,facecolor='#e3f2ed'))
    for y in range(C+1):
        ax.scatter(range(A+1),[y]*(A+1),s=11,c='#92b5ad')
    for s in range(j+1):
        ax.scatter([s],[j-s],s=52,facecolors=teal if s in ok else 'white',
                   edgecolors=teal if s in ok else gold,zorder=4)
    ax.set(xlim=(-.65,10.65),ylim=(-.65,10.65),xticks=[0,A,10],yticks=[0,C] if C==10 else [0,C,10])
    ax.set_aspect('equal')
    ax.tick_params(length=0,pad=4)
    ax.set_title(f'Row {i}   ·   {len(ok)} available, {D} needed',fontsize=10,weight='bold')
    ax.set_xlabel('Power of v')
    if i==1: ax.set_ylabel('Power of a')
fig.text(.055,.25,'The diagonal is the highest binary degree after reduction.',fontsize=10)
fig.text(.055,.205,'Filled dots fit both bounds. Open circles exceed one.',fontsize=10)
fig.text(.055,.16,r'Any $D$ consecutive powers span modulo $(v+a)^D$.',fontsize=10)
ax=fig.add_axes([.57,.375,.39,.395],frameon=False)
ax.set_axisbelow(True)
ax.grid(axis='y',color='#e2e5e4')
ax.bar(range(14),points,color=pale,width=.77)
ax.bar(list(open_counts),list(open_counts.values()),color=gold,width=.59)
for w in range(14):
    ax.text(w,points[w]+1,str(points[w]),fontsize=9,ha='center',weight='bold')
    if w in open_counts: ax.text(w,open_counts[w]/2,str(open_counts[w]),color='white',ha='center',va='center',fontsize=9,weight='bold')
    else: ax.scatter(w,0,marker='x',s=24,c=teal,zorder=5)
ax.set(xticks=range(14),yticks=[0,15,30,45],ylim=(-2,52),xlim=(-.6,13.6),xlabel='Weight modulo 14')
ax.tick_params(length=0)
fig.text(.55,.25,'Orange shows unresolved coordinates. A cross marks exclusion.',fontsize=10)
fig.text(.55,.205,'Weight 2  /  quartic span with independent vs shared products',fontsize=10)
fig.text(.55,.15,'     →     '.join(f"{u['quartic_rank']} of 70" for u in tests),fontsize=13,color=teal,weight='bold')
fig.text(.055,.055,'HODGE LAB     /     02 JAN 2027          The diagrams illustrate the tests. Neither gives a certificate. Mixed weights remain open.',color=gray,fontsize=9)
fig.savefig(here/'bounds.png',dpi=160,metadata={'Software':'Hodge Lab'})
