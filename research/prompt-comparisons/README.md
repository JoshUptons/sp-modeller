# Shed prompt comparison

The same shed geometry was requested in six independent sessions per round. Trials 01, 04 and 05 used a structured list. Trials 02, 03 and 06 used prose. Sculta CLI 0.4.7 evaluated the submissions in strict mode. The archive includes intentional errors. Run only reviewed scripts in isolation.

| Historical condition | Structured | Prose | First attempts that ran | First attempts within 1 mm |
| --- | --- | --- | ---: | ---: |
| Original | [A](A.txt) | [B](B.txt) | 0/6 | 0/6 |
| Geometry and syntax guidance | [A guided](A-guided.txt) | [B guided](B-guided.txt) | 6/6 | 6/6 |

[Initial scripts](initial/) · [Repair requests](messages.md) · [Repaired scripts](repaired/) · [Guided scripts](guided/) · [Per-attempt results](../../evals/benchmarks/shed.csv)

Each original script received one diagnostic. Four repairs ran and one met the reference. Three repairs cut the eave vertically, yielding about 19.85 mm maximum error. The first prompt left that cut unspecified. Revised prompts defined radial cuts and shared contact vertices and added syntax guidance. No corrections were needed in that round.

The historical score used the named solids, bounding boxes, watertightness, flush contacts and transverse sections including inner and outer radii, gaps, overlaps, crown and wall line. Blank errors in the CSV mean no numeric score. A and B both succeeded with added guidance. The task and sample are too small to establish a universal wording preference or attribute the difference to any single instruction. These trials predate the current skill. Replaying scripts cannot measure the effect of installing it.
