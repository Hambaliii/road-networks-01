# Packed-Edge Dijkstra Sprint

Fastest Python multi-source shortest paths for the make.fun bounty "32 Road Networks: Fastest Python Shortest Paths". For each road network map it computes how many cities are reachable from the nearest hub and the sum of those shortest distances, printing one `<reachable_count> <sum_of_shortest_distances>` line per map.

## Algorithm

- Fused token parse: the whole input is split once and consumed as a single integer stream, with each map's roads read in one triple-zipped pass.
- Packed-edge adjacency: every directed road is stored as one integer (`v << 20 | w`) in per-city lists, so building and scanning adjacency stays allocation-light.
- Hybrid Dijkstra with stale-entry skipping: for small road weights, cities are grouped into per-distance buckets indexed by a heap of distinct distances, so each distance value costs one heap operation instead of one per city; for large weights, a binary heap of packed integer keys (`distance << 13 | city`) avoids tuple allocation. Outdated entries are detected against the distance array and skipped, and settled cities are counted and summed as they pop.
- Min-edge matrix dense Dijkstra for tiny dense maps: when a map is small but road-dense, parallel roads collapse into a min-edge matrix and a scan-based dense Dijkstra avoids heap overhead.
- Zero-weight reachability DFS: when every road weight is zero, all reachable distances are zero, so a plain stack DFS counts reachable cities directly.
- Shortcuts: maps with no roads answer from the hub set alone, and maps where every city is a hub answer `N 0` after consuming their road tokens.

Pure Python 3 standard library, run as `python3 -P -s main.py`.

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Hambaliii/road-networks-01/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Hambaliii/road-networks-01/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Bounty: https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5
