# Agent instructions and corrections

The two modelling prompts are stored verbatim in [A](A.txt) and [B](B.txt). Each first message consisted of the following instructions, one blank line and the assigned prompt. NN represents the two-digit trial number.

> Isolated experiment. Do not read project files, previous work, or web. You may run only `sculta spec` for syntax. Do not evaluate or test before submission. Save your first script verbatim to stage-9/NN.sculta using apply_patch, then return only the script. Limit 1400 tokens for the script.

## Trial 01 (A)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/01.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 9: unary '-': expected number

## Trial 02 (B)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/02.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 16: expected ')', got '['

## Trial 03 (B)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/03.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 19: expected ')', got identifier 'deg'

## Trial 04 (A)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/04.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 19: invariant violation on 'ROOF_001': self-intersecting surface on result (faces of one shell pass through each other) near (-0.105, 3.383, 1.922); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)

## Trial 05 (A)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/05.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 14: invariant violation on 'MASS_001': self-intersecting surface on result (faces of one shell pass through each other) near (1.500, 1.667, 1.387); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)

## Trial 06 (B)

One repair attempt. Preserve all original requirements and isolation rules. Save revised script only to stage-9/repaired/06.sculta using apply_patch, no test runs. Reply only with saved filename. Sculta diagnostic: line 14: unexpected character ':'
