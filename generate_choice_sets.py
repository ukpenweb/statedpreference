import random
import pandas as pd

# Logic explanation:
"""
This script creates 8 choice sets with trade-offs between three attributes:
1. Time it takes (5–45 minutes)
2. Cost (₦100–₦500)
3. Arrival uncertainty (±3–10 minutes)

Trade-off rule:
No option dominates the other on all attributes. At least one is better in one aspect and worse in another.
"""

# Attribute ranges (updated as requested)
time_options = list(range(5, 50, 5))  # 5 to 45 minutes
cost_options = list(range(100, 550, 50))  # ₦100 to ₦500
uncertainty_options = list(range(3, 11))  # ±3 to ±10 minutes

def generate_tradeoff_pair():
    while True:
        A = [random.choice(time_options), random.choice(cost_options), random.choice(uncertainty_options)]
        B = [random.choice(time_options), random.choice(cost_options), random.choice(uncertainty_options)]

        # Enforce trade-off (not strictly dominant)
        if ((A[0] < B[0] and A[1] > B[1]) or
            (A[0] > B[0] and A[1] < B[1]) or
            (A[2] < B[2] and A[1] > B[1]) or
            (A[2] > B[2] and A[1] < B[1])):
            return A, B

# Generate 8 choice sets
choice_sets = []
for i in range(1, 9):
    A, B = generate_tradeoff_pair()
    choice_sets.append({
        "Set": f"Set {i}",
        "A": A,
        "B": B
    })

# Build DataFrame
rows = []
for cs in choice_sets:
    set_id = cs["Set"]
    A, B = cs["A"], cs["B"]
    rows.extend([
        [set_id, "Time it takes", f"{A[0]} minutes", f"{B[0]} minutes"],
        [set_id, "Cost", f"₦{A[1]}", f"₦{B[1]}"],
        [set_id, "Arrival uncertainty", f"±{A[2]} minutes", f"±{B[2]} minutes"],
        [set_id, "Your choice", "☐ Option A", "☐ Option B"],
    ])

df = pd.DataFrame(rows, columns=["Choice Set", "Attribute", "Option A", "Option B"])
df.to_csv("choice_sets.csv", index=False)
print("Choice sets saved to choice_sets.csv")
