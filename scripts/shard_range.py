import os, sys
NS = int(os.environ.get('NSHARDS', '128'))
rows = []
for ln in sys.stdin:
    q = ln.split()
    if len(q) >= 5 and q[0].isdigit():
        rows.append((int(q[0]), int(q[4])))
bins = [[] for _ in range(NS)]; load = [0]*NS
for i, f in sorted(rows, key=lambda z: -z[1]):
    k = min(range(NS), key=lambda j: load[j]); bins[k].append(i); load[k] += f
s = int(os.environ['SHARD'])
print(' '.join(str(i) for i in sorted(bins[s])))
print(f'shard {s}: shots {sorted(bins[s])} frames {load[s]}', file=sys.stderr)
