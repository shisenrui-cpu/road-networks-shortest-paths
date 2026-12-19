from _heapq import heappush, heappop
from os import environ, listdir

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        end = pos + 3 * m
        # Small-weight hint from the first few roads: if they are all tiny,
        # track the true maximum while building, for Dial's bucket method.
        track = m > 0 and max(nums[pos + 2:pos + 2 + 3 * min(m, 64):3]) <= 10
        maxw = 0
        if 2 * m > 3 * n * n:
            # Dense map: many parallel roads. Keep only the shortest road
            # between each pair, in a matrix, then read the rows back.
            mat = [[INF] * n for _ in range(n)]
            it = iter(nums[pos:end])
            if track:
                for u, v, w in zip(it, it, it):
                    if w > maxw:
                        maxw = w
                    row = mat[u]
                    if w < row[v]:
                        row[v] = w
            else:
                for u, v, w in zip(it, it, it):
                    row = mat[u]
                    if w < row[v]:
                        row[v] = w
            adj = [[(v, w) for v, w in enumerate(row) if w != INF]
                   for row in mat]
        else:
            adj = [[] for _ in range(n)]
            it = iter(nums[pos:end])
            if track:
                for u, v, w in zip(it, it, it):
                    if w > maxw:
                        maxw = w
                    adj[u].append((v, w))
            else:
                for u, v, w in zip(it, it, it):
                    adj[u].append((v, w))
        pos = end
        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        if track and maxw <= 10:
            # Dial: integer weights 0..maxw, so queued distances span at
            # most maxw and fit a circular array of maxw + 1 buckets.
            size = maxw + 1
            buckets = [[] for _ in range(size)]
            buckets[0] = list(hubs)
            remaining = len(hubs)
            settled = bytearray(n)
            d = 0
            while remaining:
                bucket = buckets[d % size]
                if not bucket:
                    d += 1
                    continue
                while bucket:
                    u = bucket.pop()
                    remaining -= 1
                    if settled[u] or dist[u] != d:
                        continue
                    settled[u] = 1
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd % size].append(v)
                            remaining += 1
                d += 1
        else:
            # Multi-source Dijkstra; heap entries pack (distance, node)
            # into one integer, distance << 13 | node (n <= 5000 < 8192).
            heap = list(hubs)
            while heap:
                x = heappop(heap)
                d = x >> 13
                u = x & 8191
                if d != dist[u]:
                    continue
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        reached = n - dist.count(INF)
        total = sum(dist) - INF * (n - reached)
        answers.append(str(reached) + " " + str(total))
    return "\n".join(answers) + "\n"


try:
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    text = solve(open(in_dir + "/" + name, "rb").read())
    open(out_dir + "/" + name[:-2] + "out", "w").write(text)
except Exception:
    open(1, "w").write(solve(open(0, "rb").read()))
