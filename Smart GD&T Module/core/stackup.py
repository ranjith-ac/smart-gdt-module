import numpy as np

class StackUp:
    def __init__(self, tolerances):
        self.tolerances = tolerances

    def worst_case(self):
        upper = sum([t.upper for t in self.tolerances])
        lower = sum([t.lower for t in self.tolerances])
        return upper, lower

    def statistical(self, samples=10000):
        results = []
        for _ in range(samples):
            total = sum([
                np.random.uniform(t.lower, t.upper)
                for t in self.tolerances
            ])
            results.append(total)
        return float(np.mean(results)), float(np.std(results))
