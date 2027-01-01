# Detached garage · space planning

> Can a car and SUV stay parked while the rear workshop and storage remain accessible?

![Garage cutaway showing parked vehicle envelopes and rear work zone](cutaway.png)

[Full model](garage.sculta) · [Cutaway](cutaway.sculta) · [33 recorded cases](../../evals/benchmarks/garage.csv)

This study uses hypothetical dimensions. Start with an 8000 × 9000 mm exterior, two 170 mm walls, a 500 mm front gap, a 5100 mm SUV and a 2500 mm workshop. That leaves 560 mm before the workshop, 60 above the chosen minimum. The side entry leads to the work zone and the vehicles have 1700 mm between them. The diagram assumes closed vehicles. Approach, door travel, tailgate clearance and structural details remain unresolved.

All 33 model variants passed the original geometry checks. Seventeen met both test preferences of 500 mm behind the SUV and 900 mm between vehicles. At 8500 depth, changing the width cannot recover the missing depth. A 9300 option gives 860 mm behind the SUV.

Recreate the preview in this directory with Sculta 0.4.7. Colours and 1 mm markers identify areas and footprints. Exclude those markers from physical quantities.

```sh
sculta eval --strict --no-fs --scene --render cutaway.png --view iso --size 1400 cutaway.sculta
```
