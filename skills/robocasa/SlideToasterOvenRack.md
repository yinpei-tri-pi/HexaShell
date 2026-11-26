# SlideToasterOvenRack

## Judging
- "out": done when the named rack or tray is pulled right out toward the robot, to its stop; it
  starts about half out. "in": pushed right in, to its stop; it starts fully out. Success came
  during the pull, the hand still on it (1 ep).
- Variants: "rack" (a wire basket with a raised front rail) or "tray" (a flat pan with a low rim,
  1 ep); "top" / "bottom" when there are two. Only the named one counts.
- The door starts open, lying flat on the counter in front of the opening; leave it.
- Still running: short of its stop. Each missed close pushed it deeper (below).

## Flow
1. Priors (2 eps, both "out"): the toaster oven ahead on the counter, ~0.12 m left, its front
   0.44-0.49 m ahead, the rail or rim top 1.06-1.10 m high. Close for the arm: level poses at the
   opening were NOT reachable, pitch 30-45 was (2 eps). A 6 cm drive forward went 1 cm, BLOCKED
   (1 ep).
2. `reach to the toaster oven rack` (or `... top rack`, `... bottom rack`) by System1: 64-74
   steps, the open hand at the front edge (2 eps).
3. "out": `pull the rack out` by System1 (not seen in the pilot). No grasp step: System1's closes
   missed 4 of 4, each pushing it deeper (2 eps).
4. "out" by hand, rack (1 ep): the hand at pitch 35-42, yaw 0-5, its grasp point inside the rack
   2-4 cm behind the front rail and 1-3 cm above its top (where the missed grasps had left it);
   move it back toward the robot - `robot.goto` at pitch 35, roll 90 dragged the rail 7 cm - then,
   still hooked, `robot.drive(forward=-0.24)`: done during the drive (1 ep). An arm pull to
   0.25 m ahead was NOT executed (1 ep): pull with the base.
5. "out", tray (untested): closed fingers, pitch 45, yaw 0, down inside the tray just behind its
   front rim, 1 cm below the rim's top; then `robot.drive(forward=-0.15)`, look, more if short.
6. "in": `push the rack into the toaster oven` by System1 (not seen). By hand (untested): closed,
   pitch 45, yaw 0, fingertips against the front rail or rim from the robot's side; legs of
   `robot.goto(by=(0.05, 0, 0))`, a look after each, until it stops at the back.

## Common failures and fixes
- Tray, 1 ep failed: two System1 closes missed; turning to roll 90 at the opening BLOCKED on the
  panel; level and low-pitch moves were NOT reachable or stopped 5 cm short while the base was
  pushed back 3.5-6.7 cm. Hook it from above (step 5) at the first miss.

## Typical step costs
- Horizon 300. Success 255 (1 ep): reach 64, two missed grasps 112, hooking 69, drive 10.
  Failure 290 (1 ep). Plan ~150: reach ~70, hook 30-60, drive 10-20.
