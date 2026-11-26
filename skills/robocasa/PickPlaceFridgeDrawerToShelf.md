# PickPlaceFridgeDrawerToShelf
## Judging
- Done when the fruit or vegetable rests on a shelf inside the fridge's main part, all of it on the
  shelf (not a door bin, not the freezer, not back in the drawer), let go, and the hand backed off;
  it fired on the release or the start of the retract (2 eps).
- Take the shelf right above the drawer (2 eps): the nearest; a high top shelf is hard to reach and
  may not count. Leave the other item on the shelves where it is.
- The doors start wide open and the drawer most of the way out: no door or drawer work (2 eps).
## Flow
1. Priors: the item in the front half of the drawer, ~0.4-0.45 m ahead, within ~0.1 m of the
   base's line, the drawer floor ~0.75-0.8 m up (2 eps). The base never moved (2 eps).
2. System1 did every step at once in both episodes: reach down (pitch 84-90), grasp, `lift <item>
   out of the drawer` (to ~1.1 m, drawn back to ~0.37 m ahead), carry to the shelf, lower (the hand
   goes 12-13 cm farther in), release, retract. Before the release, look: the item low over the
   shelf, well inside its front edge.
3. By hand, if System1 fails (untested here): from above, pitch 90, `yaw=thing.grip_yaw`, down to
   `on_z` for a thin item, half its height for a round one, `robot.gripper('light')`; lift clear of
   the drawer's front; carry in at System1's angles and poses below; lower till "short of target";
   open; back straight out.
## Verified parameters
- Held: lemon wedge 1.3-1.5 cm, peach 6.5-6.6 cm (2 eps). Released at pitch 50-69 with the grasp
  point 0.62-0.71 m ahead at 1.05-1.11 m (2 eps).
## Common failures and fixes
- None in the pilot. A thin wedge can read "closed fully" while held: look before calling a miss.
- Keep the hand and the base clear of the open doors: in PackIdenticalLunches a door pushed shut
  cost hundreds of steps. `robot.home()` only with the hand out of the fridge.
## Typical step costs
- Horizon 600. 281-287 steps (2 eps): reach 80-95, grasp 33-43, lift 46-61, carry 28-38, lower
  32-38, release 27-39, retract 8.
