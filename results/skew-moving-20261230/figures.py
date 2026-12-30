"""Rebuild the two notebook figures from the saved receipts. Matplotlib, no network."""
from pathlib import Path
import json
from fractions import Fraction
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

root = Path(__file__).resolve().parent
klein = root.parent / "klein-septic-20261230"
navy,teal,blue,amber,gray,bg = "#122B44","#027871","#28669A","#BB481D","#486179","#F6F8FA"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"text.color":navy,
                     "axes.spines.top":False,"axes.spines.right":False,
                     "axes.spines.left":False,"axes.spines.bottom":False,
                     "xtick.color":gray,"ytick.color":gray,"axes.labelcolor":gray})
def framing(fig,tag,title,sub):
    fig.text(.073,.927,tag,weight="bold",fontsize=11,color=teal)
    fig.text(.073,.847,title,fontsize=21,weight="bold")
    fig.text(.073,.787,sub,fontsize=12,color=gray)

data=json.loads((root/"checks.json").read_text(encoding="utf-8"))
rows=data["cyclic"]["reduction"]
xs=[r["m"] for r in rows]
ys=[float(Fraction(r["coefficient"])) for r in rows]
assert xs==list(range(-8,9)) and min(ys)>0
fig=plt.figure(figsize=(11.4,5.55),facecolor=bg)
framing(fig,"HODGE LAB    /    127     •     MOVING POINTS",
        "A higher residue survives for every sampled exponent",
        r"Coefficient of $dc/\alpha_0^2$ after reduction modulo exact forms, for $h=b\lambda\alpha^m$ at order $6N$.")
ax=fig.add_axes([.105,.24,.825,.49],facecolor=bg)
ax.set_xlim(-8.6,8.6)
ax.set_ylim(-.001,.052)
ax.grid(axis="y",color="#DFE6EB")
ax.set_axisbelow(True)
ax.vlines(xs,0,ys,color="#94BDCA",linewidth=2.5)
ax.scatter(xs,ys,s=70,color=[amber if m==-2 else teal for m in xs],zorder=3)
ax.axhline(0,color=navy,linewidth=1)
ax.set_xticks(xs)
ax.set_xlabel("Exponent  m")
ax.set_yticks([0,.01,.02,.03,.04,.05])
ax.tick_params(length=0,pad=6)
ax.annotate(r"$m=-2$   •   $2/63$",xy=(-2,ys[xs.index(-2)]),xytext=(-5.8,.041),
            arrowprops={"arrowstyle":"->","color":amber},color=amber,fontsize=12)
fig.text(.073,.064,"Zero is necessary. The plotted range illustrates the recurrence in the note, which covers every integer.",color=gray)
fig.savefig(root/"residue.png",dpi=155)
plt.close(fig)

cases=json.loads((klein/"pure.json").read_text(encoding="utf-8"))["characters"]
blocks=[]
for row in sorted(cases,key=lambda x:x["t"]):
    if row["t"]==0:
        for key,lab in [("left","L"),("right","R")]:
            for i,t in enumerate(row[key]):
                blocks.append((f"0{lab}{i+1}",t))
    else:
        blocks.append((str(row["t"]),row["tests"][0]))
assert len(blocks)==17
fig=plt.figure(figsize=(11.4,5.8),facecolor=bg)
framing(fig,"HODGE LAB    /    116     •     DEGREE-SEVEN DENOMINATORS",
        "Seventeen rank tests cover fourteen weights",
        "Each bar shows the fraction of cubic monomials spanned after elimination. Labels give the final test degree.")
ax=fig.add_axes([.105,.285,.825,.44],facecolor=bg)
ax.set_axisbelow(True)
ax.grid(axis="y",color="#DFE6EB")
for j,(name,t) in enumerate(blocks):
    first,last = t["macaulay"][0],t["macaulay"][-1]
    assert first["degree"]==3 and last["rank"]==last["rows"] and t["rank_mod"]==t["rank_Q"]
    frac=first["rank"]/first["rows"]
    ax.bar(j,frac,width=.70,color=blue)
    ax.bar(j,1-frac,bottom=frac,width=.70,color="#F3B293")
    ax.text(j,1.04,str(last["degree"]),ha="center",color=teal if frac==1 else amber,weight="bold")
    if frac<1:
        ax.text(j,.07,"−"+str(first["rows"]-first["rank"]),color="white",ha="center",weight="bold",fontsize=10)
ax.set_ylim(0,1.15)
ax.set_xlim(-.65,len(blocks)-.35)
ax.set_yticks([0,.25,.5,.75,1])
ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
ax.set_xticks(range(len(blocks)),[lab for lab,t in blocks])
ax.tick_params(length=0,pad=6)
ax.set_xlabel("Weight modulo 14     •     0L and 0R show the two steps on each branch of weight zero")
fig.text(.073,.125,"White numbers give cubic rank deficits. Every final test spans 100% of its degree, including the orange gaps.",color=gray)
fig.text(.073,.067,"The degree labels refer to parameter monomials. All denominators have degree seven and a single weight.",color=gray)
fig.savefig(klein/"ranks.png",dpi=155)
print("Figure build",matplotlib.__version__)
