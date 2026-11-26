# CloseStandMixerHead

## Judging
- Done when the head is right down on the column, shut over the bowl; the episode ends then.
- It starts tipped up and back on its hinge at the column's top, the beater sticking out over the
  bowl's side. Pushed well down it falls the rest of the way by itself: in 1 ep the last bit took 1
  step (OpenStandMixerHead: a head short of about 60 degrees open fell shut, 7 eps).

## Flow
1. Priors: the mixer stands on the counter ahead, a little to a side; the raised head is 0.2-0.4 m
   ahead of the base, ~1.3 m up; no drive needed (2 eps).
2. `reach to the stand mixer head` (System1, 55-70 steps): the open hand ended at the head's outer
   face on the side away from the bowl, pitch 28-40 (2 eps). In 1 ep the reach already tipped it
   part way.
3. `push the stand mixer head closed` (System1): shut in 12 steps in 1 of 2; in the other it left
   the head nearly level after 27 steps and `continue to push the stand mixer head closed` shut it
   in 1 step (2 eps).
4. Still open after the continue (untested): closed hand on the head's top, on the side away from
   the bowl; push it along its swing, toward the bowl and down, in short `robot.goto(by=...)` legs,
   a look after each. Or `robot.push_arc(H, -90*s, axis='x')`: H = the hinge at the column's top
   (`robot.to_world`), s = +1 with the bowl left of the column, -1 right of it: the reverse of the
   opening push in OpenStandMixerHead.

## Common failures and fixes
- None in the pilot. Head nearly level but the episode still running: one more push or `continue
  to`, not a new reach from home.

## Typical step costs
- Horizon 450. 82 and 83 steps (2 eps): reach 55-70, push 12-27, continue 1.
