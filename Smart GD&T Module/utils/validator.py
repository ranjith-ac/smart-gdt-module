class Validator:
    @staticmethod
    def validate_tolerance(value, tol):
        return tol.is_within_limits(value)
