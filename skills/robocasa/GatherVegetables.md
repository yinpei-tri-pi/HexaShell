# GatherVegetables
## Judging
- Done when both named vegetables rest on the cutting board itself, toward its middle (not on its
  edge, not on top of each other), and the hand is lifted well away from both, at once. Success
  came during the final retract (2 eps).
- The two may be the same kind ("the lime and lime", 1 ep): any two from the sink, one per basin.
## Flow
1. Priors: one vegetable in each basin (or at each end) of the sink; the board flat at the front of
   the counter just left or right of the sink, 0.55-0.7 m to the side of the start pose (2 eps).
2. Board first: `robot.measure('cutting board')` found it by name (1 ep); keep its `.center`.
3. Each vegetable by System1: reach, grasp, lift out of the sink, carry, lower, release, retract;
   all 28 steps done at once but one carry, which needed one `continue to` (2 eps). Start with the
   one nearer the board.
4. Releases 0.55-0.6 m to the side: System1 carried there from the start pose (1 ep). Board centre
   0.69 m aside: drive alongside it after the lift, hand as it is,
   `robot.drive(to=(0, board.center[1]), heading=0)`, 45-52 steps, and back to the sink for the
   second (1 ep); both drives kept the hold.
5. Second vegetable: name the free part of the board (`carry the eggplant to the cutting board
   beside the bell pepper`, `... to the empty front half of the cutting board`, 2 eps); they ended
   8-11 cm apart (2 eps).
## Verified parameters
- Closed on: lime 6.6-6.7 cm, bell pepper 6.4, eggplant 6.0 round its body; all held (2 eps).
## Common failures and fixes
- A carry across the sink ended with the eggplant over the sink's edge (1 ep): `continue to carry
  ...`, never lower there.
## Typical step costs
- Horizon 1350. Successes 734 and 794 (2 eps): a vegetable 314-420 (reach 69-139, grasp 28-47, lift
  37-48, carry 32-103, lower 30-47, release 27-57, retract 45-49), drives 45-52 each.
