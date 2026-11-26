# HotDogSetup
## Judging
- Done when the bun and the sausage both lie on the big plate on the dining counter, each on the
  plate itself, side by side (a sausage in or on the bun fails, as in PortionHotDogs), the named
  bottle stands on the counter close beside that plate (not on it), the plate not pushed, and the
  hand well away from all four, at once. The bun's own plate on the start counter does not count.
- The bottle is the one the instruction names (ketchup, mustard, ...). No pilot episode ran:
  all below comes from the task's set-up and from siblings.
## Flow
1. Priors: you start facing the bun on a small plate on a counter, the bottle on a shelf of the
   open cabinet over it (the cinnamon in GarnishCupcake: ~1.45 m up); the fridge, doors shut, has
   the sausage at the front of an upper shelf near its middle (the wedge in AddLemonToFish: 1.42-
   1.44 m); the big empty plate sits at the stools' edge of the dining counter. Five legs: bun to
   the table, back, bottle to the table, to the fridge, sausage to the table.
2. Record `robot.state().base` at each stop of the first trip and replay those legs with
   `robot.drive(to=(x, y), heading=h)` on the next trips; back to the start pose:
   `robot.drive(to=(0, 0), heading=0)`.
3. Bun: by System1. By hand as in PortionHotDogs: pitch 90, yaw `grip_yaw`, down to 1.5-2 cm
   below its measured top, close (held at 5.5-7 cm), lift 0.17. Drives held items at pitch 90 5
   of 6 times (HeatKebabSandwich): keep the hand pointing down, turn only its yaw.
4. Table: System1's go-to in GarnishCupcake stopped at the near side or the end of the dining
   counter (2 of 2); drive round its end yourself to the stools' side, square to the edge, the
   plate ~0.6 m ahead (2 eps there). Lay the bun on one half of the plate, released ~5 cm up
   (PortionHotDogs), leaving the other half for the sausage.
5. Bottle: like the cinnamon in GarnishCupcake: System1 reach, grasp, lift out of the cabinet (6 of
   6 steps there). Look at the gap after each drive leg: narrowed 0.5+ cm, stand it on a counter
   and regrasp at mid-height (held there, 1 ep). Stand it upright on the dining counter a few cm
   outside the plate's rim (GarnishCupcake: 15-17 cm from the centre of a smaller plate, 2 eps),
   on the side away from where the sausage goes.
6. Fridge: System1 reach, grasp, pull for each door (4 of 4 in AddLemonToFish); then square,
   ~0.5 m behind the sausage (0.49-0.55 there, 2 eps).
7. Sausage grasp, if it falls to you: aim at `robot.to_world` on its middle, not its measured top
   (PortionHotDogs: it read 6-9 cm tall, it is ~2.2 cm thick); pitch 45, 30 above ~1.4 m (pitch
   90 under a shelf close above was BLOCKED, PackIdenticalLunches, 7 eps); `robot.gripper('light')`.
   Leave the fridge straight back before any turn: turns there were BLOCKED by a counter or an
   open door (AddLemonToFish, 2 eps).
8. Sausage on bare plate beside the bun, ~3 cm off the centre on the free side (PortionHotDogs).
9. Last release: lift 0.2 m, then pull the hand in or back the base 0.3 m (PortionHotDogs: success
   fired only on that move away); the hand must clear the plate as well as the items.
## Common failures and fixes
- A drive refused as slipping: set the item down on the nearest counter, regrasp deeper; on the
  floor it is lost (AddLemonToFish, 1 ep).
## Typical step costs
- Horizon 4200. Untested; from siblings: a pick or a placement 150-200 and a first trip to the
  stools' side 360-760 (GarnishCupcake), both fridge doors ~450 (AddLemonToFish). Plan: first trip
  ~600, four replayed legs ~300 each, 3 picks + 3 places ~1100, doors ~500: ~3400. Search once.
