print("Neelam Mridhvik Reddy")
print("1BM24CS344")

import math

pruned = []
visited = []


def alpha_beta(depth, index, maximizing, values, alpha, beta):
    if depth == max_depth:
        visited.append(values[index])
        return values[index], []

    best_path = []

    if maximizing:
        best = -math.inf

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, index * 2 + i,
                False, values, alpha, beta
            )

            if val > best:
                best = val
                best_path = [i] + path

            alpha = max(alpha, best)

            if alpha >= beta:
                if i == 0:
                    prune_nodes(depth, index)
                break

        return best, best_path

    else:
        best = math.inf

        for i in range(2):
            val, path = alpha_beta(
                depth + 1, index * 2 + i,
                True, values, alpha, beta
            )

            if val < best:
                best = val
                best_path = [i] + path

            beta = min(beta, best)

            if alpha >= beta:
                if i == 0:
                    prune_nodes(depth, index)
                break

        return best, best_path


def prune_nodes(depth, index):
    remaining = 2 ** (max_depth - depth - 1)
    start = (index * 2 + 1) * remaining

    pruned.extend(values[start:start + remaining])


values = list(map(int, input(
    "Enter leaf node values: "
).split()))

n = len(values)

if n == 0 or n & (n - 1):
    print("Number of leaf nodes must be a power of 2.")

else:
    max_depth = int(math.log2(n))

    result, path = alpha_beta(
        0, 0, True, values,
        -math.inf, math.inf
    )

    print("\nOptimal root value:", result)
    print("Visited nodes:", visited)
    print("Pruned nodes:", pruned)

    directions = ["Left" if i == 0 else "Right" for i in path]

    print("Optimal path:", " -> ".join(["Root"] + directions))
