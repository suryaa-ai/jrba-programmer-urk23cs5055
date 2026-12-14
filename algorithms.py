import heapq




def binary_search(sorted_items, target):
    """Return the index of target or -1 if it is absent."""
    left = 0
    right = len(sorted_items) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1



def merge_sort(items, key=None):
    """Return a stable sorted copy of the items."""
    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result



def find_duplicates(ids):
    """Return duplicate IDs once each in alphabetical order."""
    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)





def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""
    if k <= 0:
        return []

    heaviest = heapq.nsmallest(
        k,
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel[0] for parcel in heaviest]



def build_graph(rows):
    """Build an undirected weighted graph from road rows."""
    graph = {}

    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km

    return graph


def shortest_route(graph, start, end):
    """Find the shortest route between two towns using Dijkstra's algorithm."""

    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    distances = {town: float("inf") for town in graph}
    previous = {}

    distances[start] = 0
    heap = [(0, start)]

    while heap:
        current_distance, current_town = heapq.heappop(heap)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbour, km in graph.get(current_town, {}).items():
            new_distance = current_distance + km

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                previous[neighbour] = current_town
                heapq.heappush(heap, (new_distance, neighbour))

    if distances[end] == float("inf"):
        return (None, [])

    route = []
    current = end

    while current != start:
        route.append(current)
        current = previous[current]

    route.append(start)
    route.reverse()

    return (distances[end], route)

