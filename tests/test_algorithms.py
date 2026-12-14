
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from algorithms import (
    binary_search,
    merge_sort,
    find_duplicates,
    top_k_heaviest,
    build_graph,
    shortest_route,
)


def test_binary_search_found():
    assert binary_search([3, 8, 15, 21, 34, 55], 21) == 3


def test_binary_search_not_found():
    assert binary_search([3, 8, 15, 21, 34, 55], 4) == -1


def test_binary_search_empty():
    assert binary_search([], 10) == -1


def test_binary_search_single_item():
    assert binary_search([10], 10) == 0


def test_merge_sort():
    assert merge_sort([42, 7, 19, 7, 3, 25]) == [3, 7, 7, 19, 25, 42]


def test_merge_sort_original_unchanged():
    original = [42, 7, 19, 3]
    merge_sort(original)
    assert original == [42, 7, 19, 3]


def test_merge_sort_stable():
    records = [
        ("VPS1001", "Madurai"),
        ("VPS1011", "Madurai"),
        ("VPS1003", "Karur"),
    ]
    result = merge_sort(records, key=lambda r: r[1])
    assert result == [
        ("VPS1003", "Karur"),
        ("VPS1001", "Madurai"),
        ("VPS1011", "Madurai"),
    ]


def test_find_duplicates():
    ids = ["B", "A", "B", "C", "A", "B"]
    assert find_duplicates(ids) == ["A", "B"]


def test_find_duplicates_none():
    assert find_duplicates(["A", "B", "C"]) == []


def test_top_k_heaviest():
    parcels = [
        ("VPS1001", 2.5),
        ("VPS1002", 0.8),
        ("VPS1003", 12),
        ("VPS1005", 4.2),
        ("VPS1012", 18.4),
        ("VPS1013", 12),
    ]
    assert top_k_heaviest(parcels, 3) == [
        "VPS1012", "VPS1003", "VPS1013"
    ]


def test_top_k_zero():
    assert top_k_heaviest([("VPS1001", 2)], 0) == []


def test_top_k_more_than_length():
    parcels = [("VPS1001", 2), ("VPS1002", 5)]
    assert top_k_heaviest(parcels, 5) == ["VPS1002", "VPS1001"]


def test_build_graph_bidirectional():
    graph = build_graph([("TownA", "TownB", 10)])
    assert graph["TownA"]["TownB"] == 10
    assert graph["TownB"]["TownA"] == 10


def test_shortest_route():
    graph = build_graph([
        ("Tiruchirappalli", "Dindigul", 100),
        ("Dindigul", "Madurai", 65),
    ])
    assert shortest_route(graph, "Tiruchirappalli", "Madurai") == (
        165, ["Tiruchirappalli", "Dindigul", "Madurai"]
    )


def test_shortest_route_disconnected():
    graph = build_graph([
        ("TownA", "TownB", 10),
        ("TownC", "TownD", 20),
    ])
    assert shortest_route(graph, "TownA", "TownD") == (None, [])


def test_shortest_route_same_town():
    graph = build_graph([("TownA", "TownB", 10)])
    assert shortest_route(graph, "TownA", "TownA") == (0, ["TownA"])


def test_shortest_route_unknown_town():
    graph = build_graph([("TownA", "TownB", 10)])
    with pytest.raises(ValueError, match="Unknown town: Missing"):
        shortest_route(graph, "Missing", "TownB")
