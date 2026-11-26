# DessertUpgrade

## Judging
- Done when both desserts lie on the tray, well inside it (not on its rim, not hanging over),
  let go, and the hand is well away from the tray. The plates do not matter. It fired as System1
  retracted from the tray after the second release (2 eps).
- One wording; two desserts, each on its own plate (2 eps). Name each by its look (cupcake,
  marshmallow, donut, sugar cube, cookie dough ball, cake) and say which plate (colour, side).
- Still running: a dessert is still on its plate or on the tray's rim, or the hand is still over
  the tray.

## Flow
1. Priors: the base starts square in front of the tray on the counter; both plates stand on the
   same counter to one side of it, 0.25-0.7 m from its middle (2 eps).
2. The dessert nearer the tray first, all System1: reach, grasp, lift, carry to the tray, lower
   onto the tray, release, retract (2 of 2 at once, no retries).
3. The other one was 0.4-0.7 m to the side of the hand: drive toward its plate first,
   `robot.drive(left=...)` 0.20-0.23 m with the arm raised (21-22 steps, 2 eps); then System1
   reach, grasp, lift.
4. Drive back toward the tray by about as much (`left=` 0.21-0.30 m, 2 eps), then System1
   `carry the <dessert> to the front of the tray`: it chose the empty part, away from the first
   one (2 eps); lower, release, retract.

## Verified parameters
- Grips that held from the plate to the tray: 4.1-5.7 cm on small desserts, 7.2 cm on a cupcake
  (4 grasps, 2 eps). A 5.0 cm grip narrowed to 4.1 cm in the drive back and still arrived (1 ep).

## Common failures and fixes
- None seen. If a dessert drops onto the counter, it is still reachable: measure it and grasp it
  again; one landing on the tray's rim must be moved inward.
- A drive with the dessert held: keep it short and sideways, the arm raised, and check the
  Grip gap afterwards.

## Typical step costs
- Horizon 1200; successes used 632 and 635 (2 eps): first dessert 280-300, the second with its
  two drives 330-350. Aim for ~650.
