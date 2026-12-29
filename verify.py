"""Small exact checks of the graph-state note. Standard library, Python 3.10+."""

from itertools import product


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def target_graph(groups, cycle):
    # Build the desired graph by the definition, independently of the schedule.
    label = [i for i, group in enumerate(groups) for _ in group]
    return [
        sum(1 << y for y, j in enumerate(label)
            if (abs(i - j) in (1, len(groups) - 1) if cycle else i != j))
        for i in label
    ]


def schedule(groups, cycle):
    roots = [group[0] for group in groups]
    yield "CZ", list(zip(roots[::2], roots[1::2]))
    if cycle:
        yield "CZ", list(zip(roots[1::2], roots[2::2] + roots[:1]))
    span = 1
    while span < max(map(len, groups)):
        yield "CX", [(group[j], group[j - span]) for group in groups
                     for j in range(span, min(2 * span, len(group)))]
        span *= 2


def replay(n, layers):
    # Bit j of row i encodes the coefficient of x_i*x_j in the binary phase.
    rows = [0] * n
    for gate, pairs in layers:
        wires = [v for pair in pairs for v in pair]
        check(len(set(wires)) == len(wires) and wires and min(wires) >= 0
              and max(wires) < n, "invalid parallel layer")
        for u, v in pairs:
            if gate == "CZ":
                rows[u] ^= 1 << v
                rows[v] ^= 1 << u
            else:
                # CX(new -> old) replaces x_old by x_old XOR x_new.
                check(gate == "CX" and rows[u] == 0, "expected a fresh control")
                for w in range(n):
                    if rows[v] & (1 << w):
                        rows[u] ^= 1 << w
                        rows[w] ^= 1 << u
    return rows


def eta(rows):
    """Find the smallest weight threshold whose stabilizers span all n labels."""
    n = len(rows)
    by_weight = [[] for _ in range(n + 1)]
    for s in range(1, 1 << n):
        # The graph stabilizer indexed by S has binary label (S, Gamma*S).
        z = sum(((s & row).bit_count() % 2) << i for i, row in enumerate(rows))
        by_weight[(s | z).bit_count()].append(s)
    pivots = {}
    for weight, bucket in enumerate(by_weight):
        for word in bucket:
            while word:
                top = word.bit_length() - 1
                if top not in pivots:
                    pivots[top] = word
                    break
                word ^= pivots[top]
        if len(pivots) == n:
            return weight
    raise AssertionError("incomplete stabilizer group")


def verify(sizes):
    cycle = len(sizes) != 2
    m, n = sizes[0], sum(sizes)
    check(len(sizes) % 2 == 0 and (not cycle or len(sizes) >= 6),
          "use a single edge or an even cycle of length at least six")
    check(min(sizes) >= 1 and max(sizes) == m and all(x == m for x in sizes[::2]),
          "all even-indexed bundles (zero based) must have the maximum size")
    check(n <= 16, "limit exhaustive enumeration to 16 qubits")
    groups, start = [], 0
    for size in sizes:
        groups.append(list(range(start, start + size)))
        start += size
    rows = target_graph(groups, cycle)
    layers = list(schedule(groups, cycle))
    check(rows == replay(n, layers), f"wrong graph for {sizes}")
    gates = sum(len(pairs) for _, pairs in layers)
    check(gates == (n if cycle else n - 1), f"gate count for {sizes}")
    weight = eta(rows)
    check(weight == (2 * m + 1 if cycle else m + 1), f"weight for {sizes}")
    lower = (weight - 1).bit_length()
    upper = (2 if cycle else 1) + (m - 1).bit_length()
    check(lower <= len(layers) == upper, f"depth bounds for {sizes}")
    if (m & (m - 1)) == 0:
        check(lower == upper, f"unmatched depth for {sizes}")
    return gates, len(layers), weight


def cases():
    # Ordered parameter instances. Isomorphic graphs are not deduplicated.
    for m in (1, 2, 4, 8):
        for a in range(1, m + 1):
            yield "K", (m, a)
    for ell in (3, 4, 5):
        for m in (1, 2, 4):
            for other in product(range(1, m + 1), repeat=ell):
                sizes = tuple(x for a in other for x in (m, a))
                if sum(sizes) <= 16:
                    yield f"C{2 * ell}", sizes


def main():
    counts = {}
    elements = 0
    for family, sizes in cases():
        gates, depth, weight = verify(sizes)
        counts[family] = counts.get(family, 0) + 1
        elements += (1 << sum(sizes)) - 1
        if sizes in {(8, 7), (8, 8), (4, 1, 4, 2, 4, 1)}:
            print(f"{family} {sizes}: gates={gates}, depth={depth}, eta={weight}")
    check(counts == {"K": 15, "C6": 13, "C8": 17, "C10": 7}, "panel changed")
    print(f"PASS: {sum(counts.values())} power-of-two instances {counts}")
    print(f"Nonidentity stabilizers enumerated on this panel: {elements}")
    # Off the power-of-two panel the proof only gives bounds on minimum depth.
    for sizes in ((3, 2), (3, 1, 3, 2, 3, 1)):
        gates, depth, weight = verify(sizes)
        print(f"Bounds check {sizes}: gates={gates}, eta={weight}, "
              f"{(weight - 1).bit_length()} <= optimal depth <= {depth}")


if __name__ == "__main__":
    main()
