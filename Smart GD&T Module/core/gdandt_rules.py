class GDTRules:

    @staticmethod
    def flatness(surface_points):
        return max(surface_points) - min(surface_points)

    @staticmethod
    def cylindricity(radius_values):
        return max(radius_values) - min(radius_values)

    @staticmethod
    def perpendicularity(angle):
        return abs(90 - angle)
