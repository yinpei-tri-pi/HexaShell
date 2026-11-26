# SweetSavoryToastSetup

## Judging
- Done when the avocado and the bread both rest on the plate, well inside its rim, the jam stands
  on the counter just outside the plate's rim, BOTH doors of the wall cabinet are shut flush, and
  the hand is well away from the plate, all at once. It fired on the second door's push (2 eps).
- Each food must lie on the plate itself: side by side, not one on the other. The jam: on the
  bare counter a few cm from the rim, not on the plate.
- One variant. Still running at the end: a door not flush, or the jam too far from the plate.

## Flow
1. Priors: the robot faces the plate on the counter under the open double-door cabinet; the
   avocado and the bread lie on the counter beside the plate, in reach (2 eps). The jam (orange
   lid) stands at the front of the bottom shelf, 1.42-1.47 m high, 0.57-0.61 m ahead, something
   red behind or beside it (2 eps). No drive was needed at all (2 eps).
2. Avocado, then bread, then jam, then the doors, all by System1, one step per turn (2 eps).
3. Avocado and bread on the plate's two halves. Name the free half: `carry the bread to the left
   side of the plate` worked (1 ep).
4. Jam: let go only with the grasp point 3-5 cm over the counter (2 eps), beside the rim.
5. Doors: `reach to the left cabinet door`, `push the left cabinet door closed`, then the same for
   the right; each shut flush at once (4 of 4 doors, 2 eps; one with a grasp on the handle first).
   A gap left: one `continue to`, then a level straight push on the face near its free edge, as in
   PrepareToast.

## Verified parameters
- Holds (2 eps): avocado 5.9-7.8 cm, bread 6.6-7.0, jam 6.3-6.6 (from in front, at shelf height).

## Common failures and fixes
- Lowers stop high. The bread's needed a `continue to`, then 5 cm down by hand
  (`robot.goto(by=(-0.025, 0, -0.047))`, 1 ep); the jam's one `continue to` (2 eps), then the last
  few cm by hand in 1. A lower pose refused: `dry_run=True` at pitch 50, 55, 60 (reached, 1 ep).
- System1 judged the bread's release done with the fingers still closed (1 ep): check
  `robot.state().gripper`; `release the bread again` opened them.

## Typical step costs
- Horizon 4050, used 1567 and 1578 (2 eps): avocado 260-340, bread 415-430, jam 480-490, doors
  340-390. Steps are not the limit: look at each placement before the next item.
