"""Regenerate the research figures from the saved arithmetic records."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

here=Path(__file__).resolve().parent
other=here.parent/"klein-mixed-20261230"
navy,ink,sub,teal,red,grid,paper="#122940","#183750","#496078","#00776B","#B24014","#DAE5EC","#F7F9FB"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"text.color":ink,
                     "axes.spines.top":False,"axes.spines.right":False,
                     "axes.spines.left":False,"axes.spines.bottom":False,
                     "xtick.color":sub,"ytick.color":sub,"axes.labelcolor":sub,
                     "axes.facecolor":paper,"figure.facecolor":paper})

def start(tag,title,subtitle):
    f=plt.figure(figsize=(11,5.8))
    f.text(.062,.923,tag,fontsize=11,color=teal,weight="bold")
    f.text(.062,.842,title,color=navy,weight="bold",fontsize=20)
    f.text(.062,.787,subtitle,color=sub)
    return f

def data(p):
    return json.loads(p.read_text(encoding="utf-8"))

D=data(here/"checks.json")
base=D["surface"]["dimensions"]
joint=np.array(D["both_characters"][2])
threshold=D["required"][0]
assert max(base)<threshold and joint.max()<threshold
fig=start("HODGE LAB    /    127     •     TWO-PARAMETER LINES",
          "Two surface tests fall short of 44 forms",
          "Each number bounds the dimension of one symmetry space. A successful point would need 44 in a single space.")
ax=fig.add_axes([.107,.231,.365,.43])
ax.set_title("Split directions",loc="left",fontsize=13,weight="bold",pad=15)
ax.barh(range(6),base,height=.68,color="#27678B")
ax.set_xlim(0,50)
ax.set_ylim(5.5,-.5)
ax.set_xticks([0,10,20,30,40])
ax.set_yticks(range(6))
ax.set_ylabel(r"$\rho$ index")
ax.axvline(threshold,lw=1.7,color=red,ls="--")
ax.text(44,5.87,"44",color=red,ha="center",va="top",weight="bold")
ax.tick_params(length=0,pad=6)
for i,num in enumerate(base):
    ax.text(num-1.3,i,str(num),color="white",va="center",ha="right",weight="bold")
ax=fig.add_axes([.595,.231,.337,.43])
ax.set_title(r"$S_3$ directions  •  twist two",loc="left",fontsize=13,weight="bold",pad=15)
ax.imshow(joint,aspect="auto",cmap=LinearSegmentedColormap.from_list("r",["#E2F1F0","#00625D"]),vmin=5,vmax=36)
ax.set_xticks(range(3),[r"$\sigma=0$",r"$\sigma=1$",r"$\sigma=2$"])
ax.set_yticks(range(6))
ax.set_ylabel(r"$\rho$ index")
ax.tick_params(length=0,pad=6)
for i,j in np.ndindex(joint.shape):
    ax.text(j,i,str(joint[i,j]),color="white" if joint[i,j]>=21 else navy,ha="center",va="center",weight="bold")
fig.text(.062,.107,"The second test uses both vanishing traces before counting the remaining forms by two commuting symmetries.")
fig.text(.062,.057,"Conditional on the cited marking and graph results. Other families of lines remain open.",color=sub)
fig.savefig(here/"characters.png",dpi=145)
plt.close(fig)

Z=data(here/"zero.json")
before=[3*v for v in Z["twists"]["3"]]
after=Z["incidence_trace_free"]["3"]
assert before[0]>=threshold>max(after) and sum(after)==63
fig=start("HODGE LAB    /    127     •     THREE DISTINCT POINTS",
          "The trace lowers the largest bound from 45 to 42",
          r"On the $\lambda=0$ slice, the line $y=b^3x+c^3$ would need 44 forms in a single character of the triple cover.")
ax=fig.add_axes([.141,.254,.756,.395])
ax.set_ylim(2.65,-.65)
ax.set_xlim(0,50)
ax.set_xticks(range(0,51,10))
ax.set_yticks(range(3),[r"$1$",r"$\alpha$",r"$\alpha^2$"])
ax.set_ylabel("Plane basis",labelpad=18)
ax.tick_params(length=0,pad=9)
ax.axvline(threshold,lw=2,color=red,ls="--",zorder=5)
ax.text(44,-.85,"44 required",ha="center",weight="bold",color=red)
for j,(p,q) in enumerate(zip(before,after)):
    ax.barh(j,p,height=.59,color="#F7B87B")
    ax.barh(j,q,height=.59,color=teal)
    ax.text(q-1,j,str(q),ha="right",va="center",color="white",weight="bold")
    if p>q:
        ax.text(p+.55,j,str(p),ha="left",va="center",color=red,weight="bold")
fig.text(.062,.107,"Gold marks the three forms pulled back from the base. Green bounds the subspace with zero trace.")
fig.text(.062,.057,"A separate critical point calculation is needed to rule out this line. The argument uses Diamond’s draft.",color=sub)
fig.savefig(here/"zero.png",dpi=145)
plt.close(fig)

C=data(other/"cubic.json")["compatibility"]
coverage=data(other/"reuse.json")
rows=coverage["counts"][1:8]
fig=start("HODGE LAB    /    116     •     DEGREE-SEVEN DENOMINATORS",
          "Mixed weights and the last two-weight test",
          "Left, exact supports modulo the sextic after all tests. Right, the shared correction for weights 0 and 1.")
ax=fig.add_axes([.106,.233,.417,.425])
ax.set_title("Excluded by support size",loc="left",fontsize=13,weight="bold",pad=15)
ax.set_xlim(0,1.53)
ax.set_ylim(6.5,-.5)
ax.set_xticks([])
ax.set_yticks(range(7),[str(r["size"]) for r in rows])
ax.tick_params(length=0,pad=7)
ax.set_ylabel("Number of weights")
for j,row in enumerate(rows):
    ratio=row["excluded"]/row["total"]
    ax.barh(j,1,height=.62,color=grid)
    ax.barh(j,ratio,height=.62,color="#27678B")
    ax.text(1.04,j,f'{row["excluded"]:,} / {row["total"]:,}',va="center",fontsize=10,color=ink)
ax=fig.add_axes([.605,.233,.317,.425])
ax.set_title("Span of the 23 cubic relations",loc="left",fontsize=13,weight="bold",pad=15)
for i,r in enumerate(C["spans"]):
    ax.bar(i,r["monomials"],width=.58,color="#F0B799")
    ax.bar(i,r["rank_Q"],width=.58,color=teal)
    ax.text(i,r["monomials"]+5,f'{r["rank_Q"]} / {r["monomials"]}',ha="center",weight="bold",fontsize=10)
ax.set_ylim(0,145)
ax.set_xticks(range(3),["Degree 3","Degree 4","Degree 5"])
ax.tick_params(length=0,pad=7)
ax.set_yticks([])
fig.text(.062,.107,"Blue counts exclusions. Green counts independent relations over the rationals. All quintic monomials are covered.")
fig.text(.062,.057,"All sizes above eight remain open. The counts do not estimate the chance of a solution.",color=sub)
fig.savefig(other/"coverage.png",dpi=145)
print("Matplotlib",matplotlib.__version__,"NumPy",np.__version__)
