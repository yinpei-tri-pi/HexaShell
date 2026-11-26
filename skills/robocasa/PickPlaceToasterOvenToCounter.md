# PickPlaceToasterOvenToCounter

## Judging
- Done when the bread rests on the plate on the counter, its middle well inside the rim, the
  plate still on the counter, the fingers open and the hand well away. It fired in the retract
  after the release (2 eps). The toaster oven's door and rack (open and pulled out from the start)
  do not matter.
- Still running: still held, on the rim or the counter, or back on the rack after a slip.

## Flow
1. Priors: the base faces the toaster oven; the bread lies at the front of the pulled-out rack
   (top or bottom, as the instruction says), the grasp ~1.05-1.15 m up; the plate is on the counter
   ~0.25 m to the side, near its front edge (right in 2 eps; it may be left). No drive (2 eps).
2. System1: `reach to the bread`, `grasp the bread`. Check the Grip width against the bread's: 1.4
   cm on a piece 4.5 cm across was a pinch on its near edge, and the lift let it fall back onto the
   rack (1 ep). Never lift a pinch.
3. Regrasp by hand from where the hand is (1 ep, 31 steps): `b = robot.measure(('wrist', (x, y)))`
   on the bread, `a = robot.state().angles`; `robot.goto((b.center[0], b.center[1], b.top - 0.02),
   pitch=a[0], yaw=a[1], roll=a[2], grip='open')` (it was ~4 cm deeper in);
   `robot.gripper('close')`: 6.9 cm, held to the plate.
4. System1: `lift the bread out of the toaster oven`, `carry the bread to the plate on the
   counter`, `lower the bread onto the plate on the counter`, `release the bread`, `retract the
   arm from the plate` (2 eps, all first tries).

## Verified parameters
- Holds that lasted: hot dog bun 5.2 cm (System1), bread 6.9 cm (by hand); the gap shrank at most
  7 mm on the way (2 eps). The bun let go with the grasp point ~3 cm over the plate's top (1 ep).

## Common failures and fixes
- The pinch above cost ~70 steps with the regrasp and a second lift (1 ep).

## Typical step costs
- Horizon 450. Successes 276 and 306 (2 eps): reach 64-73, grasp 35-37, lift 31-42, carry 41,
  lower 30-39, release 30, retract 6-14.
