# Final Project - Programming 

Group members:
- Judith Urbieta (judithurbieta01)
- Mario López (mariolopezz1)
- Ralf Aron Rebane (rebanovskyy)
- Helena Cascon (helenacascon)

## Datasets

The analysis uses detailed listings data from Inside Airbnb for Lisbon
and Porto, collected in September 2026.

- [Download Lisbon listings](https://data.insideairbnb.com/portugal/lisbon/lisbon/2026-09-19/data/listings.csv.gz)
- [Download Porto listings](https://data.insideairbnb.com/portugal/norte/porto/2026-09-19/data/listings.csv.gz)

Save the downloaded files in the `data/` folder with these exact names:

- Lisbon: `lisboa_listings.csv.gz`
- Porto: `oporto_listings.csv.gz`

Alternatively, from the repository root, run:

```bash
mkdir -p data
curl -fL "https://data.insideairbnb.com/portugal/lisbon/lisbon/2026-09-19/data/listings.csv.gz" -o data/lisboa_listings.csv.gz
curl -fL "https://data.insideairbnb.com/portugal/norte/porto/2026-09-19/data/listings.csv.gz" -o data/oporto_listings.csv.gz
```

Then open `notebooks/part2.ipynb` and run all cells. The notebook
generates `reports/graph3.png`.

## Simulation rule change

Under the original transaction rule, buyers spend all their accumulated profits when purchasing a property. Under the modified rule, buyers pay only the asking price and retain their remaining funds.

This allows hosts to reinvest their remaining capital in future periods, potentially accelerating property acquisition and increasing ownership concentration.

After 180 monthly iterations, the largest property owner holds 3 properties under the original rule and 7 properties under the modified rule. Both ownership graphs use the same vertical axis scale to allow a direct visual comparison.

A limitation of the modified rule is that properties are sold at their previous transaction prices. Therefore, the modified model does not capture property price appreciation.

## Simulation validation

Automated tests are included in `test_simulation.py` to verify:

- Reproducibility of both simulations using the same random seed.
- Consistent property ownership throughout all 180 iterations.
- Conservation of all 100 properties.
- Compliance with monthly transaction constraints.
- Correct transaction prices under both pricing rules.

The tests can be executed from the project directory using:

```bash
python test_simulation.py
```