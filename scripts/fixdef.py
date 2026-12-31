import re
for f in('e1.py','e2.py','e3.py','extra.py','acts.py'):
    L=open(f).read().split('\n'); o=[]
    for i,l in enumerate(L):
        m=re.match(r'^(def \w+\(.*?\)): *(#[^\n]*|\S.*)$',l)
        if m and i+1<len(L) and L[i+1].startswith('    ') and not m[2].startswith('#'): o+=[m[1]+':','    '+m[2]]
        else: o.append(l)
    open(f,'w').write('\n'.join(o))
