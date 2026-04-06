from csp_solver import backtrack
from telangana_data import districts, neighbors

colors = ["Red", "Green", "Blue", "Yellow"]

solution = backtrack(districts, neighbors, colors)

print("\nTelangana Map Coloring:")
for d, c in solution.items():
    print(d, "→", c)