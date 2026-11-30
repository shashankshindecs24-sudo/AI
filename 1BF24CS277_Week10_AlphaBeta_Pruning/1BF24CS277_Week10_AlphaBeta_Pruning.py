
def alpha_beta(depth, node, maximizing, values,
               alpha, beta, path):

    # Leaf node
    if depth == 3:
        return values[node], path + [values[node]]

    if maximizing:
        best = float('-inf')
        best_path = []

        for i in range(2):
            val, current_path = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta,
                path + [f"MAX-{node}"]
            )

            if val > best:
                best = val
                best_path = current_path

            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best, best_path

    else:
        best = float('inf')
        best_path = []

        for i in range(2):
            val, current_path = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta,
                path + [f"MIN-{node}"]
            )

            if val < best:
                best = val
                best_path = current_path

            beta = min(beta, best)

            if alpha >= beta:
                break

        return best, best_path


# Main program
print("SHASHANK SHINDE 1BF24CS277")
print("Enter 8 leaf node values:")
values = list(map(int, input().split()))

if len(values) != 8:
    print("Please enter exactly 8 values.")
else:
    result, path = alpha_beta(
        0, 0, True,
        values,
        float('-inf'),
        float('inf'),
        ["ROOT"]
    )

    print("\nOptimal Value:", result)
    print("Optimal Path:")

    for node in path:
        print(node, end=" -> ")
    print("END")