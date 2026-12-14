import os
p='/input/';f=os.listdir(p)[0];t=iter(open(p+f).read().split());next(t);o=''
for r in t:
 r=int(r);w=int(next(t))+1;s='#'*w+'#'.join(next(t)for _ in range(r))+'#'*w
 q={s.index('S')};e=s.index('E');v={*q};d=0
 while q and e not in q:q={x+k for x in q for k in(1,-1,w,-w)if s[x+k]!='#'}-v;v|=q;d+=1
 o+=f'{q and d or-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)
