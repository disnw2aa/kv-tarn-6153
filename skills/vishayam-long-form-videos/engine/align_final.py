import json,math,subprocess,re
d=json.load(open('lines_old.json')); L=d['lines']; T=d['T']
asr=json.load(open('asr.json'))
B={0.0,round(T,2)}
for s,e,t in asr: B.add(round(s,2)); B.add(round(e,2))
out=subprocess.run("ffmpeg -i full.wav -af silencedetect=noise=-27dB:d=0.1 -f null - 2>&1 | grep -E 'silence_(start|end)'",shell=True,capture_output=True,text=True).stdout
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
for a,b in zip(st,en): B.add(round((a+b)/2,2))
B=sorted(b for b in B if 0<=b<=T); M=len(B)
n=len(L); ch=[len(l['text']) for l in L]
near=lambda x:min(range(M),key=lambda i:abs(B[i]-x))
AN={5:near(20.7),15:near(73.84),31:near(140.66),54:near(272.46),70:near(347.72),92:near(458.16),107:near(539.04),119:near(604.38),129:near(658.3)}
keys=[0]+sorted(AN)+[n]; pos={0:0,**AN,n:M-1}; rate={}
for a,b in zip(keys,keys[1:]):
    r=(B[pos[b]]-B[pos[a]])/sum(ch[a:b])
    for i in range(a,b): rate[i]=r
INF=1e18
dp=[[INF]*M for _ in range(n+1)]; bp=[[0]*M for _ in range(n+1)]; dp[0][0]=0
for i in range(n):
    exp=ch[i]*rate[i]
    for j in range(M):
        if dp[i][j]>=INF: continue
        if i in AN and j!=AN[i]: continue
        for k in range(j+1,M):
            du=B[k]-B[j]
            if du>exp*2.6+3: break
            if du<exp*0.4: continue
            if (i+1) in AN and k!=AN[i+1]: continue
            if i==n-1 and k!=M-1: continue
            c=dp[i][j]+4*math.log(du/exp)**2
            if c<dp[i+1][k]: dp[i+1][k]=c; bp[i+1][k]=j
print('cost',dp[n][M-1])
j=M-1; path=[j]
for i in range(n,0,-1): j=bp[i][j]; path.append(j)
ts=[B[j] for j in path[::-1]]
for i in range(n): L[i]['t0']=ts[i]; L[i]['t1']=ts[i+1]
d['lines']=L; json.dump(d,open('lines.json','w'),ensure_ascii=False)
print([ (i,round(L[i]['t0'],1)) for i in range(0,16)])
