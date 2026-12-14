import os
import sys

# Exact minimum vertex cover = n - maximum independent set, and a
# maximum independent set is a maximum clique of the complement
# graph. Solved with Tomita-style MCQ branch and bound over Python
# int bitmasks: candidates are greedily coloured (colour = upper
# bound on any clique through that vertex) and expanded in reverse
# colour order, seeded with a greedy independent set. On the kit
# practice batch (38 regular graphs, n=40) this ran ~5x faster
# than a direct vertex-cover branch and bound; verified against
# all kit examples and brute force on small random graphs.

sys.setrecursionlimit(10000)


def cover_size(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    full = (1 << n) - 1
    comp = [full ^ adj[i] ^ (1 << i) for i in range(n)]

    # greedy independent set (min degree first) as the initial bound
    best = 0
    rest = full
    while rest:
        v = min((i for i in range(n) if rest >> i & 1),
                key=lambda i: (adj[i] & rest).bit_count())
        best += 1
        rest &= ~((1 << v) | adj[v])

    def expand(depth, cand):
        nonlocal best
        # greedy colouring: verts/colors in nondecreasing colour order
        verts = []
        colors = []
        p = cand
        color = 0
        while p:
            color += 1
            avail = p
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                verts.append(v)
                colors.append(color)
                p ^= b
                avail &= ~b & ~comp[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = verts[i]
            new = cand & comp[v]
            if new:
                expand(depth + 1, new)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~(1 << v)

    expand(0, full)
    return n - best


def solve(data):
    a = list(map(int, data.split()))
    if not a:
        return ''
    p = 1
    out = []
    for _ in range(a[0]):
        n, m = a[p], a[p + 1]
        p += 2
        edges = [(a[p + 2 * i], a[p + 2 * i + 1]) for i in range(m)]
        p += 2 * m
        out.append(str(cover_size(n, edges)))
    return '\n'.join(out) + '\n'


if os.path.isdir('/input') and os.listdir('/input'):
    name = os.listdir('/input')[0]
    ans = solve(open('/input/' + name, 'rb').read())
    open('/output/' + name[:-2] + 'out', 'w').write(ans)
else:
    sys.stdout.write(solve(sys.stdin.buffer.read()))
