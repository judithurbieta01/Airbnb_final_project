
"""Tests for simulation reproducibility and ownership consistency."""

import random
import unittest
from final_project.city import City

AREA_RATES = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}


class TestSimulation(unittest.TestCase):

    def check_ownership(self, city):
        """Verify that every property has exactly one owner."""
        owned = []

        for host in city.hosts:
            for pid in host.assets:
                owned.append(pid)
                self.assertEqual(
                    city.places[pid].host_id, host.host_id
                )

        self.assertEqual(
            sorted(owned), list(range(city.size ** 2))
        )

    def run_model(self, new_rule):
        """Run 180 months and validate each iteration."""
        random.seed(42)

        city = City(size=10, area_rates=AREA_RATES,
                    new_rule=new_rule)
        city.initialize()

        self.check_ownership(city)

        for _ in range(180):
            transactions = city.iterate()
            self.check_ownership(city)

            # Each buyer can buy at most one place per month.
            buyers = {t["buyer_id"] for t in transactions}
            self.assertEqual(len(buyers), len(transactions))

            # Each property can be sold once per month.
            places = {t["place_id"] for t in transactions}
            self.assertEqual(len(places), len(transactions))

        self.assertEqual(city.step, 180)
        return city

    def snapshot(self, city):
        """Record the final state for comparison."""
        return (
            [(h.profits, sorted(h.assets)) for h in city.hosts],
            [(p.host_id, p.rate, sorted(p.price.items()))
             for p in city.places],
        )

    def test_original_rule(self):
        first = self.run_model(False)
        second = self.run_model(False)

        self.assertEqual(
            self.snapshot(first), self.snapshot(second)
        )

    def test_modified_rule(self):
        first = self.run_model(True)
        second = self.run_model(True)

        self.assertEqual(
            self.snapshot(first), self.snapshot(second)
        )

    def test_transaction_prices(self):
        """Verify that both rules charge the correct price."""
        for new_rule in (False, True):
            with self.subTest(new_rule=new_rule):
                city = City(size=2, area_rates=AREA_RATES,
                            new_rule=new_rule)
                city.initialize()

                buyer, seller = city.hosts[:2]
                place = city.places[1]

                asking_price = place.price[0]
                buyer.profits = asking_price + 1000
                city.step = 1

                bid = next(
                    b for b in buyer.make_bids()
                    if b["place_id"] == 1
                )

                city.execute_transactions([bid])

                expected = (
                    asking_price if new_rule
                    else asking_price + 1000
                )

                self.assertAlmostEqual(place.price[1], expected)
                self.assertAlmostEqual(
                    buyer.profits, 1000 if new_rule else 0
                )
                self.assertAlmostEqual(seller.profits, expected)

                self.check_ownership(city)


if __name__ == "__main__":
    unittest.main(verbosity=2)
