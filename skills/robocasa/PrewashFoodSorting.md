# PrewashFoodSorting
## Judging
- Done when the two foods from the cabinet (the same kind: "the bananas") rest in ONE bowl and the
  food from the sink rests in the OTHER bowl, at once; either bowl may take either group. Each
  must lie in the bowl itself near its middle: not on the rim, not piled on the other food. It
  fired at the last release (1 ep).
- Still running: a cabinet food missing or in the other bowl; the sink food still in the basin.
## Flow
1. Priors (2 eps): you face an open wall cabinet, the two foods at the front of its shelf, ~1.42 m
   high. The sink and the two bowls (~23 cm) are elsewhere on the counter: behind you across the
   aisle (1 ep), along the counter to the right (1 ep); a bowl on each side of the sink (2 eps).
   The sink food lies in the basin.
2. Plan: both cabinet foods into the bowl nearer the cabinet, the sink food into the other. The
   start pose is the cabinet stance; note the bowl stance's base pose too. Where System1's 'go to'
   ends far off, drive yourself: `robot.drive(to=(0, 0), heading=0)` back to the cabinet, or to the
   noted pose: 61-141 steps a trip (2 eps).
3. Each cabinet food by System1: reach, grasp, lift out: 4 of 4 at the first try (holding 4.8-6.4
   cm, 2 eps). Name it by its place ('the left bell pepper') and check which one the hand is at.
4. First food: System1 `search for the bowls on the counter` turned the base 55-157 degrees until
   a bowl was in view, both in 1 ep (103-150 steps, 2 of 2), still 0.87-1.66 m off. Measure the
   bowls by pointing (`robot.measure(('left', (px, py)))`); the base 0.52-0.54 m in front of the
   chosen one, facing it (driven by hand, 2 eps): System1 carried, lowered, released, retracted.
5. Second food: back at the cabinet, look first: a door had swung back across it; System1 reached
   its handle and pulled it open again (245 steps, 1 ep). Put it in beside the first, not on it.
6. Sink food: base square to the basin, the food ~0.5-0.6 m ahead (2 eps); System1 reach, grasp,
   lift out of the sink: 2 of 2. A thin piece (a lemon wedge, pinched at 0.8 cm): System1's lift
   said it let go, yet it hung in the fingers - look; lifted by hand 0.18 m, carried by a
   sideways drive, lowered into the bowl and let go (1 ep). Drive to the OTHER bowl (48-61 steps).
## Verified parameters
- Holds narrowed 8-12 mm in System1's lift out of the cabinet (3 of 4 foods): the two bananas
  still arrived after drives of ~2.2 m (1 ep); one gap went 4.3 to 3.5 cm on the way.
- Base 0.46-0.54 m in front of a bowl, facing it: System1's lowering and release went in (4
  placements, 2 eps).
## Common failures and fixes
- The episode lost: a bell pepper whose gap had narrowed (5.3 to 4.0 cm) was being set down on the
  counter with one 0.6 m move turning the wrist 24 degrees; it squeezed out at the counter, rolled
  off its front edge to the floor: out of reach (1 ep). Carry such a food straight to the bowl in
  short legs; to regrasp, put it down well back from the counter's edge by a short straight
  descent at the angles it was lifted with (untested).
- Driving with the food held, the arm as System1 left it: 6 of 6 drives held (2 eps).
## Typical step costs
- Horizon 3600. Success 1613 (1 ep): 600-680 per cabinet food with two drives, the wedge 330. The
  failure: first food 476, the second lost at 1035, sink food 500 (1 ep). Plan ~1900.
