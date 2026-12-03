import os;I,O=[os.environ.get('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')];f=os.listdir(I)[0]
a=[q for q in zip(*eval(open(I+'/'+f).read()).values())if q[1]>.15];l,o='insufficient_data','null'
if a[14:]and a[-1][0]-a[0][0]>13:
 y=[*zip(*a)][1];n=len(a)//6;s=[sorted(y[i*n:i*n+n])[n//2]for i in range(6)];b,p=s[0],max(s);l='no_change'
 if p>1.17*b:l='spike_recovery'if s[5]*4<3*p else'sustained_rise'if s[5]>1.2*s[4]else'step_stable';o=a[5+max(i for i in range(n*s.index(p))if sum(y[i:i+5])*4<19*b+p)][0]
open(O+'/'+f[:-2]+'out','w').write(f'{{"label":"{l}","onset_time":{o}}}')