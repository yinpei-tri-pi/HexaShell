# SetupFruitBowl

## Judging
- Done when both fruits the task names lie inside the bowl and the bowl still stands on the dining
  counter, the hand moved away from the bowl. Leave the bowl where it is; the doors may stay open.
  It fired as System1 retracted from the bowl after the second fruit (2 eps).
- "Retrieve the X and Y from the fridge ...": X lay on the top shelf, Y on the shelf below (2 eps).
- Still running after the second release: a fruit on the rim or bounced out, the hand near.

## Flow
1. Priors (2 eps): a closed two-door fridge ahead. The top shelf ~1.45 m up, the next ~1.1-1.15 m,
   the fruits near the front middle. The bowl, 20-23 cm across, on the dining counter near its
   stools' edge (18 cm in, 1 ep), 2.4-3.8 m away, behind you (found at heading -115 and -164).
2. Doors: System1 reach, grasp, pull for each door (4 of 4 opened wide; once its reach already
   closed on the handle: go straight to the pull). The pulls drag the base back a little.
3. Drive forward until the fruit is ~0.55 m ahead, the base square between the open doors (2 eps,
   23 steps; at 0.8 m a dry run was out of reach). System1 `reach to the peach on the upper
   fridge shelf`, grasp, lift (4 of 4; closes 5.7-6.8 cm held all the way; the lift ends near the
   base, out of the fridge).
4. Back straight out 0.45-0.5 m before turning, the doors open beside you. Turn and look; one turn
   did not show the table in either ep: turn again, the other way. `robot.measure` the bowl on its
   pixel, `robot.to_world` on the counter's ends and edges.
5. Drive yourself (System1's drives to the dining counter stopped on the wrong side of it in
   SetupBowls, 2 eps): round the counter's end on clear floor in straight legs to the stools'
   side (the short reach; the far side was ~0.6 m from the bowl, 1 ep). Stop square to the bowl,
   its centre 0.57-0.62 m ahead (2 eps). Turn in open floor, then drive in: a turn beside the
   stools was BLOCKED (1 ep).
6. System1 `carry the peach to the bowl on the dining table`, `lower the peach into the bowl`
   (one `continue to` in 2 of 4: it stopped a few cm over the near rim), `release`, `retract the
   arm from the bowl`. Release only with the fruit over the bowl's inside.
7. Back by the same legs to the same base pose at the fridge (`robot.drive(to=..., heading=...)`),
   the doors still open; the second fruit the same way, set beside the first.

## Verified parameters
- The second fruit, from the first pick's base pose: reach, grasp and lift by System1 at once
  (2 eps), 166-184 steps.
- Fridge to bowl 185-355 steps, bowl to fridge 300-345 (2 eps), legs of 1-3 m at ~55 steps per metre.

## Common failures and fixes
- None lost. After `lift the pear` a joint stood at its limit (1 ep): give System1 the next step,
  or `robot.home()` first if your own move is refused.

## Typical step costs
- Horizon 3750. Successes 2104 and 2451 (2 eps): doors 510-530, each pick 165-195, search
  125-140, to the bowl 185-355, each placement 140-225, back to the fridge 300-345. Aim for ~2300.
