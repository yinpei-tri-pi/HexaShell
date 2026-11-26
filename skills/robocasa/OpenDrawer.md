# OpenDrawer
## Judging
- Done when the drawer meant is pulled out about half its depth or more; it ends during the pull
  (System1's first pull ended it in 21 of 23 successes), no release needed.
- The drawer meant is the top drawer the base was parked right beside, on the side the
  instruction names: its handle 0.2-0.35 m ahead of the base and 0.35-0.75 m to the side (23 of
  23 successes). After System1's reach, check it went to that one, not one nearly ahead of the
  base.
- A drawer that came out half its depth or more and the episode still runs is the wrong drawer:
  do not pull it further. Open the top drawer beside the base on the named side.

## Flow
1. System1: reach, grasp, pull (table), from the start pose: 150-250 steps (20 eps).
2. The pull let go with the drawer partway out (8 eps; the drawer meant in 3): do not give the
   pull to System1 again (it let go again in 6 of 7 retries). Point at the bar where it is now
   (`robot.to_world` on it in a side picture: it came nearer), reach it from 13 cm back along the
   hand with the fingers at 0.6, close in place yourself (System1's re-grasps pushed it back
   in, 5 eps), then pull with the base: `robot.drive(forward=-0.30)`, then `forward=-0.15`. It
   held in 4 of 5 base pulls and ended it on both drawers meant (2 eps).
3. Bar out of reach for that: `robot.drive(to=(bx - 0.27, by - 0.42))` for a drawer on the left,
   `by + 0.42` on the right (bar 0.27 m ahead, 0.42 m to the side, heading kept); dry-run pitch
   10, 20, 30 with roll 90 or -90, yaw 0, and take the first reachable (prior tool).

## Common failures and fixes
- `robot.home()` with the arm out at the drawer: 220 steps (1 ep; 95-143 or BLOCKED, prior
  tool). Use a short `robot.goto(by=(-0.10, 0, 0))` back instead.
- Closed fully on nothing: `robot.gripper(0.6)`, back 13 cm, in again 1.5 cm deeper, close.
  Never nudge the base forward onto the bar (prior tool: 6 of 6 empty or slipped).
- Searching along the counter for the named side (2 eps, 160-250 steps, both the wrong way): the
  drawer meant is right beside the start pose, on one side or the other.

## Typical step costs
- Horizon 750. Successes 152-246 with System1 alone (20 eps), 491-590 after slips (3 eps). A
  wrong drawer and then the right one fits if the switch comes before ~450 (untested).
