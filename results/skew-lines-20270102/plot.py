"""Regenerate the joint visual from the saved bounds and projection controls."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

here = Path(__file__).resolve().parent
def read(p):
    return json.loads(p.read_text(encoding="utf-8"))
sk = read(here/"costs.json")
kr = read(here.parent/"klein-pure-20270102/control.json")
navy, muted, green, orange, cream = "#162f40","#445c6a","#056b67","#b5502e","#faf9f4"
plt.rcParams.update({"font.family":"DejaVu Sans", "text.color":navy,
                    "axes.labelcolor":muted, "xtick.color":navy,"ytick.color":navy})
fig=plt.figure(figsize=(13.4,6.2),facecolor=cream)
fig.text(.055,.915,"Where the two exclusions get their extra constraints",size=20,weight="bold")
fig.text(.055,.838,"127   /   Moving points on a sixfold line",size=14,weight="bold",color=green)
fig.text(.55,.838,"116   /   Pure octics of weight 11",size=14,weight="bold",color=green)
fig.text(.055,.778,"Lower bounds on normal order after two derivatives",size=11,color=muted)
fig.text(.55,.778,"Quartic rank modulo 1009, out of 70",size=11,color=muted)
a=fig.add_axes([.115,.33,.36,.37])
a.imshow(sk["second"],aspect="auto",vmin=0,vmax=4,
         cmap=ListedColormap(["#e7edeb","#b4d9d1","#72b5aa","#277e78","#0f5152"]))
for i,row in enumerate(sk["second"]):
    for j,v in enumerate(row):
        a.text(j,i,str(v),ha="center",va="center",size=14,weight="bold",color=navy if v<3 else "white")
for k,vals in enumerate([sk["gains"],sk["quotients"]]):
    y=4.12+k*.61
    for j,v in enumerate(vals):
        a.text(j,y,str(v),ha="center",va="center",weight="bold",size=12,color=orange if k==0 else muted,clip_on=False)
    a.text(-.65,y,["Gain","Quotient"][k],ha="right",va="center",size=10,weight="bold",color=orange if k==0 else muted,clip_on=False)
a.set_xticks(range(6),[f"$T_{j}$" for j in range(6)],fontsize=11)
a.xaxis.tick_top()
a.set_yticks(range(4),[f"$t^{j+2}$" for j in range(4)],fontsize=12)
a.tick_params(length=0,pad=7)
for spine in a.spines.values():spine.set_visible(False)
b=fig.add_axes([.63,.272,.306,.424],facecolor=cream)
for i,(label,before,after) in enumerate([("Y0","unrestricted","tangent"),("Y1","separate","shared"),("Y2","separate","shared")]):
    for offset,k,color in [(-.16,before,"#9baeb5"),(.16,after,green)]:
        q=kr[label+"_"+k]["quartic_rank"]
        b.barh(i+offset,q,height=.245,color=color)
        b.text(q-1.5,i+offset,str(q),ha="right",va="center",weight="bold",color="white" if k==after else navy)
b.set_yticks(range(3),["$Y_0$\nTangency","$Y_1$\nSharing","$Y_2$\nSharing"],fontsize=10)
b.set_xlim(0,70)
b.set_ylim(2.46,-.47)
b.set_xticks([0,20,40,60,70])
b.tick_params(length=0,pad=6)
for spine in b.spines.values():spine.set_visible(False)
b.legend(handles=[Patch(color="#9baeb5",label="Before"),Patch(color=green,label="After")],loc="upper center",bbox_to_anchor=(.48,-.11),ncol=2,frameon=False)
fig.text(.055,.093,"Each gain plus its quotient bound is at least four.",size=11,weight="bold")
fig.text(.055,.049,"The last correction needs precisely that much order.",size=10,color=muted)
fig.text(.55,.093,"Tangency removes the first block.",size=11,weight="bold")
fig.text(.55,.049,"The other two reuse identical products after that removal.",size=10,color=muted)
fig.savefig(here/"checks.png",dpi=140)
