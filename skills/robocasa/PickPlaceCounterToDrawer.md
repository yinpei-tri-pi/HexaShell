# PickPlaceCounterToDrawer

## Judging
- Done when the whole tool lies inside the open drawer - no part on the counter, the drawer's
  front or its rim - the fingers open and the hand well away. It fired in the retract after the
  release (2 eps). Leave the drawer as it is; shutting it is not asked.
- Still running: it is held, or one end rests on the counter's edge or sticks up over the front.

## Flow
1. Priors: a top drawer under the counter ahead, open but only partly: the gap between its front
   and the counter's edge was ~20 cm front to back, its floor ~18 cm below the counter top (1 ep).
   The tool (tongs, a foil box, a utensil) lies on the counter above it, in reach: no drive (2 eps).
2. Reach, grasp, lift with System1. Check the Grip: on a foil box (~4-5 cm across, ~20 cm long) it
   closed at 4.7 cm with the hand rolled over, and the box fell out in the lift (1 ep). Regrasp by
   hand: 8-10 cm above its middle, pitch 90, `yaw=thing.grip_yaw` (or +180, whichever turns the
   wrist less), down to ~3 cm below its top, `robot.gripper('close')`: 5.7 cm, held (1 ep).
3. Carry and lower with System1. A long thing goes in with its length along the drawer front
   (left-right): the tongs went in so at once (1 ep); the box held across the gap stopped high,
   and again after `continue to` (1 ep).
4. Then by hand: turn the hand where it is to yaw 90 (at pitch 90 the held length then lies along
   y), `robot.goto((x, y, floor + 0.04), pitch=90, yaw=90, roll=0)`: it went 7 cm down, BLOCKED
   with the box below the counter's edge; let go there (grasp point ~13 cm over the floor), the
   box fell flat inside (1 ep). Then System1 releases and retracts (2 eps).

## Verified parameters
- Held to the release: tongs 3.2 cm (System1), foil box 5.7 cm (by hand) (2 eps).

## Common failures and fixes
- Too long to lie along the gap: `pull the drawer wider open` first, as in OpenDrawer (untested).

## Typical step costs
- Horizon 750. Clean 254 (1 ep): reach 61, grasp 35, lift 45, carry 39, lower 40, release 32.
  The slip and the stuck lower cost ~200 more (462, 1 ep).
