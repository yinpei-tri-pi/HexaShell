# CloseDishwasher

## Judging
- Done when the door is pushed right up and shut, flush with the fronts beside it; the episode ends
  by itself then, the hand may stay on it. Racks and what is inside do not matter.
- It starts open, lying low and nearly flat in front, its free edge (control strip, handle under it)
  toward the robot; the base starts beside it (the dishwasher on the left, 2 eps). Still running: the
  door up but a gap at its top.

## Flow
1. Stand in front first (2 eps): `robot.to_world` on both ends of the open door's free edge for its
   middle y_m; `robot.drive(to=(-0.30, y_m), heading=0)` (39-43 steps: 0.30-0.31 m back, 0.48-0.58 m
   sideways).
2. System1 `reach to the dishwasher door handle`: it came with closed fingers to just under the free
   edge by the handle (79-86 steps). Then `push the dishwasher door closed` lifted it up (38-57); one
   ep needed a `continue to` for the last gap (4 steps) (2 eps).
3. By hand, only if that fails (untested here), as in CloseToasterOvenDoor: closed fingers UNDER the
   free edge, never gripping it; hinge = `robot.to_world` on the door's bottom edge at the front;
   `robot.push_arc(hinge, 85, axis='y')` (+ raises a door that opens toward the base). Door up but
   ajar: closed hand on its outer face near the top, `robot.goto(by=(0.04, 0, 0))` legs, a look after
   each. Or the base, as in LoadDishwasher (the door open flat there too): base facing its middle,
   cells of `for i in range(4): print(robot.drive(forward=0.3))`, each BLOCKED after a few cm, shut
   it after 2-15 drives (4 eps there).

## Common failures and fixes
- None in the pilot. From LoadDishwasher: backing off from a part-shut door let it fall open again
  (2 eps there): keep pressing until the episode ends.

## Typical step costs
- Horizon 300: little room. Done at 167-179 (2 eps): measuring 0, drive ~40, reach ~80, push 40-60.
  No surveys, no `robot.home()`.
