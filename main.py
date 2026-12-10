import os
from os.path import join

src = ''
for name in os.listdir('/input'):
    if name.endswith('.in'):
        src = join('/input', name)
        break
if not src:
    src = '/input/' + os.listdir('/input')[0]

ints = list(map(int, open(src, 'rb').read().split()))
n, m = ints[0], ints[1]

if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    us = ints[2::3]
    vs = ints[3::3]
    ws = ints[4::3]
    seen = bytearray(n)
    for x in us:
        seen[x] = 1
    for x in vs:
        seen[x] = 1
    if sum(seen) < n:
        ans = -1
    else:
        packed = [(w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs)]
        if max(ws) <= 3:
            cnt = [0, 0, 0, 0]
            for p in packed:
                cnt[p >> 32] += 1
            edges = [0] * len(packed)
            pos = [0, cnt[0], cnt[0] + cnt[1], cnt[0] + cnt[1] + cnt[2]]
            for p in packed:
                b = p >> 32
                edges[pos[b]] = p
                pos[b] += 1
        else:
            edges = packed
            edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        for p in edges:
            u = (p >> 16) & 65535
            v = p & 65535
            if u == v:
                continue
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += p >> 32
            taken += 1
            if taken == n - 1:
                break
        ans = total if taken == n - 1 else -1

out_dir = '/output'
os.makedirs(out_dir, exist_ok=True)
out = out_dir + '/' + os.path.basename(src)[:-3] + '.out'
open(out, 'w').write(str(ans) + '\n')
