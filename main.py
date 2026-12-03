import glob,json,os,re
M={'hap':'yay','sad':'hug','tir':'nap','anx':'safe','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
os.makedirs('/output',0o777,1)
for p in glob.glob('/input/*.in'):
 c=json.load(open(p,'rb'));n=c['name'];h=c['history'];m=c['message']
 u=[x[6:]for x in h if x[:5]=='user:']
 o=[x[11:]for x in h if x[:10]=='companion:']
 d={w.lower()for w in W(m)if w[2:]}
 b=[l for l in u if{w.lower()for w in W(l)if w[2:]}&d]
 r=[x for l in b for x in N(l)]
 s=n+', '+M[c['mood'][:3]]+'! '+', '.join(r+["I'm right here with you."])
 if o and[w.lower()for w in W(s)]==[w.lower()for w in W(o[-1])]:s+=' again'
 q='/output/'+p[7:-3]+'.out'
 open(q,'w').write(json.dumps({'reply':s,'remember':N(m)})+'\n')
 os.chmod(q,0o644)
