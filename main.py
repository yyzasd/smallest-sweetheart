import json,os,re
P=r'\w+'
W=re.findall
N=lambda w:w!='I'and w[0].isupper()
I,O=[os.getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())for k in('INPUT','OUTPUT')]
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f))
n,m,h,g=c.values()
G=W(P,g)
a={w.lower() for w in G}
r=[w for x in h if x[0]=='u'for y in[W(P,x[6:])]if a&{v.lower() for v in y if v[2:]}for w in y if N(w)]
D={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
s=f'{n} {D[m]} {len(g)}!{" ".join(r)}'
json.dump({'reply':s,'remember':[w for w in G if N(w)]},open(O+'/'+f[:-3]+'.out','w'))
