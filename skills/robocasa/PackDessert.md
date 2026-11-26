# PackDessert
## Judging
- Done when the dessert lies inside the tupperware that holds the cooked food, down on its floor
  beside the food (not perched on the food or the rim), the food still inside, let go, and the hand
  well away from the dessert; it fired on the retract (2 eps).
- Do not tip the tupperware (the food may spill): a finger tipped it once, it settled back (1 ep).
## Flow
1. Priors: the tupperware with the food on the counter ahead, the dessert in front of it or beside
   it. Measure the dessert first: 0.25 m ahead, or 0.89 m ahead on an island beyond stools (1 ep
   each).
2. Within easy reach, System1 did every step at once (a donut, 1 ep): reach, grasp, lift, carry to
   the tupperware, lower beside the food, release, retract: 300 steps.
3. Far across the counter (over ~0.7 m from the base): drive closer first (`go to the cupcake on
   the counter`). Not done there: System1's reach left the arm stretched out, its grasp pinched the
   cupcake's top (0.9 cm), the lift came up empty, and `robot.home()` to bend the arm took 104 steps;
   then stools stopped the drive 0.1 m in (1 ep).
4. Grasp by hand there (1 ep): pitch 60, yaw 10; open 9.5 cm above and 5.5 cm short of the
   dessert's centre, then down to it, the grasp point ~0.6 cm above its `on_z`;
   `robot.gripper('light')`: held at 6.3 cm; `robot.goto(by=(-0.04, 0.015, 0.10))`; then System1
   carried, lowered and released. Approach from the side away from the box.
5. Look before the release: the dessert low over the box floor, in the free part beside the food.
## Verified parameters
- Held: donut 4.4-4.9 cm (System1), cupcake 6.1-6.4 cm ('light', by hand) (2 eps). A grasp point
  0.79 m ahead and 0.23 m aside of the base: dry_run reachable at pitch 40-70, not 80-90 (1 ep).
## Common failures and fixes
- A close far under the dessert's size is a pinch: it fell on the lift (1 ep). Open and grasp
  again lower on its body before lifting.
## Typical step costs
- Horizon 600. Clean 300 steps (1 ep): reach 80, grasp 33, lift 39, carry 43, lower 37, release 35,
  retract 33. With the pinch 531: the recovery ~230 (home 104, drive 16, approach 82, close 17,
  lift 14; 1 ep).
