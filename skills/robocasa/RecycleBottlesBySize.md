# RecycleBottlesBySize

## Judging
- Done when, at once: the small bottle from the dining counter is down inside the sink's basin
  with the small one already there; the large one stands on the sink's counter close beside the
  other large bottle, neither in the basin; the hand well away from all four. It ends during the
  last retract.
- A small bottle that slipped out over the basin and fell in counted (3 eps).
- All 6 failures of 30 were a bottle on the floor, below the arm's reach; none ran out of steps.

## Flow
1. You start at the dining counter, both bottles about an arm's length ahead; the large one is
   clearly the taller. The sink is 2-4 m away, often round the end of the island.
2. Pick by System1 (reach, grasp, lift). Judge the close against the bottle's body, not a fixed
   number: System1 often closes on the neck, which slips on the crossing. Small bottle closed at
   about 3 cm or less: open in place and regrasp lower yourself before the lift. Of 5 such holds
   carried as they were, 2 fell to the floor during System1's search and 1 had to be set down;
   the 3 regrasped wider first all held.
3. The crossing: System1's `search for ...` and `go to ...` drive it, holding (all 30 eps, round
   the island too). Read `state()` after each. Gap down 0.5 cm or more from the close: no more
   driving on that hold. Spot beside the other bottle in reach: place it now; else lower it
   straight down onto the nearest counter in reach with your own `goto`, open, regrasp lower,
   lift, go on (7 of 7 such set-downs succeeded). Not by System1's carry: it let go at the
   counter's front edge and the bottle fell to the floor (1 ep).
4. When System1's go-to stalls short or drives at the island instead of round it (4 eps), drive
   yourself, one `robot.drive(to=(x, y), heading=h)` leg per cell, and read `holding` and the
   gap after each: stop when it changed. One that went round the island this way kept its hold;
   one that drove a second leg on `reached` alone, after backing off the dining counter had
   turned the bottle in the fingers, dropped it (1 ep each).
5. Large: System1's carry often ends at the front edge of the sink's counter or in front of the
   other bottle (7 eps). Before the lower it must be at the other bottle's side, as far in from
   the front edge as it; if not, shift it in yourself (a short `goto` or base move, 2 eps). Two
   set down at the front edge were on the floor after the release and retract (2 eps).
6. Small: back for it the same way; at the sink System1 carries it over the basin, lowers,
   releases and retracts.

## Verified parameters
- Regrasp, bottle standing on a counter: open in place, move the hand 4-6 cm down onto the
  label, flatter (pitch 25-35) so the palm passes beside the cap, close: a wide close that held
  through the rest (4 eps). Straight down at a steep pitch the palm met the cap: the close
  stayed on the neck (2 eps) or the bottle tipped over (1 ep).
- Lying on a counter: from above across the body at mid-length, pitch 90, down to half its
  thickness; held through later drives (3 eps).

## Typical step costs
- Horizon 3750; successes used 1700-3600 (median ~2100). A crossing by System1 ~150-300, a
  set-down and regrasp ~60-120. A search that wanders off uses its whole budget (1 ep, twice):
  after one, steer it yourself.
