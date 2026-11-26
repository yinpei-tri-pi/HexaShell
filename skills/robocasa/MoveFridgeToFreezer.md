# MoveFridgeToFreezer

## Judging
- Done when the named meat lies on a freezer SHELF (not a door bin, not a drawer), set well in past
  the shelf's front edge, AND the fridge door and the freezer door are both pushed fully shut, AND
  the other things stay where they were (one on a fridge shelf, one in the freezer). It fired the
  moment the last door seated (2 eps).
- The instruction names the meat (steak in 2 eps). Both doors start wide open; the fridge is side
  by side: the compartment holding the meat is the fridge, the other the freezer (right 1 ep, left
  1 ep).
- Still running: a door looks closed but stands a few cm proud of the frame (2 eps).

## Flow
1. Priors: the meat is on a fridge shelf 1.28-1.36 m up, 0.5-0.6 m ahead (2 eps); System1 reached
   it from the start pose (1 ep) or after backing 0.22 m to see it and driving back (1 ep).
2. System1: reach, grasp (6.8-7.4 cm held, 2 eps), lift, carry to the freezer's upper shelf.
   Check the carry ended on the FREEZER side of the divider: once it went back over the fridge
   shelf (1 ep). Then carry by hand around the divider's front: hand back to 0.2 m ahead of the
   base, across at the same height, then in over the shelf ((0.22,-0.17,1.42) -> (0.22,0.18,1.42)
   -> (0.55,0.18,1.41), 88 steps, held, 1 ep).
3. Lower by System1; before the release, `robot.to_world` on the shelf's front edge: the meat must
   be past it by about half its length. Once it hung at the edge; `continue to lower the steak
   further inside the upper freezer shelf` took it 6 cm in (1 ep). Release, retract (System1).
4. Doors, each pushed on its OUTER face with a closed hand, never by grasping the bar:
   - Back the base ~0.3 m, then slide ~0.35 m toward that door's side, arm in (1 ep:
     `robot.drive(to=(-0.40, -0.315))` for the right door); sliding with the arm out hit a bin (1 ep).
   - System1 `reach to the right freezer door handle`, `push the right freezer door closed`: shut
     in 148 steps (1 ep); the left fridge door the same way (1 ep).
   - By hand (1 ep): closed hand on the outer face above the handle, near the free edge;
     `robot.arc(hinge, 40)`, then `robot.arc(hinge, 36)` for a left-hinged door (hinge = its outer
     edge, a few cm behind the front; right-hinged: negative angles; `dry_run=True` first). The
     waypoint sweep of CloseFridge is the other verified way.
5. Seat both: `robot.to_world` on each closed face and the frame beside it; a face a few cm proud:
   closed hand on it, clear of the handle, `robot.goto(by=(0.08, 0, 0), speed=0.06)` (ended the
   episode, 1 ep). Pushing the second door made the first spring out again (1 ep): check both.

## Verified parameters
- Shut door faces at x 0.26-0.33 in the start frame (2 eps). The freezer's upper shelf 1.33-1.39 m
  up (2 eps), its front edge ~0.45 m ahead of the start (1 ep).

## Common failures and fixes
- System1 grasped the freezer bar, then `push ... closed` with it held: budget spent, the door
  barely moved, the shoulder at its limit (1 ep, 150 steps). Open, back the hand out, push the face.
- `reach to the right fridge door handle` from in front of the other door stopped 45 cm short
  (1 ep): drive the base in front of the door first.

## Typical step costs
- Horizon 1650. Successes 948 and 1299 (2 eps): meat to the freezer 374-431, doors 500-870 (the
  slow one lost ~350 on the grasped-bar push and re-placing the hand).
