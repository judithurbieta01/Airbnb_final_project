"""City: the simulation environment of the Airbnb-style market."""
import pandas as pd

from final_project.host import Host
from final_project.place import Place


class City:
    """Holds all places and hosts and runs the monthly market steps."""

    def __init__(self, size, area_rates, new_rule=False):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        # False = original rule, True = proposed new rule
        self.new_rule = new_rule

    def initialize(self):
        """Create one Place and one Host for every cell of the grid."""
        n = self.size
        places = [Place(place_id=x, host_id=x, city=self)
                  for x in range(n * n)]
        _ = [place.setup() for place in places]
        self.places = places
        hosts = [Host(host_id=x, place=places[x], city=self)
                 for x in range(n * n)]
        self.hosts = hosts

    def execute_transactions(self, transactions):
        """Transfer money and ownership for each approved transaction."""
        for t in transactions:
            buyer = self.hosts[int(t["buyer_id"])]
            seller = self.hosts[int(t["seller_id"])]
            place = self.places[int(t["place_id"])]

            if self.new_rule:
                # NEW RULE: the buyer pays only the asking price
                price = t["bid_price"] - t["spread"]
            else:
                # ORIGINAL RULE: the buyer pays the full bid (all profits)
                price = t["bid_price"]

            # The buyer pays and the seller gets paid
            buyer.profits -= price
            seller.profits += price

            # Ownership changes
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id

            # Record the sale in the price history
            place.price[self.step] = price

    def approve_bids(self, bids):
        """Sort bids by spread and approve the valid ones."""
        if not bids:
            return []
        df = pd.DataFrame(bids).sort_values("spread", ascending=False)

        approved = []
        buyers_used = set()
        places_sold = set()
        for bid in df.to_dict("records"):
            buyer_id = int(bid["buyer_id"])
            place_id = int(bid["place_id"])
            # A buyer buys at most one place, a place is sold once per step
            if buyer_id in buyers_used or place_id in places_sold:
                continue
            approved.append(bid)
            buyers_used.add(buyer_id)
            places_sold.add(place_id)
        return approved

    def clear_market(self):
        """Collect bids, approve them and execute the transactions."""
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids())
        transactions = self.approve_bids(bids)
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """Advance the simulation by one monthly step."""
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
    