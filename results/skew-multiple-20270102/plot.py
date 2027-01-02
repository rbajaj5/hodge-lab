"""Regenerate search.png from the saved exact ranks and branch records."""
from pathlib import Path
from collections import Counter
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parent
def load(path):
    return json.loads(path.read_text(encoding="utf-8"))
jet=load(base/"secant.json")["records"]
pen=load(base/"pencil.json")
tree=load(base.parent/"klein-eleven-20270102"/"eleven.json")["branches"]
assert all(r["1"]["gap"]==r["5"]["gap"]==0 for r in jet)
assert all(r["rank"]==1140 for r in pen["sections"])
assert all(len(c["remaining"])==32 for c in tree)
ink,gray,teal,blue,amber="#172e43","#526478","#008478","#4263ad","#b2721b"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":gray,"font.size":11,
                     "font.family":"DejaVu Sans","xtick.color":gray,"ytick.color":gray})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,5.75),facecolor="#f7f8f5",gridspec_kw={"width_ratios":[1,1.1]})
fig.subplots_adjust(left=.079,right=.953,bottom=.288,top=.68,wspace=.275)
fig.text(.046,.898,"Two obstructions in the sextic search",fontsize=22,weight="bold")
fig.text(.947,.907,"HODGE LAB    /    2 JAN 2027",ha="right",fontsize=9)
fig.text(.046,.784,"127   /   Two points on the sixfold line",weight="bold",fontsize=14)
fig.text(.046,.727,"Dimension of the input modulo multiples of the branch",fontsize=10,color=gray)
fig.text(.542,.784,"116   /   The three coefficient cases",weight="bold",fontsize=14)
fig.text(.542,.727,"Active coordinates after each round of exact elimination",fontsize=10,color=gray)
# Rows retain the exact order pairs for each degree.
tags=["central","shifted","pencil"]
names=["Central","Shifted","Both"]
groups=sorted({(r["k"],r["m"]["c"],r["m"]["a"]) for r in jet})
assert len(groups)==18
ax.set_xlim(-.5,17.5)
ax.set_ylim(-.6,2.6)
ax.set_axis_off()
for i,(k,m,n) in enumerate(groups):
    ax.text(i,-.78,f"{m},{n}",fontsize=8,rotation=50,va="top",ha="center")
    if i%6==2:
        ax.text(i+.5,2.66,f"Degree {k}",ha="center",weight="bold",fontsize=10)
    for j,tag in enumerate(tags):
        row,=[r for r in jet if (r["k"],r["m"]["c"],r["m"]["a"])==(k,m,n) and r["case"]==tag]
        v=row["off_f"]
        color=teal if v else ("#bac9d6" if row["dim_L"] else "#e5e9ed")
        ax.add_patch(plt.Rectangle((i-.48,2-j-.465),.96,.93,facecolor=color))
        ax.text(i,2-j,str(v) if v else ("f" if row["dim_L"] else "–"),ha="center",va="center",fontsize=9,color="white" if v else ink)
        if i==0:
            ax.text(-.78,2-j,names[j],ha="right",va="center",fontsize=9)
for i in [5.5,11.5]:
    ax.axvline(i,linewidth=2,color="white")
fig.text(.258,.178,"Ordered point multiplicities",ha="center",fontsize=10,color=gray)
fig.text(.046,.109,"–   Zero space        f   Branch multiples only",fontsize=10)
fig.text(.046,.054,f"{sum(r['off_f']>0 for r in jet)} of {len(jet)} cases had other inputs. Neither row gained rank.",fontsize=10,weight="bold")
bx.set_facecolor("#f7f8f5")
for side in bx.spines.values():
    side.set_visible(False)
bx.set_yticks([32,60,90,120])
bx.set_xticks([0,2,4,6,8,10,12,14])
bx.set_xlabel("Elimination round",labelpad=7,fontsize=10)
bx.set_ylim(27,125)
bx.set_xlim(-.3,14.3)
bx.grid(axis="y",color="#d7dfe5",linewidth=1)
for j,(case,color,label) in enumerate(zip(tree,[teal,blue,amber],["p ≠ 0","p = 0, q ≠ 0","p = q = 0"])):
    seq=[120-len(case["zero"])]
    for r in case["rounds"]:
        seq.append(seq[-1]-len(r["squares"])-len(r["partners"]))
    assert seq[-1]==32
    bx.plot(range(len(seq)),seq,marker=["o","s","^"][j],markersize=4.5,lw=1.9,color=color)
    fig.text([.542,.649,.814][j],.109,"■   "+label,weight="bold",color=color,fontsize=10)
assert all(Counter(t for t,i in c["remaining"])=={0:17,1:5,9:5,11:5} for c in tree)
fig.text(.542,.054,"All three end at 32 coordinates across weights 0, 1, 9 and 11.",fontsize=10,weight="bold")
fig.savefig(base/"search.png",dpi=147)
