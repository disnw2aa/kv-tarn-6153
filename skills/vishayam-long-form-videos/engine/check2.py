import sys; sys.argv=['x','none']
import plan as P, engine as E
E.RECON=True
bad=0; rows=set()
for sc in P.SC:
    for off in (0.8,1.8,2.9,4.2):
        t=sc['t0']+off
        if t>=sc['t1']-0.05: continue
        E.REC.clear(); P.render_frame(int(t*24))
        R=E.REC
        for i in range(len(R)):
            for j in range(i+1,len(R)):
                a=R[i]; b=R[j]
                if a[0]==b[0]=='pic' or {a[0],b[0]}=={'host'}: continue
                ox=min(a[3],b[3])-max(a[1],b[1]); oy=min(a[4],b[4])-max(a[2],b[2])
                if ox>6 and oy>6: bad+=1; rows.add((sc['n'],sc['lay'],a[0],b[0]))
print('overlaps',bad); print(sorted(rows)[:60])
