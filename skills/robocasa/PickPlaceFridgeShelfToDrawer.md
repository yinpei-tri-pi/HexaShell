# PickPlaceFridgeShelfToDrawer
## Judging
- Done when the fruit or vegetable lies wholly inside the drawer that stands open (pulled out at the
  start), not on its rim or front lip, let go, and the hand backed off; it fired on the release
  (2 eps). Leave the other item on the shelf where it is.
- The doors start wide open and the drawer pulled out: no door or drawer work (2 eps).
## Flow
1. Priors: the item at the front of one of the upper shelves, ~0.47-0.51 m ahead (1.07 and 1.39 m
   up); the open drawer below, between ~0.12 and ~0.44 m ahead, its floor ~0.75 m up (1 ep,
   `robot.to_world`). The base never moved (2 eps).
2. System1: reach (pitch 46-60), grasp, `lift <item> off the shelf` (it draws the item back 23-27 cm,
   to ~0.24 m ahead, which is already over the drawer: no carry needed, 2 eps), lower into the
   drawer, release.
3. Small or thin items: System1's grasp of a lemon wedge closed on nothing (1 of 1). By hand:
   `robot.gripper('open')`, `robot.goto` its measured centre at the hand's angles (pitch 47),
   `robot.gripper('close')`: held at 1.5 cm (1 ep).
4. A held wedge then read "closed fully" and "let go" through the lift and the lower, yet it sat at
   the fingertips: look at the wrist picture before redoing a grasp (1 ep).
5. Before the release, look: the item below the drawer's rim, over its middle, clear of its walls.
## Verified parameters
- Held: apple 6.0-6.1 cm, lemon wedge 1.5 cm (2 eps). Released with the grasp point 0.30-0.33 m
  ahead at 0.89-1.0 m, pitch 74-80 (2 eps).
## Common failures and fixes
- Keep the hand and the base clear of the open doors: in PackIdenticalLunches a door pushed shut
  cost hundreds of steps. `robot.home()` only with the hand out of the fridge.
- Released over the drawer's lip or the shelf's edge, it may rest half out: lower it below the
  rim first.
## Typical step costs
- Horizon 600. 211-273 steps (2 eps): reach 72-76, grasp 31-50, regrasp by hand 34, lift 30-32,
  lower 42-63, release 20-34.
