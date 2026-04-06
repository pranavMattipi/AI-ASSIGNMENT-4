from csp_solver import backtrack

states = ["WA", "NT", "Q", "SA", "NSW", "V", "T"]

neighbors = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "Q": ["NT", "SA", "NSW"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}

colors = ["Red", "Green", "Blue"]

solution = backtrack(states, neighbors, colors)

print("Australia Map Coloring:")
for s, c in solution.items():
    print(s, "→", c)