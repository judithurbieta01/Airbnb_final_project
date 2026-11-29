# Final Project - Programming 

Group members:
- Judith Urbieta (judithurbieta01)
- Mario López (mariolopezz1)
- [Nombre Ralph] ([usuario Ralph])
- [Nombre Elena] ([usuario Elena])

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