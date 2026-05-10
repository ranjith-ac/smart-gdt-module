class Tolerance:
    def __init__(self, nominal, upper, lower):
        self.nominal = nominal
        self.upper = upper
        self.lower = lower

    def is_within_limits(self, value):
        return self.lower <= value <= self.upper

    def deviation(self, value):
        return value - self.nominal
