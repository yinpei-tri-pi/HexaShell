# PickPlaceMicrowaveToCounter

## Judging
- Done when the food rests on the plate (or dish) on the counter that the instruction names, its
  middle well inside the rim, the fingers open and the hand well away. It fired in the retract
  after the release (2 eps). The microwave's door (open from the start) does not matter.

## Flow
1. Priors: the base starts square in front of the open microwave; the food sits on a dish inside
   (grasped ~1.2 m up, 2 eps). The plate is on a counter near the microwave, at its front edge,
   and was out of the start pictures: ~1 m to the right, by a toaster oven (2 eps, one kitchen).
2. System1: reach, grasp, `lift the X out of the microwave`, all first tries (2 eps); the lift
   draws it out to over the base.
3. Finding the plate is where the steps go. Look at the start pictures first. Not there: one System1
   `search for the plate on the counter`, then look: it turned right and showed the plate (38 steps,
   1 ep), or turned left and, with a `continue to`, drove ~2 m off, away from it (90 steps, 1 ep).
   No plate in view: turn the base yourself the other way, 45 degrees at a time (`robot.drive(
   turn=-45)` turns right; a look after each), the counters beside the microwave first.
4. Measure the plate by pointing (`p = robot.measure(('left', (x, y))).center`). If `go to the
   plate on the counter` leaves it far or to the side, face it from ~0.5 m yourself, arm drawn in:
   `b = np.array(robot.state().base)`, `v = np.array(p[:2]) - b`, `d = np.linalg.norm(v)`,
   `robot.drive(to=b + v*(d - 0.5)/d, heading=math.degrees(math.atan2(v[1], v[0])))` (2 eps by
   hand; one stopped BLOCKED 5 cm short at the counter, close enough).
5. System1: carry, `lower the X onto the plate on the counter`, release, `retract the arm from the
   plate` (2 eps, all first tries).

## Verified parameters
- Holds: marshmallow 2.3 cm, garlic 6.2 cm, steady through the search, turns and drives (2 eps).

## Common failures and fixes
- The wrong-way search and the turns and drives after it took ~280 steps; it ended with 82 of 750
  left (1 ep). Never repeat a search that turned away from the counters by the microwave.

## Typical step costs
- Horizon 750. Successes 417 and 668 (2 eps): reach 86-88, grasp 47-64, lift 63-80, search 38 (or
  ~280), drive to the plate 18-44, carry 48, lower 32-42, release 29-40, retract 18-22.
