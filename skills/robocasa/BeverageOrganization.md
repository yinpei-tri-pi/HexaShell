# BeverageOrganization

## Judging
- Done when every drink that stood on the start counter rests on the dining counter (the one with
  stools or chairs) at once, and the hand has moved well away. Lying on its side there is fine.
- How many: the instruction does not say (2-4; 4 in both pilot eps). Count them in the start
  pictures and look at the start counter again before you call it done.
- A drink on the floor is lost, and with it the episode: all 7 failed episodes (pilot 2, A/B 5)
  ended so, the other drinks placed. Do not spend steps there (pilot 1: ~360); prevent the drop.

## Flow
1. Priors (pilot 2, A/B 5): the drinks stand in a cluster on the counter ahead of the start pose,
   in reach; the dining counter 1-2.5 m away across the aisle, behind or to one side, out of view.
2. Order: the front drink first; a held bottle swinging in a base turn, or a hand coming down
   beside one, tipped a neighbour (pilot, 1 ep each). A tipped drink: from above across its middle,
   pitch 90, `yaw=thing.grip_yaw`, grasp point 1-1.5 cm above the counter: held 4.8-5.0 cm (pilot 2).
3. System1: `reach for the wine bottle` (it ended at a neighbour or above the cap 3 of 7 times,
   pilot: then move the open hand to the body yourself), `grasp the wine bottle`, `lift the wine
   bottle`. The body, not the neck: a neck hold (3.6 cm) fell (pilot 1).
4. Check the hold before the base moves: every A/B drop started here. After the lift,
   `robot.state()` reads "holding (A cm; B cm when it closed)".
   - Steady (within ~0.2 cm) around the body: 21 of 22 such drinks reached the dining counter (A/B);
     the one lost crept from 5.6 to 4.5 cm over System1's search and three quick turns.
   - Shrunk by ~0.4 cm or more in the lift (5.8 -> 5.3, 4.2 -> 3.8, 3.9 -> 3.4 cm): each fell in the
     turns that followed (A/B 3). Far under the drink's width (2.2 cm on a ~6 cm bottle), or at the
     full opening (7.9 cm: never closed on a wide juice bottle): it fell in the lift (A/B 4).
   - Then set it back on the start counter, open, and grasp it yourself around the body:
     `robot.measure` it; open hand from above, pitch ~90, `yaw=thing.grip_yaw`, pads a few cm below
     its top (under a cap or neck ring); `robot.gripper('close')`. Such grasps held 4.8-6.7 cm,
     System1's `lift` after them kept the hold, and all 5 reached the dining counter (A/B).
5. To the dining counter: turn and search yourself, not with System1's `search for the dining
   counter`: it swung the base up to 155 degrees in one go, or wandered off; three drinks with
   weakened holds fell during or just after it (A/B 3 eps). Back straight out 0.3-0.5 m first (a
   turn at the counter was BLOCKED and swung the bottle into the others, pilot 1), then
   `robot.drive(to=(x, y), heading=h)` legs turning at most ~90 degrees each, a look and the hold
   after each. The gap shrinking on the way: set the drink down on the nearest counter and regrasp.
   With the dining counter in view, System1's `go to the dining counter` got there holding 7 of 7
   times (A/B); or drive on yourself. Stop facing it, its near edge 0.25-0.4 m ahead.
6. At the counter, System1: `carry the wine bottle over the dining counter`, `lower the wine bottle
   to the dining counter` (about half need one `continue to`), `release ...`, `retract the arm from
   the wine bottle`. Set each beside the last, inside the edge.
7. Back to the start counter yourself, by the legs reversed (70-170 steps): System1's `go to the
   kitchen counter` left the base where it was 5 of 6 times (A/B).

## Typical step costs
- Horizon 4500. Successes 1259-2273 for 2-3 drinks (A/B 5), 550-800 steps a drink: pick 150-250,
  trip 100-250, set-down 150-250, back 70-170; a regrasp ~60-120. Four drinks: plan ~2800.
