# SeasoningSpiceSetup

## Judging
- Done when both named condiments from the cabinet rest on the dining counter (the one with stools or
  chairs) and the hand has moved well away from both, at once. Upright and the doors do not matter.
- The cabinet is the wall cabinet the base faces at the start, doors shut: a pair (1 ep) or a
  single door (1 ep). In 1 ep System1 went to a single door beside the pair the model had named, and
  that was the one with the bottles: trust the cabinet straight ahead.
- Two other things may stand on the dining counter: leave them, set the condiments on bare top.
- Lost: a bottle on the floor (1 ep: the failure).

## Flow
1. Priors (2 eps): the two bottles stand at the shelf front 0.48-0.58 m ahead, feet 1.42-1.47 m up,
   0.15-0.5 m apart, one toward each side. The dining counter was ~2 m behind and to the left (1 ep),
   or ~3.5 m by the aisle round a dividing wall, out of every start picture (1 ep).
2. Doors: System1 reach, grasp, pull opened 3 of 3 doors wide at once (2 eps; 47-239 steps each).
3. Bottle: System1 reach, grasp, lift it out: 4 of 4 came out held. Read the Grip width: 4.6-5.3 cm
   across a bottle carried fine (3 bottles); a 7.2 cm hold (fingers nearly fully open, across a
   mustard's wide side) crept to 6.4 cm over a long search and fell on the last leg (1 ep). A hold
   within ~1 cm of the full opening: set the bottle back on the shelf and grasp across its narrow
   side.
4. To the dining counter: System1's `go to the dining counter` turned the base and, after one
   `continue to`, drove there (1 ep, 127 steps). Searching by hand cost 490 steps (1 ep):
   turns next to the open doors were BLOCKED 4 times. If you search: back straight out ~0.4 m,
   look round in large turns, drive into open floor, and look for stools.
5. At the counter: System1 carry over bare top inside the edge (2 of 3 at once; once it stopped
   25 cm short and a 0.44 m drive closer fixed it), lower (2 of 3 needed one `continue to`),
   release, retract (3 of 3).
6. Back to the cabinet by your own drive: 117 steps in 2 legs (1 ep), 380 round the wall (1 ep).
   System1 then reached, grasped and lifted the second bottle at once (2 eps).

## Verified parameters
- Holds that rode to the counter: ketchup 4.6-4.8 cm, mustard 5.3 cm (2 eps).
- A hold that narrowed 0.5 cm on a drive and was closed again with `robot.gripper('close')` held
  for the rest of the trip (1 ep).

## Common failures and fixes
- The failure: the wide hold above, then a long search with it in hand (1 ep). Let System1's `go to
  the dining counter` find it; searching yourself, carry only a hold well under the full opening,
  or search before taking a bottle out (untested).

## Typical step costs
- Horizon 4200. The success ended at 1472 (1 ep): door 170, bottle out 191-206, trips 127-129,
  set-downs 246-286, back 117. The failure lost 490 on the search and 380 driving back. Plan ~1500.
