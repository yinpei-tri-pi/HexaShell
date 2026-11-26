# PortionYogurt

## Judging
- Done when each of the two plates holds EXACTLY two yogurt containers, each standing on the plate
  itself near its middle (well inside the rim, not on the other yogurt), and the hand is well away from
  all four, at once. Success fired in the retract after the fourth release (2 eps).
- Three on one plate, or one on the rim, fails. The instruction never changes.

## Flow
1. Priors: both plates at the front edge of the dining counter, 0.6-0.8 m apart along it; the four
   yogurts (round tubs ~5.5 cm across, two colours) along the same edge, two near each plate, to its
   sides or between the plates (2 eps). Ahead: 0.46 m on a low counter (1 ep); 0.67-0.87 m on a
   raised bar with stools under it, where forward drives stopped at 0.03 m (4 times, 1 ep).
2. Measure the plates (`robot.measure('plate')`, 'blue plate': 2 eps) and point at each yogurt
   ('yogurt container' found only some). Any two go on each plate: take the nearest; finish one
   plate, then the other.
3. Base: drive sideways (heading 0) until the yogurt is straight ahead; dry-run the grasp. Down to
   the tub was reachable at pitch 80 from 0.69 m, 70 from 0.72 m, 35 from 0.84 m (1 ep).
4. Per yogurt, System1: reach, grasp, lift, carry to the plate, lower, release, retract. Name the
   side in the carry: `carry the dark yogurt container to the left side of the white plate`.
5. After each reach check in the wrist picture that the hand is at the yogurt you meant: 2 of 8
   reaches went to another one (a nearer one of another colour; a look-alike further along; 2 eps).
6. Second yogurt on a plate: System1's carry ended right above the first one 2 of 4 times. Finish the
   carry yourself, keeping the hand's angles: 7-10 cm over to the plate's free side. System1's
   lowering of a second one drifted and pushed the first 6 cm (1 of 3, 2 eps): watch it, or lower
   straight down yourself (13-24 steps).
7. Between the plates: lift clear, `robot.drive(to=(x, y), heading=0)` with the next yogurt straight
   ahead (24-51 steps per drive).

## Verified parameters
- Releases with the grasp point 3-7 cm from the plate's measured centre, the two ~10 cm apart: all
  counted (2 plates checked, 2 eps).
- Holds: 5.3-7.0 cm across a tub (8 grasps); narrowed to 3.8-5 cm on the way, they still held.

## Common failures and fixes
- Look-alike reach left the arm stretched: a correcting `goto` was refused; `robot.home()` (106
  steps), then `robot.goto((x, y, z + 0.04), pitch=64, yaw=0, roll=0, grip='open')`, (x, y, z) the
  right one's centre; System1's grasp held (1 ep, ~150 steps). From a bent arm: up 8 cm, over, down.
- A square lid turned 35 degrees: the fingers came down on it and stopped 2.3 cm high; up 6 cm, yaw
  35, down again, then System1's grasp held (1 ep).
- A carry narrowed the hold to 1.1 cm (a rim pinch): lowered straight down by hand, it counted (1 ep).

## Typical step costs
- Horizon 2100. Successes at 1441 and 1734 (2 eps, 35-46 replies). A clean yogurt 250-350 (reach
  71-80, grasp 35-56, lift 21-45, carry 28-72, lower 24-64, release 18-73, retract 31-45); a wrong
  reach cost ~150, a second-yogurt correction 55-90. Plan ~1300.
