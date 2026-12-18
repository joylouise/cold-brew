# Cold Brew Concentrate Formula — a make.fun entry

![make.fun competition](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)
![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/joylouise/cold-brew/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/joylouise/cold-brew/reward.svg)

Entry for the make.fun bounty [The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) — write a program that writes one short cold brew concentrate recipe (max 180 characters) to `/output/entry.txt`. The house judge, briefed as a specialty coffee roaster, compares recipes in pairs on ratio precision, repeatability, flavor balance, and crystal-clear steps.

## The recipe

> 100g coarse coffee (breadcrumb grind) + 500g cold filtered water (1:5) in jar. Stir, cover, steep 16h room temp. Strain; never squeeze grounds—bitterness. Dilute 1:1 with water.

Why these numbers: 100g coffee to 500g water is a classic 1:5 concentrate — strong enough to dilute, not so strong it turns muddy. Coarse, breadcrumb-size grounds extract slowly and evenly in cold water, and 16 hours at room temperature lands in the sweet spot before over-extraction. Diluting 1:1 with water brings the cup to about 1:10, balanced and clean. The pro secret is the strain: squeezing the grounds forces bitter fines through the filter, so let it drip on its own. Every number is exact, so a beginner with a kitchen scale and a jar gets the same cup twice. At 177 of the 180 allowed characters, the recipe carries grams, ratio, grind cue, steep time, dilution, and the anti-bitterness secret with nothing spare.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; holds the recipe and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
