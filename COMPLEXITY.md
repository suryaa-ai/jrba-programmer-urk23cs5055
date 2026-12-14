
# Algorithm Complexity Analysis

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search() | O(log n) | O(1) | Each iteration halves the search range. |
| merge_sort() | O(n log n) | O(n) | The list is divided recursively and merged. |
| find_duplicates() | O(n) | O(n) | Set operations take O(1) average time per item. |
| top_k_heaviest() | O(n log k) | O(k) | A heap selects the k heaviest parcels. |
| shortest_route() | O((V + E) log V) | O(V + E) | Dijkstra's algorithm uses a priority queue and adjacency graph. |

## Complexity Explanation

- n represents the number of elements.
- V represents the number of towns (vertices).
- E represents the number of roads (edges).
- Space complexity includes auxiliary data structures.
- The complexity of top_k_heaviest() assumes k is smaller than n; when k is comparable to n, its worst-case time is O(n log n).
