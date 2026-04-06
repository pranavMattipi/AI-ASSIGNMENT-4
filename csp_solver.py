def is_safe(node, color, assignment, neighbors):
    for neighbor, c in assignment.items():
        if c == color:
            if (node in neighbors and neighbor in neighbors[node]) or \
               (neighbor in neighbors and node in neighbors[neighbor]):
                return False
    return True


def backtrack(nodes, neighbors, colors, assignment=None):
    if assignment is None:
        assignment = {}

    if len(assignment) == len(nodes):
        return assignment

    for node in nodes:
        if node not in assignment:
            for color in colors:
                if is_safe(node, color, assignment, neighbors):
                    assignment[node] = color
                    result = backtrack(nodes, neighbors, colors, assignment)
                    if result:
                        return result
                    del assignment[node]
            return None