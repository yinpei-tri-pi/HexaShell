# OpenToasterOvenDoor

## Judging
- Done when the door is pulled right down to its open stop, lying about flat toward the robot; half
  open does not count. The episode ends there by itself; the hand may stay on the handle.
- The door is hinged along its bottom edge; the handle is the bar across its top.

## Flow
1. Priors: the oven stands straight ahead; the handle was 0.37-0.45 m ahead of the base and
   1.16-1.22 m up, in reach from the start pose (2 eps).
2. System1 does it: `reach to the toaster oven door handle`, `grasp the toaster oven door handle`,
   `pull the toaster oven door open`, one turn each: opened in 2 of 2; it ended partway through
   the pull (2 eps). Its grasp closed with the fingers upright round the bar (roll 80-86) and held
   4.5-6.7 cm.
3. Pull stopped short, the bar still held: `continue to pull the toaster oven door open` once.
   Still short, by hand (untested): hinge = `robot.to_world` on the door's bottom front edge (a few
   cm above the counter, CloseToasterOvenDoor) at the hand's y; `robot.arc(hinge, -30, axis='y',
   dry_run=True)` must end nearer the base and lower; then arc -30 at a time, a look after each.
4. Grip lost with the door partly open (untested): closed fingers on the inside of its top edge,
   push it on toward the robot and down. Past about half way it drops open by itself: let go
   40-57 degrees above flat it fell, at 60-75 it stayed (CloseToasterOvenDoor, 6 eps).

## Common failures and fixes
- None in the pilot. A grasp that slipped: `grasp the toaster oven door handle again`, then
  `continue to pull ...`; not a new reach from home.

## Typical step costs
- Horizon 450. 143 and 148 steps in three System1 turns (2 eps): reach 55-62, grasp 40-41, pull
  46-47.
