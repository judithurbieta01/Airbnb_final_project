import random


class Place:
    """Represents a single listing in the city grid."""

    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Initializes neighbors, area quadrant, nightly rate, and initial price."""
        n = self.city.size
        x = self.place_id % n
        y = self.place_id // n

        # 1. Valid adjacent neighbors on the n x n grid
        neighbours = [
            (x - 1, y - 1), (x, y - 1), (x + 1, y - 1),
            (x - 1, y),                 (x + 1, y),
            (x - 1, y + 1), (x, y + 1), (x + 1, y + 1),
        ]
        self.neighbours = [
            i + j * n for i, j in neighbours
            if 0 <= i < n and 0 <= j < n
        ]

        # 2. Quadrant area: 0=bottom-left, 1=bottom-right, 2=top-left, 3=top-right
        self.area = (x >= n / 2) + 2 * (y >= n / 2)

        # 3. Nightly rate drawn randomly from the area's interval
        min_rate, max_rate = self.city.area_rates[self.area]
        self.rate = random.uniform(min_rate, max_rate)

        # 4. Transaction price history starting at step 0
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        """Updates monthly occupancy based on how the listing's rate compares to its area mean."""
        area_rates = [
            p.rate for p in self.city.places
            if p.area == self.area
        ]
        mean_rate = sum(area_rates) / len(area_rates)

        if self.rate > mean_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)