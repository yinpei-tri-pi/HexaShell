# SlideOvenRack

## Judging
- "in": done when the named rack is pushed right in, to its stop; it starts fully out. "out":
  pulled right out toward the robot, to its stop; it starts about half out. Part way does not
  count. It ended during the push or pull itself, System1's or yours (pilot 2, A/B 8).
- "top" / "bottom" rack when the oven has two, "the oven rack" when it has one: only that one
  counts. The door starts open, lying low in front; leave it. In one kitchen the door was dark glass
  and the top rack a white tray with a solid front lip: the oven looked shut from the start (A/B 1).
- Still running: the rack is short of its stop.

## Flow
1. Priors: a wall oven just ahead and to one side; the front bar (or lip) of the rack 0.1-0.4 m
   ahead, 0.15-0.6 m aside, 0.55-0.75 m up (pilot 2, A/B 5). Stay at the start pose: 8 of the 10
   successes worked from there (pilot 2, A/B 6); two drove round the open door first (63-67 steps).
2. `reach to the bottom oven rack` (or `top`, or `the oven rack`) by System1: 73-156 steps; when
   it stops high above the bar, one `continue to` (37-57) brings it down.
3. "in": `push the bottom oven rack in` by System1 straight after the reach, no grasp: done in
   19-91 steps, or after one `continue to` of 3-9 (pilot 1, A/B 4).
   - A push that runs far longer than that (204 steps, the hand only 12 cm on, A/B 1) is stuck at
     the arm's reach: no `continue to` (it used the last 127 steps). Push by hand from below:
     closed fingers 2 cm under the front bar on its near side, pitch ~60, then one `robot.goto`
     straight in ~0.3 m at pitch ~35 (finished it, A/B 1). Pushes at bar height slid over it.
4. "out": close the fingers on the rack yourself, then pull.
   - Not System1's grasp: its closes on the bar missed and pushed the rack in (A/B 4 of 4, as in
     SlideToasterOvenRack). Not its pull with an open hand: nothing moved in 131 steps (A/B 1), or
     the rack came part way and stopped (A/B 1).
   - Wire bar: when the reach leaves it between the open fingers at its height,
     `robot.gripper('close')` (held at 4.1 cm, A/B 1); else `to_world` the bar and lower the open
     hand astride it first, keeping the reach's steep pitch.
   - Solid tray lip: pinch it, the hand rolled ~-75 so the pads go above and below it, pitch ~30:
     from ~7 cm in front onto the lip, then close (held at 3.3 cm, A/B 1).
   - Then, holding, `pull the top oven rack out` (the named one) by System1 (done in 46 steps, A/B
     1), or `robot.drive(forward=-0.45)` (done, A/B 1).

## Common failures and fixes
- A hook instead of a close (inner finger behind the bar, then a drive back) took ~170 steps and
  got the rack out on the last step (A/B 1).
- From System1's low reach your own move can stop with the shoulder at its end (pilot 1, A/B 3);
  `robot.drive(forward=0.05)` brought the hand onto the bar (A/B 1).
- `reach to the top oven rack` once ran 247 steps (A/B 1): after that, no System1 retries.

## Typical step costs
- Horizon 450. "in": successes 141-415 (pilot 2, A/B 5), reach-then-push ones 141-203; plan ~200:
  reach ~100, push ~60. "out": 345 and 385 (A/B 2, 80-110 of them on System1's missed grasps);
  plan reach ~150, your close 30-60, pull ~50.
