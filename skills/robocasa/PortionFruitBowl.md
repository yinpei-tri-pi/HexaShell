# PortionFruitBowl

## Judging
- Done when each of the two bowls holds exactly TWO of the four fruits, each resting inside the
  bowl itself (not on the rim, not on the counter), and the hand is well away from all four, at
  once. Which fruit goes where does not matter. It fired during the retract after the fourth
  release (2 eps).
- Still running: 1 and 3 in the bowls, a fruit on a rim or rolled out, or the hand still near.

## Flow
1. Priors: you face the dining counter, the plate with four fruits 0.55-0.65 m ahead and 0.25-0.3 m
   to one side. One bowl is ~0.35 m from the plate, the other 0.8-1 m from it along the counter,
   on either side (2 eps). Bowls 20-23 cm wide, rims ~10 cm above the counter. In turn 1 measure
   the plate and both bowls (`robot.to_world` on each middle) and write them down.
2. Stand opposite the plate: a sidestep `robot.drive(to=(0, y), heading=0)` (24 steps, 1 ep). From
   there the near bowl was reachable in both eps: fill it first, both fruits.
3. Each fruit: S1 reach, grasp, lift, carry, lower, release. All 8 grasps held (5.5-7.1 cm), all
   8 carries arrived (2 eps). Check the reach: 2 of 8 went to another fruit, once to one already
   in a bowl (2 eps). Fix by hand: `robot.goto` at pitch 90 (yaw its `grip_yaw`, or 0 when round)
   6-10 cm over the measured centre, then down to about its centre height; S1's grasp from there
   held 2 of 2.
4. Far bowl: lift the fruit, then sidestep the base with it held, square in front of the bowl
   (`robot.drive(left=dy)` or `drive(to=(0, y_bowl), heading=0)`: 37-59 steps, 4 drives, none
   dropped, 2 eps); then S1 carry from there. Sidestep back to the plate for the last fruit.
5. Lower: S1's lower stayed high once (it moved 1 cm: finished by hand, a short `goto` in and
   down under the rim) and once let go early; both fruits still landed in (2 eps). Put the second
   fruit beside the first on the bowl's floor, not on top of it.
6. After the fourth release retract well away (S1 `retract the arm from the bowl on the left`).

## Verified parameters
- Sidesteps at heading 0 along the counter, fruit held: 0.54-0.97 m, 37-59 steps (4 drives); a
  pear's gap narrowed 5.3 to 4.9 cm in one but it held (2 eps).

## Common failures and fixes
- No fruit was lost (2 eps). The usual slip is a reach to the wrong fruit: look at the wrist
  picture after every reach, before the grasp; the fix by hand cost 40-56 steps (2 eps).

## Typical step costs
- Horizon 2100; successes at 1299 and 1339 (2 eps). Per fruit 260-380 with its sidesteps (S1
  reach 61-90, grasp 25-41, lift 25-48, carry 31-43, lower 22-63, release 21-42). Plan ~1300.
