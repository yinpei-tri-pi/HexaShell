# GarnishCupcake
## Judging
- Done when the cinnamon bottle stands on the dining counter close beside the cupcake's plate (not
  on it), the chocolate lies on the plate itself beside the cupcake (not on the cupcake or the rim),
  the cupcake still on the plate, the plate not pushed, and the hand well away from both, at once.
- "Next to" is close: both successes stood the bottle just outside the rim, 15-17 cm from the
  plate's centre (2 eps). Keep it within a few cm of the rim, on the side away from the chocolate.
- One wording. Order is free; the cinnamon first saves a trip (it is at the start).
## Flow
1. Priors: you face the open cabinet; the cinnamon (a small round jar, dark lid, grip 5.4-5.9 cm)
   stands at the front of a shelf ~1.45 m up, a cup, mug or bowl beside it (2 eps). The plate with
   the cupcake and the chocolate bar 17-33 cm from it lie at the stools' edge of the dining counter,
   4.5-5 m away, the counter between you and them (2 eps).
2. Cinnamon by System1 from the start pose: reach, grasp, lift out of the cabinet (6 of 6 steps,
   166-201 steps, 2 eps); the lift leaves it tucked in near the base. Carry it so: no `home()`.
3. System1 `go to the plate with the cupcake on the dining table` drove toward it (75 steps; 72
   and a `continue to` of 56) but stopped at the near side or the end of the counter (2 eps). Then
   measure the plate and the counter's corners with `robot.to_world` and drive round the end
   yourself, `robot.drive(to=(x, y), heading=h)` legs of up to ~3.5 m (42-185 steps each, 2 eps).
4. Stand at the stools' side, square to the edge, the plate ~0.6 m ahead, between stools if need be
   (2 eps); then System1 carries, lowers, releases and retracts the bottle (8 of 8 steps, 2 eps).
5. Look at the gap after each drive leg. A hold near the bottle's top narrowed 5.8 to 4.7 cm in a
   185-step leg and the next drive was refused as slipping (1 ep): stand it on the counter there,
   open, regrasp at mid-height from where the hand is (grasp point 6-7 cm under its top): 5.9 cm,
   which then held through ~330 steps of drives (1 ep).
6. Chocolate (a flat bar, measured 8-9 x 4 x 0.7 cm) by System1: reach, grasp (closed 4.7-4.9 cm),
   lift, carry, lower, release, retract (2 eps). Before `lower`, it must be over bare plate.
## Common failures and fixes
- The gap fell 4.9 to 4.2 cm on the lift and the bar dropped on the counter in the carry (1 ep):
  `robot.measure(('left', (x, y)))`, then pitch 90, yaw its `grip_yaw` (or that +180, nearer the
  hand's yaw), open, 8 cm above, down to its `.on_z`, close (held, 4.5 cm after the lift, 1 ep);
  give System1 the lift and the carry again.
- `lower the chocolate ...` stopped 6 cm over the plate and one `continue to` stayed there (1 ep):
  `robot.goto` down to 2-3 cm over the plate, `speed=0.12`, then System1 `release` (1 ep).
## Typical step costs
- Horizon 1800. Successes 1202 and 1609 (2 eps): cinnamon out 166-201, to the stools' side 360-900
  (the slow one had the regrasp), bottle placed 150-200, chocolate 360-480 (one with a drop). The
  drives eat the budget: plan the route once from the first view of the table, at most 3 legs.
