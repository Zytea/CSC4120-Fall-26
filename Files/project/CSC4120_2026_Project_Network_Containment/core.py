"""Linear-space weighted trees and incremental simultaneous-spread evaluation."""
import json
from dataclasses import dataclass

VERSION = "weighted-trees-v1"


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    def reject(value):
        raise ValueError(f"non-finite JSON number: {value}")

    return json.loads(text, object_pairs_hook=pairs, parse_constant=reject)


@dataclass(frozen=True)
class Tree:
    parent: tuple
    children: tuple
    order: tuple
    values: tuple
    depth: tuple
    size: tuple
    weight: tuple

    @property
    def n(self):
        return len(self.parent)

    @property
    def total(self):
        return self.weight[0]

    def as_dict(self):
        return {"n": self.n, "root": 0, "parent": list(self.parent), "values": list(self.values)}


def parse_tree(data):
    if not isinstance(data, dict) or set(data) != {"n", "root", "parent", "values"}:
        raise ValueError("input must contain exactly n, root, parent, values")
    n, root, parent = data["n"], data["root"], data["parent"]
    if type(n) is not int or n < 1 or type(root) is not int or root != 0:
        raise ValueError("n must be positive and root must be integer 0")
    if not isinstance(parent, list) or len(parent) != n:
        raise ValueError("parent must be a length-n array")
    if any(type(p) is not int for p in parent) or parent[0] != -1:
        raise ValueError("parent entries must be integers; parent[0] must be -1")
    children = [[] for _ in range(n)]
    for v in range(1, n):
        p = parent[v]
        if p < 0 or p >= n or p == v:
            raise ValueError(f"invalid parent of vertex {v}")
        children[p].append(v)
    order = [0]
    for u in order:
        order.extend(children[u])
    if len(order) != n:
        raise ValueError("parent array must form one rooted tree (cycle/disconnection)")

    values = data["values"]
    if (not isinstance(values, list) or len(values) != n
            or any(type(v) is not int or v < 0 for v in values)
            or values[0] != 0 or (n > 1 and not sum(values))):
        raise ValueError("nonnegative integer values, root zero, positive nonroot total required")
    depth, size, weight = [0] * n, [1] * n, list(values)
    for v in order[1:]:
        depth[v] = depth[parent[v]] + 1
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
        weight[parent[v]] += weight[v]
    return Tree(tuple(parent), tuple(tuple(c) for c in children), tuple(order), tuple(values),
                tuple(depth), tuple(size), tuple(weight))


def evaluate(tree, response):
    """Full legal action set, including deeper and indirectly safe vertices.

    Only newly infected vertices need advancing: every older infected vertex's
    neighbors are already infected or permanently vaccinated. Total spread work
    is linear in the tree, even for long episodes.
    """
    state, frontier, trace = bytearray(tree.n), set(tree.children[0]), []
    state[0] = 1
    infected_value, infected_count, schedule, error = 0, 1, [], None
    max_frontier = len(frontier)
    try:
        obj = strict_json(response) if isinstance(response, str) else response
        if not isinstance(obj, dict) or set(obj) != {"schedule"}:
            raise ValueError("output must contain exactly schedule")
        schedule = obj["schedule"]
        if (not isinstance(schedule, list) or len(schedule) > tree.n
                or any(type(v) is not int for v in schedule)):
            raise ValueError("schedule must contain at most n integer IDs, not booleans")
        for turn, v in enumerate(schedule, 1):
            if not frontier:
                break
            if not 0 <= v < tree.n or state[v]:
                raise ValueError("vaccination is out of range, infected or already vaccinated")
            state[v] = 2
            newly = sorted(u for u in frontier if state[u] == 0)
            for u in newly:
                state[u] = 1
                infected_value += tree.values[u]
            infected_count += len(newly)
            trace.append({"round": turn, "vaccinated": v, "newly_infected": newly,
                          "infected_value": infected_value})
            frontier = {w for u in newly for w in tree.children[u] if state[w] == 0}
            max_frontier = max(max_frontier, len(frontier))
        if frontier:
            raise ValueError("schedule ended before containment")
    except (ValueError, TypeError) as exc:
        error = str(exc)
    valid = error is None
    saved = tree.total - infected_value if valid else 0
    count = tree.n - infected_count if valid else 0
    return {"rules_version": VERSION, "valid": valid, "error": error,
            "saved_value": saved, "total_value": tree.total,
            "score": saved / max(1, tree.total), "saved_vertices": count,
            "count_score": count / max(1, tree.n - 1), "rounds": len(trace),
            "max_frontier": max_frontier, "trace": trace,
            "ignored_tail": len(schedule) - len(trace) if valid else 0}
