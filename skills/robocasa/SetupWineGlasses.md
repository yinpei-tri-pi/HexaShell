# SetupWineGlasses

## Judging
- Done when each wine glass stands on the dining counter next to its own plate (one per plate):
  to the plate's left or right along the counter edge, level with the plate's centre front to back
  (not in front of it or behind it), just off its rim, standing on the counter top, not on the
  plate; and the hand has moved well away from both glasses.
- One wording ("Retrieve the wine glasses from the counter and place one next to each plate").
- Still running: a glass on a plate, in front of or behind one, both at one plate, one fallen.

## Flow
No played episode (the kitchen failed to load); from the task and its siblings.
1. Priors: you start at a counter under a wall cabinet, both glasses near its front edge, one
   straight ahead. Each plate lies on the dining counter in front of a stool; in this family's
   pilots the dining counter was behind the start every time (6 eps), 3-9 m round by the aisle.
2. Glass: System1 `reach for the wine glass on the right`, `grasp the wine glass`, `lift the wine
   glass`. Check it hangs upright and the gap holds after the lift. By hand (untested): from
   above, pitch 90, pinch the rim's near wall, one finger inside, as System1 took cups in
   SizeSorting (0.4-1.6 cm under the rim, 2 eps); carry it upright, no large turn of the hand.
3. Out: `robot.drive(forward=-0.45)` straight back before turning (carried bowls hit open doors
   and panels in turns and sideways drives by fixtures, 3 times in SetBowlsForSoup and SetupBowls;
   one fell).
4. Plates: turn and look; `robot.find('left', 'plate')`, `robot.to_world` on each plate's centre,
   on the counter edge in front of it and on the island's ends. Go round the end in straight legs
   (`robot.drive(to=(x, y), heading=h)`).
5. Target spot: on the line through the plate's centre parallel to the edge, a few cm past its rim,
   on bare counter. Put each glass on the outer side of its plate (or both on the same side), never
   between the plates. Stand behind the stools, square to the edge, the spot ~0.55 m ahead
   (the base poses of the bowl and fruit placements, 0.5-0.66 m, 6 placements).
6. System1 `carry the wine glass to the plate on the right`, then `lower the wine glass next to the
   plate on the right` (its other common wording is "onto the plate": don't use it), `release`,
   `retract`. Before the release, measure the glass and the plate: level with the plate's centre
   front to back, beside it, its foot on the counter. If not, slide it there by `goto(by=...)` with
   the hand's angles kept, the foot just clear of the counter, then lower until `short of target`.
7. Back to the glass counter by the same legs, to the start pose; the second glass to the other plate.

## Common failures and fixes (expected)
- A glass let go above the counter can tip over: lower until it touches, then open, then lift
  straight up 10 cm before any sideways move.
- System1 may set it on the plate (that wording is common in its training): look before the
  release; on the plate, lift it 5 cm and move it beside, then lower again.

## Typical step costs
- Horizon 3150. From the siblings: a pick 150-250, each drive 185-580, each placement 140-225.
  Three drives (glass out, back, second glass out): plan ~2000.
