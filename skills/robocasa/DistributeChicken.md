# DistributeChicken

## Judging
- Done when each of the two plates on the dining counter holds exactly ONE drumstick, lying on
  the plate near its middle (not on the rim, not on the other one), and the hand is well away
  from both, at once. The pan and knobs do not matter. It fired during the last retract (1 ep).
- A drumstick on the floor is lost: the arm cannot reach that low (1 ep: the episode ended there).

## Flow
1. Priors: you start square in front of the stove, the drumsticks in the pan 0.35-0.75 m ahead; a
   microwave hung low over the pan in 1 ep. The dining counter (an island or a table with stools)
   is 1.7-3 m away, behind you or to the left; each plate sits at its edge in front of a stool, the
   two 0.65-0.7 m apart, on one side (1 ep) or on two sides round a corner (1 ep).
2. Grasp. S1's grasp and lift kept it cleanly 1 of 4 times (2 eps). By hand, held through the lift
   4 of 4 (2 eps): `d = robot.measure(('wrist', (x, y)))` on the thick meaty end; pitch 90, yaw
   `d.grip_yaw`, 9 cm above it, `grip='open'`; straight down to `d.on_z` (the pan floor);
   `robot.gripper('light')`; `robot.goto(by=(0, 0, 0.1))`.
3. Gap 3+ mm under the close after the lift: it is sliding (the one that fell had gone 5.0 to 4.7
   cm; as in PackIdenticalLunches). Set it on the counter beside the stove, open, grasp its thick
   end again from above, lift (held through four drives, 1 ep).
4. Before driving: pull the hand in to ~0.3 m ahead of the base, not higher (a retract that rose
   hit the microwave door, 1 ep). Back straight out from the stove before turning: turns within
   0.3 m of it were BLOCKED twice; 0.37 m out, a leg with a 90-degree turn went through (1 ep).
5. Plates: S1 `go to the plates on the dining counter` brought both into view in 2 runs (93 steps,
   1 ep); in the other ep such a step opened the fingers (the drumstick fell back in the pan).
   Else turn the base 90 degrees at a time, a look after each.
6. Write down each plate's middle (`robot.to_world`). Drive yourself, `robot.drive(to=(x, y),
   heading=h)` legs, ending square to the plate, the base 0.6-0.65 m from its centre (2 placements;
   from 0.74 m S1's carry needed a `continue to`). Reaching over a tucked-in stool was fine.
   `print(robot.state())` after each leg; a gap shrinking leg by leg: set it down and regrasp.
7. Place: `robot.goto` over the plate's centre, grasp point 9-10 cm above the plate top, same
   angles; then S1 `lower the drumstick onto the plate on the right`, `release the drumstick`: 3 of
   3 landed near the middle (2 eps).
8. Back: `robot.drive(to=(0, 0), heading=0)` is the start pose at the pan (72-122 steps, 2 eps).
   The second drumstick the same way, to the empty plate; then retract well away.

## Verified parameters
- Light holds across the meaty end at the pan floor closed on 7.0 and 7.3 cm; the 7.3 one stayed
  6.8-7.3 through 6 drives with turns (1 ep). On a counter, from above at yaw 0: 3.8 cm, steady
  through 4 drives (1 ep).
- A light hold at S1's yaw, 60 degrees off `grip_yaw`, closed on 5.0 cm and fell out in a 1 m drive
  with a 180-degree turn (gap 4.7 to 0.7 cm, 1 ep).

## Common failures and fixes
- S1's lifts swing the hand 17-42 cm back as they rise: 2 of 5 dropped it in the pan, one slid to
  a 2.2 cm pinch on the bone (2 eps). Dropped in the pan: grasp it yourself (step 2).
- A diagonal leg away from the stove kept the base's rear on it (BLOCKED, 1 ep): back out first.

## Typical step costs
- Horizon 2400. 1 ep succeeded at 1495, ~400 of it on drops, blocked turns and a regrasp. Pick
  130-190, to a plate 190-250, place 100-130, back 70-120 (2 eps). Plan ~1100.
