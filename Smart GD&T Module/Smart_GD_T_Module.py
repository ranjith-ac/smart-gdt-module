from core.tolerance import Tolerance
from core.stackup import StackUp
from core.gdandt_rules import GDTRules
from utils.validator import Validator
from utils.logger import Logger

# Define tolerances
t1 = Tolerance(10, 10.2, 9.8)
t2 = Tolerance(5, 5.1, 4.9)

# Stack-up analysis
stack = StackUp([t1, t2])
Logger.log(f"Worst Case: {stack.worst_case()}")
Logger.log(f"Statistical: {stack.statistical()}")

# GD&T check
flatness_error = GDTRules.flatness([0.01, 0.02, 0.015])
Logger.log(f"Flatness Error: {flatness_error}")

# Validation
value = 10.1
Logger.log(f"Validation: {Validator.validate_tolerance(value, t1)}")

import matplotlib.pyplot as plt
import numpy as np

# Generate statistical data for graph
values = []

for _ in range(1000):
    total = sum([
        np.random.uniform(t.lower, t.upper)
        for t in [t1, t2]
    ])
    values.append(total)

# Plot histogram (distribution)
plt.hist(values, bins=30)
plt.title("Tolerance Stack Distribution")
plt.xlabel("Dimension Value")
plt.ylabel("Frequency")
plt.savefig("tolerance_distribution.png")
plt.show()

# Real example: Shaft & Hole
shaft = Tolerance(50, 50.02, 49.98)
hole = Tolerance(50.05, 50.08, 50.02)

clearance = hole.nominal - shaft.nominal
Logger.log(f"Clearance: {clearance}")