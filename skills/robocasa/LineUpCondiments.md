# LineUpCondiments

## Judging
- Done when both condiments from the cabinet stand on the counter right beside the stove (not on the
  cooktop, not by a countertop oven or the sink), close together and lined up, and the hand is well
  away from both, at once. It fires in the retract after the last release.
- "Lined up" counts along one of the kitchen's two wall directions only, and no picture shows which:
  in some kitchens a side-by-side row along the counter front, in others only a column, one right in
  front of the other (4 eps). Either must be almost exactly in line (a row 3 cm skewed failed, 1 ep).
- So: the row first; if the retract after it does not end the episode, make the column. In one
  kitchen neither counted (2 eps, cause not found): try the stove's other side (untested).
- One left lying on its side still counted (1 ep): finish the retract before righting a tipped one.

## Flow
1. Stove in the start pictures: 12 of 13 eps succeeded; searched for with a condiment in the hand,
   only 8 of 17 (most failures dropped it on the way).
2. No burners and knobs in the start pictures: search first, hand empty. Back straight out ~0.5 m (a
   turn in place at the cabinet was BLOCKED 17 of 17 times), turn, look; `robot.to_world` on a clear
   patch within ~10 cm of the stove's side; store a stance square to it, 0.43-0.48 m back; drive back.
3. System1: reach, grasp, lift out.
4. Drive yourself, the arm as System1 left it: straight back ~0.5 m first (the open doors stick out
   at the bottle's height), then one or two legs to the stance; check `holding` after each.
5. System1 carries it over the patch; you lower it straight down until the foot touches (System1's
   lowering stopped high or dropped it, 4 of 4); a refused low pose: 5-10 degrees more pitch, or the
   base 0.1 m back. System1's release and retract; `robot.to_world` on its foot.
6. The second the same way (check System1's reach goes to the one on the shelf), then by hand: over
   a spot beside the first along the counter, about a hand-width apart (closer, the fingers or wrist
   knocked the first over in 14 of 30 eps), lined up with it in depth (the same distance from the
   front edge, measured from both feet); straight down; release, retract.
7. Not ended: grasp the second again from above, on the side away from the first, and set it right
   in front of the first, the same place along the counter within ~2 cm.

## Verified parameters
- System1's shelf holds (3-7 cm) stayed in through the lift 50 of 56 times; by hand, lowered straight
  down at pitch 20-40 until the foot touched, they stood.

## Common failures and fixes
- On the floor it is lost (7 of 10 failures): five fell in your drives (two after brushing an open
  door), three in carries after the gap had narrowed.
- A drive refused because the gap narrowed: set it down at once on the counter nearest the hand
  (short and slow, `speed=0.05`), grasp lower on its body (1 ep); moved ~0.7 m away first, it
  dropped (2 eps).
- Tipped on the counter: grasp across its body from above along its axis, lift, level the wrist so
  the cap rises, set it down (11 eps, 150-500 steps).
- Lying on the shelf: grasp it yourself from above at a slant (pitch ~45), across the body, then
  System1's lift (1 ep); side approaches pushed both deeper, 95 replies in vain (1 ep).

## Typical step costs
- Horizon 3000 steps and 100 replies; successes 900-2800, half under 1500. One from the cabinet
  ~210; a search 150-300, the column ~300, righting a tipped one 150-500.
