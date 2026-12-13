from os import getenv as e,listdir
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(i)[0]
L=iter(open(i+'/'+f).read().split())
a=[]
for _ in range(int(next(L))):
 r=int(next(L));next(L)
 h='#'.join(next(L)for _ in range(r));c=(len(h)+1)//r
 s={j for j,x in enumerate(h)if x!='#'}
 q={h.index('S')};v=h.index('E');d=0
 while q and v not in q:
  s-=q;d+=1
  q={n for x in q for n in(x-1,x+1,x-c,x+c)if n in s}
 a+=str(d if v in q else-1),
open(o+'/'+f[:-2]+'out','w').write('\n'.join(a))
