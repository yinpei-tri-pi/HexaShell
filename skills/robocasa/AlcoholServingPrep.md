# AlcoholServingPrep

## Judging
- Done when the drink (bottle) and the cup or mug both stand on the dining counter, let go, and
  the hand is well away from both. Anywhere on that counter counts; the cabinet doors may stay
  open. It fired as System1 retracted from the second one (2 eps).
- The dining counter is the one with stools and the decoration the instruction names (jar,
  candle ...). A raised dining strip next to a lower worktop: set them on the strip, beside the
  decoration (1 ep). The words vary (liquor, wine, beer; cup, mug): name each by its look.
- Still running: one is in the cabinet or the hand, on another counter, or the hand is beside it.

## Flow
1. Priors: you start square to a closed upper double-door cabinet, handles ~1.55 m up; the bottle
   stands on the left part of its shelf, the cup or mug on the right (2 eps). The dining counter
   was not in the start pictures: behind you across the aisle (1 ep), ~3 m down it (1 ep).
2. Doors, System1: `reach to the left cabinet door handle`, `grasp ...`, `pull ... open`. The
   first door pulled let go with the door barely moved (2 of 2); `... again` left it partway
   (2 eps). The second door opened with one pull and at most one `continue to` (2 eps).
3. A door left partway, the hand off it: `robot.to_world` on its free edge and its hinge edge.
   - closed hand, level, just inside the free edge on the shelf side, then `robot.goto` toward
     the hinge side (the way the edge swings): BLOCKED, but the door stood wide enough (1 ep);
   - or grip the handle square to the door's face (pitch 0, from 8 cm out), `robot.arc(hinge,
     -35)` (left door; + right), then `robot.drive(turn=-38, about=hinge[:2])` (1 ep).
   Arcs pushing the inner face to the stop: as in OpenCabinet.
4. Each object, System1: `reach to the <bottle> in the cabinet`, `grasp ...`, `lift the <bottle>
   out of the cabinet` (4 of 4 came out). Check the Grip width before the lift.
5. Find the dining counter first: back off 0.3 m, turn 90 degrees at a time, look for stools and
   the decoration. `carry the mug to the dining counter with the jar` drove there itself in two
   calls, for both objects, then a short drive squared it (1 ep); or drive yourself, arm in (1 ep).
6. Base square to the counter, its edge 0.2-0.5 m ahead (2 eps); System1 lowers (one `continue
   to` in 2 of 3), releases, retracts. The second one went ~15 cm beside the first (2 eps).
7. Back for the other one: `go to the open cabinet`, or your own `robot.drive(to=..., heading=...)`
   to where the base stood for the first (105-170 steps, 2 eps). A door may have drifted half
   shut (1 ep): look, push it open again.

## Verified parameters
- Grips that held: wine bottle body 6.9 cm, mug handle 1.4, cup body 7.3 (System1), liquor
  bottle neck 3.4 (by hand, level) (1 ep each).

## Common failures and fixes
- System1 closed on a bottle neck at 0.6 cm, then on nothing (1 ep): open, reach level at the
  neck's depth point (`to_world` on the wrist picture), close by hand.
- A cup's grip narrowed 7.1 -> 5.6 cm over two drives (a third refused), 3.9 on a short carry;
  set down at once, it stood (1 ep). A narrowing grip: set it down, no more drives.
- `push_arc` from beside the free edge swung round without moving the door (2 eps): see step 3.
- `release the <bottle> on the dining counter` used its budget with the fingers still closed (1
  ep): `release the <bottle> again` opened them.

## Typical step costs
- Horizon 4650; successes used 2042 and 2354 (2 eps): doors 800-950 (hand fixes 250-400), each
  object 390-910 (a neck re-grasp ~150, a search ~200), the drive back 105-170. Aim for ~2000.
