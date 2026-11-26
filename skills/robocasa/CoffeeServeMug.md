# CoffeeServeMug
## Judging
- Done when the mug stands by itself on the counter the machine stands on, all of it off the
  machine's drip tray, the fingers open and the hand well away from the mug, at once.
- Both pilot episodes (0/2) ran out of the 450 steps with the mug already on the counter: one set
  down at step 424, still held; one let go at 442 with the open hand around it, its 12 cm back-off
  refused. Lift clear, then 0.3 m away (in PickPlaceCounterToCabinet 26 cm was not yet enough).
- The steps were lost before that: System1 grasped the thin handle (0.5 and 1.8 cm) and its lifts
  and pull let go of the mug 3 of 3 times (2 eps); re-approaches stopped at joint limits or on the
  holder cost ~130 more (1 ep). Grasp and slide it out yourself.
## Flow
1. Priors: the mug on the tray ~0.45 m ahead, within 0.1 m of the base's line; the tray top ~6 cm
   over the counter; the portafilter's holder (a handle sticking out at you) or a steam wand over
   or beside it (2 eps). Never lift it there: slide it out level first.
2. `m = robot.measure('mug')`; zc = the height of `robot.to_world` on bare counter in front of the
   tray; w = min(m.size[0], m.size[1]).
3. Body grasp, w up to ~7.2 cm (the open gap is ~7.7): `robot.drive(forward=-0.15)`; c = m.center;
   `robot.goto((c[0] - 0.09, c[1], c[2]), pitch=0, yaw=0, roll=0, grip='open')`, then
   `robot.goto(c, speed=0.15)` (dry_run both first); `robot.gripper('close')`: w 7.1 held at 7.0
   cm, the base 0.19 m back (1 ep). At yaw -35 and -38 the arm hit joint limits, at yaw 22 the wrist met
   the holder (1 ep): yaw near 0, hand level.
4. Handle grasp, wider mugs (1 ep, a wide round cup): `robot.to_world` on the middle of the loop's
   side facing you; the open hand there, pointing along the handle into the mug (pitch 25, yaw 41
   for a handle toward your right front); close: held at 1.1 cm.
5. Slide out (`carry the mug to the counter`): body grasp `robot.goto(by=(-0.17, 0, 0.008))` (19
   steps); handle grasp 14 cm back along the handle, 1 cm up (20 steps). Look: its bottom past the
   tray's front edge, upright (2 eps).
6. Lower until its bottom is ~1 cm over zc (by hand 11 steps; System1's `lower the mug to the
   counter` 40; 1 ep each). `robot.gripper('open')` (11 steps).
7. Away: `robot.goto(by=(0, 0, 0.08))`, then `robot.drive(forward=-0.3)` or `robot.home()`. A level
   `robot.goto(by=(-0.12, ...))` that low and close to the base was refused (1 ep).
## Common failures and fixes
- A body grasp aimed 1.6 cm short of the axis closed at 5.1 cm and slipped on the lift (1 ep): aim at
  m.center; a close well under w is a pinch: open, 1-2 cm deeper, close.
- After each slip the mug stayed on the tray (3 of 3): measure it again, then step 3 or 4.
- Part of its bottom still on the tray is not on the counter: slide farther before lowering.
## Typical step costs
- Horizon 450. By hand, approach to open took 80 steps (1 ep). Plan: drive 20, approach 30, close 10,
  slide 20, lower 15, open 11, away 30-100: ~200, room for one redo. Keep ~60 for the open and away.
