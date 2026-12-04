import math
from typing import List, Tuple, Optional


class VectorStore:
    """In‑memory store for vectors.

    Each entry is a tuple ``(id, vector)`` where ``id`` is a string identifier
    and ``vector`` is a list of numbers (all vectors must have the same length).
    """

    def __init__(self, items: Optional[List[Tuple[str, List[float]]]] = None):
        self.items: List[Tuple[str, List[float]]] = items or []

    def add(self, vid: str, vector: List[float]) -> None:
        self.items.append((vid, vector))

    def all(self) -> List[Tuple[str, List[float]]]:
        return self.items


def euclidean_distance(a: List[float], b: List[float]) -> float:
    if len(a) != len(b):
        raise ValueError("Vectors must have the same dimension")
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def search_knn(query: List[float], k: int, store: VectorStore) -> List[Tuple[str, float, List[float]]]:
    """Return the *k* closest vectors to ``query``.

    The result is a list of ``(id, distance, vector)`` sorted by ascending distance.
    If ``k`` exceeds the number of stored vectors, all vectors are returned.
    """
    if k <= 0:
        raise ValueError("k must be a positive integer")
    distances = []
    for vid, vec in store.all():
        dist = euclidean_distance(query, vec)
        distances.append((vid, dist, vec))
    distances.sort(key=lambda t: t[1])
    return distances[:k]


def _demo() -> None:
    # Small built‑in store mimicking the upstream example vectors
    store = VectorStore([
        ("vec1", [0.8, 0.7, 0.9, 0.8, 0.6, 0.7, 0.9, 0.5]),  # identical to happy ref
        ("vec2", [0.7, 0.6, 0.8, 0.7, 0.5, 0.6, 0.8, 0.4]),
        ("vec3", [0.6, 0.5, 0.7, 0.6, 0.4, 0.5, 0.7, 0.3]),
        ("vec4", [0.2, 0.3, 0.2, 0.2, 0.3, 0.3, 0.2, 0.7]),  # stressed reference
    ])
    happy_ref = [0.8, 0.7, 0.9, 0.8, 0.6, 0.7, 0.9, 0.5]
    k = 3
    results = search_knn(happy_ref, k, store)
    print(f"Searching for the {k} nearest vectors to {happy_ref} (k={k})")
    for vid, dist, vec in results:
        print(f"ID: {vid:<4}  Distance: {dist:.4f}  Vector: {vec}")


if __name__ == "__main__":
    _demo()
