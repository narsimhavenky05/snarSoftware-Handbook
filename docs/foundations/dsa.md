# Data structures and algorithms

## Complexity
Time complexity describes growth with input size, not elapsed time. Distinguish worst-case, average and amortized. Space complexity counts auxiliary memory. Binary search needs a sorted search space and maintains a boundary invariant.
| Structure | Typical use | Important trade-off |
|---|---|---|
| Array | Indexed records | Middle insertion O(n) |
| Hash map | Lookup/dedup | Expected O(1); collisions and memory |
| Stack/queue | DFS/BFS | O(1) ends with suitable implementation |
| Heap | Top K / scheduling | Insert/remove O(log n) |
| Balanced tree | Range queries | O(log n) operations |
| Graph | Relationships | BFS/DFS O(V+E) |
## Patterns
Two pointers, sliding window, prefix sums, sorting, binary search, backtracking, BFS/DFS, topological sort, union-find, greedy, dynamic programming.
## Practice
Solve each with brute force first, derive invariant, implement optimized version, test boundaries, calculate complexity. Exercises: two-sum; valid brackets; merge intervals; shortest unweighted path; dependency ordering; coin change; LRU cache. For LRU combine a map and doubly linked list.
## Advanced
Dijkstra requires nonnegative edge weights; Bellman-Ford handles negative weights with cycle detection. Understand amortized resizing, tries, segment trees, Bloom filter false positives and external-memory trade-offs.
