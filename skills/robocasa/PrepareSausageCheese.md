# PrepareSausageCheese
## Judging
- Done when the sausage and the cheese both lie on the cutting board itself, on bare board beside
  the bread that is already on it (resting on the bread or the knife fails), away from the board's
  ends, and the hand is lifted well away from both, at once. The bread, the knife and the doors do
  not matter; leave them as they are.
- One wording. No pilot episode ran: all below comes from the task's set-up and from siblings.
## Flow
1. Priors: you face the fridge, doors shut. The two items sit at the front of its two highest
   shelves near the middle, one each, which one on top varies. The board with a baguette on it and a
   knife beside it lies at the front of some counter, perhaps across the kitchen.
2. Doors: System1 reach, grasp, pull for each door of a pair (4 of 4 opened in AddLemonToFish, 2
   eps); the items sit by the seam, so open both. Then measure both items (`.on_z`, `.top`) before
   choosing the order; neither door is closed again.
3. Stand square, ~0.5 m behind the item (0.49-0.55 m behind the wedge in AddLemonToFish, 2 eps).
   System1 reach, grasp, lift; its lift draws the hand out of the fridge (AddLemonToFish, 2 eps).
4. Grasp by hand where System1 misses (PackIdenticalLunches): pitch 45, 30 above ~1.4 m, the base
   0.58 m behind the grasp point (0.55 above 1.42 m); pitch 90 under a shelf close above was
   BLOCKED (7 eps); items held at pitch 15-35 there too. Sausage: aim at `robot.to_world` on its
   middle, it is ~2.2 cm thick though measured taller (PortionHotDogs); close with
   `robot.gripper('light')`. Cheese: grasp it deep, 2+ cm under its top (meat in
   SetUpCuttingStation: deep held 3 of 3, shallow slid 3 of 5).
5. Leave straight back, then turn: by the fridge, turns were BLOCKED by a counter or an open door
   (AddLemonToFish, 2 eps). Pass an open door with the base well outside its end: crossing just
   past it pushed it shut (MakeIceLemonade, 1 ep).
6. The board: a flat wooden rectangle with the baguette lying on it (`robot.measure(('left', (x,
   y)))` on its bare part, as in SetUpCuttingStation). Record `robot.state().base` at each stop on
   the way, and stand square to its counter with the board in easy reach.
7. Place each on a bare part of the board beside the bread, toward the board's middle, not at its
   ends or corners; release 2-4 cm up at pitch 90 (SetUpCuttingStation: let go 2-4 cm up, 22 eps),
   the second clear of the first and of the knife.
8. Back to the fridge for the second item: replay the recorded legs in reverse,
   `robot.drive(to=(x, y), heading=h)`, to the same stance as before.
9. After the last release: up 0.2 m, then pull the hand in or back the base 0.3 m.
## Common failures and fixes
- A drive refused as slipping, or the gap narrowing: set the item down on the nearest counter,
  regrasp deeper; on the floor it is lost (AddLemonToFish, 1 ep).
## Typical step costs
- Horizon 3600. Untested; from siblings: both doors ~450 (AddLemonToFish), an item out of the
  fridge ~150-200 (AddLemonToFish), a placement 150-200 (GarnishCupcake), a trip across a kitchen
  360-760 (GarnishCupcake). Plan: doors 450, 2 x (pick 200 + trip 500 + place 200), return 400:
  ~2650; keep the second item's 900 in hand before the first return.
