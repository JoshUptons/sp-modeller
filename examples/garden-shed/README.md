# Garden shed · curved geometry

> Model a 3 × 5 m plywood shed with a barrel roof on a concrete pad. Start by checking the profile and projections.

![Front, right, plan and isometric views of the shed massing](review.png)

[Sculta source](shed.sculta) · [Original and revised prompts](../../research/prompt-comparisons/README.md)

This first-stage study uses a 150 mm pad below finished floor, a 2100 mm wall line and a crown at 2850 mm. The outer radius is 1875 mm. The inner radius is 1863 mm. Both project from the same centre 975 mm above the floor. The outer roof projects 150 mm horizontally on all sides. The mass stops at the roof underside. Framing, the roof junction, openings, cladding and drainage are outside this example.

A radial cut puts the lower tip inward from the outer edge. At the eave the outer surface is about 1866 mm high and the inner tip about 1860 mm. A vertical cut changes the result even if the plan looks right. Check both profile endpoints. The thin-wall warning merits a section check.

Rebuild in this directory with Sculta 0.4.7.

```sh
sculta eval --strict --no-fs --scene --render review.png --view quad --size 1200 shed.sculta
```
