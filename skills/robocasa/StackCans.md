# StackCans

## Judging
- Done when two cans each stand squarely on another can (two stacks of two, any pairing),
  centred on the one below, and the hand well away from all four, at once. It ended as the
  hand retracted from the second stack (1 ep).
- An off-centre top can does not count: centre it to within about a centimetre. 1 ep counted at
  step 1 with the four still side by side; don't rely on that: if it runs, stack.
- Still running: a top can off-centre or leaning, a can knocked over, the hand still near.

## Flow
1. Priors: four cans in a row near the front of the lowest shelf of an open double-door wall
   cabinet, the shelf 1.42-1.47 m up, cans 0.50-0.57 m ahead, 6-23 cm apart, 5-8 cm tall
   (2 eps). All reachable from where the base starts: no drive.
2. Pair neighbours, as System1 was trained: second onto first (from the left), third onto fourth.
   Never carry a can past or beside a standing one: a can carried over its neighbour to a can
   two places away knocked that neighbour over (1 ep, ~165 steps to right it).
3. Measure each can's lid centre first: `robot.to_world` on the lid in 'left' and 'right'.
4. System1: `reach for the second can from the left` (one `continue to`, 1 ep), `grasp the second
   can`, `lift the second can`, `carry the second can to the first can` (one `continue to`, 2 of
   2 carries).
5. Centre by hand: the held can's lid over the lower lid in both views, short `robot.goto` moves
   with pitch and yaw kept. Changing yaw swung the held can 2.5 cm sideways (1 ep): move, don't
   turn.
6. Lower by hand: `robot.goto(by=(0, 0, -0.02), speed=0.1)` until it ends `short of target` (the
   held can's bottom on the lower lid). System1's lowers stalled 1-2 cm high in 4 of 4 tries
   (2 stacks, with their continues, 1 ep).
7. System1 `release the second can`, `retract the arm from the stacked cans`: both stacks stood
   (1 ep). Then the third onto the fourth the same way.

## Verified parameters
- System1's grasps closed on 5.3-5.4 cm at pitch ~28 and held through carry, centring and
  lowering (1 ep). Releases where the move stopped short, 1-2 cm left: settled upright (2 of 2).
- Can tops stood 5-8 cm above the shelf (2 eps): before any sideways move, lift the held can's
  bottom at least 2 cm above the tops of the cans beside its path.

## Common failures and fixes
- A knocked can lying on the shelf: fit its end with `robot.to_world`, pitch 65 from the front
  across its body (pitch 90 there was out of reach), close (5.3 cm), lift 6 cm, then pitch -25
  stood it upright in the fingers; System1 carried it on (1 ep, ~165 steps).
- Hand moves next to a neighbour ended `short of target` 1-3 cm off: look, then a smaller step.

## Typical step costs
- Horizon 1800. 1 and 1060 (2 eps). Per stack: reach (with a continue), grasp, lift ~225;
  carry with a continue ~105; centring 15-80; lower by hand 25-40; release and retract ~85.
  Plan ~500 per stack, ~1000 in all.
