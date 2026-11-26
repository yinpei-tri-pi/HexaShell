# PickPlaceStoveToCounter
## Judging
- Done when the food lies in the bowl (or on the plate) the instruction names, near its middle, not
  on the rim or just touching its edge, let go, and the hand well away from it; it fired on the
  retract (2 eps). The pan, the burner and the knobs do not matter.
- "Pick the <food> from the pan and place it in the bowl" / "on the plate": the container on the
  counter beside the stove.
## Flow
1. Priors: the food in a pan on a front burner ~0.35-0.4 m ahead, within 0.2 m of the base's line;
   the bowl on the counter beside the stove, ~0.3-0.36 m ahead and 0.43-0.5 m to the side (left in
   one episode, right in the other). The arm reached both from the start; no drive (2 eps).
2. System1 did every step at once (2 eps): reach (from above, pitch 85-88), grasp, `lift <food> out
   of the pan`, carry to the bowl, lower, release, retract.
3. Look after the carry: the food over the bowl's middle, not its near rim; after the lower, where
   it is: System1 opened during the lower once and the food lay in the bowl (1 ep).
4. By hand, if System1 fails (from PickPlaceCounterToStove): from above with `yaw=thing.grip_yaw`,
   thick food 1.5-2.5 cm below its top, thin food down to its `on_z`; lift 15 cm; carry 12-18 cm
   above the bowl's floor to above its middle; lower till "short of target"; open;
   `robot.goto(by=(0, 0, 0.15))`, then away; BLOCKED there: `robot.home()`.
## Verified parameters
- Garlic held at 6.1-6.2 cm, still 4.6-6.2 cm over the bowl (2 eps).
## Common failures and fixes
- None in the pilot. From PickPlaceCounterToStove: round food grasped 0.5-1 cm below its top
  slipped on the way; a drive with the arm stretched toward a far bowl dropped the food. Keep the
  base still: the arm reached the bowl from the start pose in both episodes.
## Typical step costs
- Horizon 450. 236-242 steps (2 eps): reach 64-76, grasp 39-40, lift 30-32, carry 41-54, lower
  26-31, release 0-29 (the lower let go once), retract 7-9.
