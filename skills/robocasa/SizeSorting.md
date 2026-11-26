# SizeSorting

## Judging
- Done when each smaller one sits inside the next larger one, resting in it, roughly centred: with
  two, the smaller in the larger; with three, the middle one in the largest AND the smallest in the
  middle one (not beside it in the largest). The hand must have moved well away from the stack; it
  fired as System1's retract lifted off (2 eps). Where the stack stands does not matter.
- "Stack the cups (or bowls) from largest to smallest": all of one kind, two or three of them, in a
  row on the counter in front of you. Count them in the start pictures before the first move.
- Still running after the last release: one leans on a rim or stands beside the stack, or the hand
  is still near.

## Flow
1. Measure every one (`robot.measure`, all views) and rank by width, then height. Pilot pairs:
   5.8 x 5.7 x 7.8 cm in 6.8 x 6.6 x 11.3, and 5.8 x 5.3 x 7.8 in 7.4 x 6.5 x 8.7 (2 eps). The
   colours may be the same: name them by side ("the smaller green cup on the right").
2. Leave the largest where it is. Two: the smaller into it. Three: the middle one into the largest
   first, then the smallest into the middle one, on top of the stack.
3. System1 did every step in both eps: reach, grasp (a pinch of the wall, one finger inside,
   0.7-1.1 cm closed), lift, carry, lower, release, retract, 19-96 steps each.
4. Before the release, look at the side views: the held one's bottom must be inside the lower
   rim. After it, the rims should sit one inside the other.
5. By hand, if System1 misses: a cup from above, pitch 90, pinching its near wall as System1 did,
   grasp point 0.4-1.6 cm under the rim (where System1 closed, 2 eps); a bowl with
   `robot.rim_pick(target)`, carried level. Its middle over the lower one's middle, lower until its
   bottom is ~1 cm over the lower rim, open, straight up 10 cm (as in StackBowlsCabinet).

## Common failures and fixes
- None in the pilot (two cups each time). Untested there: three things, and bowls; the third
  move goes higher (the stack is taller), so carry it 5-10 cm over the stack's top rim.
- A small one let go high over the rim can bounce out: let go only once it is inside.

## Typical step costs
- Horizon 1500. Successes 389 and 401 (2 eps): one stacking move, seven System1 steps. With three,
  plan ~800.
