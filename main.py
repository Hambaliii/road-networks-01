import os
import sys
from itertools import islice


def solve(data):
    it = map(int, data.split())
    try:
        t = next(it)
    except StopIteration:
        return ""
    inf = 1 << 62
    out = []
    add = out.append
    push = None
    pop = None
    heapify = None
    for _ in range(t):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = [next(it) for _ in range(s)]
        if m == 0:
            add(f"{len(set(hubs))} 0")
            continue
        if s == n:
            sl = islice(it, 3 * m)
            for _u, _v, _w in zip(sl, sl, sl):
                pass
            add(f"{n} 0")
            continue
        if n <= 160 and m > 2 * n * n:
            mat = [[inf] * n for _ in range(n)]
            sl = islice(it, 3 * m)
            for u, v, w in zip(sl, sl, sl):
                row = mat[u]
                if w < row[v]:
                    row[v] = w
            dist = [inf] * n
            for h in hubs:
                dist[h] = 0
            done = bytearray(n)
            count = 0
            total = 0
            while True:
                du = min(dist)
                if du == inf:
                    break
                u = dist.index(du)
                done[u] = 1
                dist[u] = inf
                count += 1
                total += du
                row = mat[u]
                for v, wgt in enumerate(row):
                    if done[v]:
                        continue
                    nd = du + wgt
                    if nd < dist[v]:
                        dist[v] = nd
            add(f"{count} {total}")
            continue
        adj = [[] for _ in range(n)]
        appends = [a.append for a in adj]
        maxw = 0
        sl = islice(it, 3 * m)
        for u, v, w in zip(sl, sl, sl):
            appends[u](v << 20 | w)
            if w > maxw:
                maxw = w
        if maxw == 0:
            seen = bytearray(n)
            stack = []
            for h in hubs:
                if not seen[h]:
                    seen[h] = 1
                    stack.append(h)
            count = 0
            while stack:
                u = stack.pop()
                count += 1
                for x in adj[u]:
                    v = x >> 20
                    if not seen[v]:
                        seen[v] = 1
                        stack.append(v)
            add(f"{count} 0")
            continue
        dist = [inf] * n
        if push is None:
            from heapq import heappush as push
            from heapq import heappop as pop
            from heapq import heapify
        count = 0
        total = 0
        dist_l = dist
        adj_l = adj
        push_l = push
        pop_l = pop
        if maxw <= 128:
            buckets = {0: []}
            b0 = buckets[0]
            for h in hubs:
                if dist_l[h]:
                    dist_l[h] = 0
                    b0.append(h)
            dheap = [0]
            get = buckets.get
            while dheap:
                d = pop_l(dheap)
                bucket = get(d)
                if bucket is None:
                    continue
                while bucket:
                    u = bucket.pop()
                    if dist_l[u] != d:
                        continue
                    count += 1
                    total += d
                    for x in adj_l[u]:
                        v = x >> 20
                        nd = d + (x & 1048575)
                        if nd < dist_l[v]:
                            dist_l[v] = nd
                            b = get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                push_l(dheap, nd)
                            else:
                                b.append(v)
                del buckets[d]
        else:
            heap = []
            happ = heap.append
            for h in hubs:
                if dist_l[h]:
                    dist_l[h] = 0
                    happ(h)
            heapify(heap)
            while heap:
                key = pop_l(heap)
                d = key >> 13
                u = key & 8191
                if d != dist_l[u]:
                    continue
                count += 1
                total += d
                for x in adj_l[u]:
                    v = x >> 20
                    nd = d + (x & 1048575)
                    if nd < dist_l[v]:
                        dist_l[v] = nd
                        push_l(heap, nd << 13 | v)
        add(f"{count} {total}")
    if not out:
        return ""
    return "\n".join(out) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    in_name = None
    try:
        names = os.listdir(input_dir)
    except OSError:
        names = []
    names.sort()
    for name in names:
        if name.endswith(".in"):
            in_name = name
            in_path = os.path.join(input_dir, name)
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        out_name = in_name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as f:
            f.write(result.encode())
    else:
        data = sys.stdin.buffer.read()
        result = solve(data)
        sys.stdout.buffer.write(result.encode())


if __name__ == "__main__":
    main()
