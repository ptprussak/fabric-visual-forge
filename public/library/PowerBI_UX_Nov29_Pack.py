"""Independent, fixed-geometry swarm layout. Run on bounded privacy-safe observations.
Usage: python PowerBI_UX_Nov29_Pack.py input.csv output.csv
Requires Workload, JobID, Hours. Other columns intentionally discarded.
"""
import csv, math, sys
from collections import defaultdict

def pack(records, width=600, domain=(0,60), clearance=10, half_height=55):
    groups=defaultdict(list)
    for r in records:
        value=float(r['Hours'])
        if not math.isfinite(value) or not domain[0]<=value<=domain[1]:
            raise ValueError('Out-of-domain or invalid Hours; change scale and repack')
        groups[r['Workload']].append((value,r['JobID']))
    result=[]
    for group, points in sorted(groups.items()):
        if len({key for _,key in points}) != len(points):
            raise ValueError('Duplicate JobID within workload')
        placed=[]
        for value,key in sorted(points):
            x=(value-domain[0])*width/(domain[1]-domain[0]); near=[(a,b) for a,b in placed if abs(x-a)<clearance]
            candidates=[0.0]
            for a,b in near:
                dy=math.sqrt(max(0,clearance**2-(x-a)**2)); candidates.extend((b+dy,b-dy))
            y=next(y for y in sorted(candidates,key=lambda y:(abs(y),-y)) if all((x-a)**2+(y-b)**2>=clearance**2-1e-7 for a,b in near))
            if abs(y)+clearance/2>half_height: raise ValueError('Swarm exceeds fixed plot height; widen domain geometry or use histogram')
            placed.append((x,y));result.append(dict(Workload=group,JobID=key,Hours=value,Offset=round(y,6)))
    return result

if __name__=='__main__':
    with open(sys.argv[1],newline='') as f: result=pack(csv.DictReader(f))
    with open(sys.argv[2],'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['Workload','JobID','Hours','Offset']);w.writeheader();w.writerows(result)
