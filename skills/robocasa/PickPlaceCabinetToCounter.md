# PickPlaceCabinetToCounter

## Judging
- Done when the object rests by itself on the counter top under that cabinet - the bare top, not
  on the tray, a board, a plate or another object - the fingers open and the hand well away. It
  fired in the retract after the release (2 eps). Upright or lying, and the cabinet doors (open
  from the start, or open shelves), do not matter.
- Still running: it is still held, it lies on something else, or the hand is still beside it.

## Flow
1. Priors: the base faces the wall cabinet; the object stands at the front of a shelf ~1.4-1.5 m
   up, another object at the back of the shelf and one on the counter below (2 eps).
2. Point at it: `robot.measure(('left', (x, y)))`. More than ~0.2 m to the side: drive sideways
   until it is straight ahead (`robot.drive(left=0.28)`, 24 steps, 1 ep); else no drive (1 ep).
3. System1 for every step, all first tries (2 eps): reach, grasp (from the front, pitch 35-43),
   `lift ... out of the cabinet` (the lift draws it out to near the base), carry, lower, release,
   retract. Check the Grip width is near the object's size before the lift.
4. Something on the counter: name a bare spot in the carry and lower ("the counter in front of the
   black tray", 1 ep) and check in a picture that it is down on the top itself before the release.

## Verified parameters
- Holds that lasted to the release: yogurt 6.3 cm, croissant 5.3 cm; the gap shrank 4-6 mm on the
  way, no slip (2 eps). Released with the grasp point 0.95-1.0 m up, just over the counter (2 eps).

## Common failures and fixes
- None in the pilot. A Grip far under the object's width is a pinch on its edge: open and grasp
  again before the lift; a thing dropped from the shelf lands on the counter or the floor (untested).

## Typical step costs
- Horizon 450. Successes 244 and 297 (2 eps): drive 24, reach 41-71, grasp 39, lift 30-38, carry
  55-57, lower 22-30, release 28-31, retract 13-23.
