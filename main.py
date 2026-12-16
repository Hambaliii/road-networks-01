import os
import sys
from itertools import islice


def solve(data):
    import gc
    gc.disable()
    gc.freeze()
    it = map(int, data.split())
    nxt = next
    try:
        t = nxt(it)
    except StopIteration:
        return ""
    inf = 1 << 62
    out = []
    add = out.append
    push = None
    pop = None
    heapify = None
    for _ in range(t):
        n = nxt(it)
        m = nxt(it)
        s = nxt(it)
        hubs = list(islice(it, s))
        if m == 0:
            add(f"{len(set(hubs))} 0")
            continue
        if s == n and len(set(hubs)) == n:
            for _u, _v, _w in islice(zip(it, it, it), m):
                pass
            add(f"{n} 0")
            continue
        if 10 * m > 7 * n * n:
            mat = [[inf] * n for _ in range(n)]
            for u, v, w in islice(zip(it, it, it), m):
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
        maxw = 0
        small_n = n <= 1024
        if small_n:
            for u, v, w in islice(zip(it, it, it), m):
                adj[u].append(v << 20 | w)
                if w > maxw:
                    maxw = w
        else:
            for u, v, w in islice(zip(it, it, it), m):
                adj[u].append(w << 13 | v)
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
                    v = x >> 20 if small_n else x & 8191
                    if not seen[v]:
                        seen[v] = 1
                        stack.append(v)
            add(f"{count} 0")
            continue
        dist = [inf] * n
        if push is None:
            from _heapq import heappush as push
            from _heapq import heappop as pop
            from _heapq import heapify
        count = 0
        total = 0
        dist_l = dist
        adj_l = adj
        push_l = push
        pop_l = pop
        if maxw <= 1024:
            mask = (1 << maxw.bit_length()) - 1
            buckets = [[] for _ in range(mask + 1)]
            b0 = buckets[0]
            for h in hubs:
                if dist_l[h]:
                    dist_l[h] = 0
                    b0.append(h)
            dheap = [0]
            while dheap:
                d = pop_l(dheap)
                bucket = buckets[d & mask]
                if not bucket:
                    continue
                for u in bucket:
                    if dist_l[u] != d:
                        continue
                    count += 1
                    total += d
                    if small_n:
                        for x in adj_l[u]:
                            v = x >> 20
                            nd = d + (x & 1048575)
                            if nd < dist_l[v]:
                                dist_l[v] = nd
                                nb = buckets[nd & mask]
                                if not nb:
                                    push_l(dheap, nd)
                                nb.append(v)
                    else:
                        for x in adj_l[u]:
                            v = x & 8191
                            nd = d + (x >> 13)
                            if nd < dist_l[v]:
                                dist_l[v] = nd
                                nb = buckets[nd & mask]
                                if not nb:
                                    push_l(dheap, nd)
                                nb.append(v)
                bucket.clear()
                if count == n:
                    break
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
                if count == n:
                    break
                if small_n:
                    for x in adj_l[u]:
                        v = x >> 20
                        nd = d + (x & 1048575)
                        if nd < dist_l[v]:
                            dist_l[v] = nd
                            push_l(heap, nd << 13 | v)
                else:
                    for x in adj_l[u]:
                        v = x & 8191
                        nd = d + (x >> 13)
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
