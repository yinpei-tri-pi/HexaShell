# OpenFridgeDrawer

## Judging
- Done when the fridge drawer (a clear bin low in the fridge compartment, behind the open doors) is
  pulled well out, most of its travel; the episode ends during the pull, no release needed. It starts
  open a crack. Leave the doors and any freezer drawer below them alone.
- Still running: it came out only part way, or the hand slid off it.

## Flow
1. The base starts facing the fridge, the doors wide open (2 eps). The drawer's front wall has a lip
   or a shallow handle recess, its top ~1.0 m up, just under the lowest shelf (2 eps).
2. System1 `reach to the fridge drawer handle` (94-106 steps): it ends open, pointing down at pitch
   70-75 over the front wall's top (2 eps). Then System1 `pull the fridge drawer open` (reach, then
   pull is its trained order). In the pilot a System1 `grasp the fridge drawer handle` came between:
   once it hooked the open fingertips behind the wall (the drawer came 6 cm with them) and the pull
   brought it out, the hand travelling ~0.2 m (1 ep); once its two tries stayed in front of the wall
   or closed on nothing (1 ep). Hand back without the drawer, or a close on nothing: do it yourself
   (3-4), no more System1 tries.
3. Measure the wall: `robot.to_world('right', (u, v))` down one pixel column over the drawer front;
   the depth jumps where the wall's top is (x 0.45-0.48, z ~0.99 there, 1 ep). Pinch its lip
   vertically: open, pitch 30-40, yaw 0, roll -90, 6 cm short of it, then onto it (`dry_run=True`
   first); `robot.gripper('close')`: held at 6.1 cm (1 ep). Pitch 0-25 was refused there, the base
   9 cm behind the start (System1's reach had backed it).
4. Pull with the base, not the arm: `robot.drive(forward=-0.35)`; success came 0.31 m into it (1 ep).
   A System1 pull from a by-hand pinch on the wall's top (pitch 55, 3.1 cm) slipped off, the drawer
   stayed in (1 ep).

## Common failures and fixes
- Straight down at pitch 90 onto the wall's top: BLOCKED 4 cm above the target; the wall was 2-4 cm
  further in than the start pictures said (1 ep): measure again from the wrist camera first.
- The slow ep (434 of 450): two System1 grasps 94 steps, a pitch-90 descent and a rim pinch 111, a
  System1 pull that slipped 37, then the lip pinch and drive 86. Go to step 3 after the first miss.

## Typical step costs
- Horizon 450. Done at 156, all System1 (1 ep); at 434 as above (1 ep). Decide right after the
  reach: hooked, System1 pulls; else pinch and drive.
