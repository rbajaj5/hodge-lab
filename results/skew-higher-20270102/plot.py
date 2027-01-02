"""Regenerate search.png with Python, Matplotlib and the two UTF-8 JSON records."""
from pathlib import Path
from collections import Counter
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
def read(p):
    return json.loads(p.read_text(encoding="utf-8"))

q = read(root/"directions.json")
k = read(root.parent/"klein-nine-20270102"/"nine.json")
def shape(key):
    return "+".join(map(str, sorted(Counter(key).values(), reverse=True)))

parts = ["4","3+1","2+2","2+1+1","1+1+1+1"]
tests = q["quadruples"]
total = Counter(map(shape, tests))
passed = Counter(shape(t) for t, r in tests.items() if r["rank"] == r["columns"])
assert total == passed and len(tests) == 70
checks = k["checks"]
assert all(r["excluded"] for r in checks)
sizes = range(9, 15)
direct = Counter(len(r["support"]) for r in checks if not r["branches"])
split = Counter(len(r["support"]) for r in checks if r["branches"])
left = Counter(map(len, k["remaining"]))
assert [sum(c.values()) for c in (direct,split,left)] == [36,25,187]

ink, green, blue, ochre = "#152B40", "#087A72", "#3D61A0", "#C78823"
plt.rcParams.update({"text.color": ink, "font.size": 11, "font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(12.5,5.25), facecolor="#F6F7F4")
fig.text(.042,.905,"Where the two searches narrowed",weight="bold",fontsize=21)
fig.text(.945,.918,"2 JAN 2027    /    HODGE LAB",ha="right",fontsize=9)
for x, h, note in [(.042,"127   /   Four factors on a line","Factor repetitions      •      full rank in degree 15"),
                   (.526,"116   /   Septic denominator supports","Weight count      •      248 previously unresolved sets")]:
    fig.text(x,.783,h,weight="bold",fontsize=14)
    fig.text(x,.725,note,fontsize=10)
a = fig.add_axes([.136,.222,.317,.453])
b = fig.add_axes([.573,.222,.354,.453])
for ax, labels, lim in [(a,parts,34),(b,list(sizes),120)]:
    ax.set_axis_off()
    ax.set_ylim(len(labels)-.5,-.5)
    ax.set_xlim(0,lim)
    for j,label in enumerate(labels):
        ax.text(-lim*.05,j,str(label),ha="right",va="center")
for j,label in enumerate(parts):
    a.barh(j,passed[label],color=green,height=.56)
    a.text(passed[label]+.6,j,f"{passed[label]}/{total[label]}",va="center",fontsize=10,weight="bold")
for j,n in enumerate(sizes):
    pos = 0
    for counts,color in [(direct,green),(split,blue),(left,ochre)]:
        v = counts[n]
        if not v:
            continue
        b.barh(j,v,left=pos,color=color,height=.64)
        b.text(pos+v/2 if v>=10 else pos+v+2,j,str(v),color="white" if v>=10 and color!=ochre else ink,
               ha="center" if v>=10 else "left",weight="bold",va="center",fontsize=10)
        pos += v
fig.text(.042,.125,"70 / 70    •    Each matrix has rank 816 modulo 101.",weight="bold",fontsize=10)
for x,name,color in [(.526,"Direct",green),(.621,"One split",blue),(.74,"Untested here",ochre)]:
    fig.text(x,.125,"■  "+name,color=color,weight="bold",fontsize=10)
fig.text(.042,.05,"The line test covers one ordinary point. Neither a failed line test nor an unresolved support supplies a certificate.",fontsize=10)
fig.savefig(root/"search.png",dpi=160)
