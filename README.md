# Sunrise Smash — Fridge Raid Breakfast entry

make.fun bounty: **Fridge Raid Breakfast: The $5 Student Recipe Contest**
(`u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6`)

## What it does

`main.py` (pure Python standard library, no third-party packages) writes one
recipe to `/output/entry.txt`: **Sunrise Smash**, a golden oat-egg pan-cake
with peas and sweetcorn and cool yogurt on top — a 10-minute, high-protein
breakfast from a basic student fridge (eggs, oats, yogurt, frozen veg, one
pan). The recipe has a catchy name, an ingredient list with amounts,
numbered steps in order, and an honest rough protein figure (~30 g per
serving: 2 eggs ~12 g, 40 g oats ~5 g, 150 g Greek yogurt ~15 g).

## Run it

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=entry.txt python3 main.py   # write somewhere else (local test)
```

## Output

The written file is UTF-8 text, 972 characters — inside the sealed gate's
1–1000 character range, not only whitespace.

## License

MIT — see `LICENSE`.
