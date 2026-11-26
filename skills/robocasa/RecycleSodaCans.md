# RecycleSodaCans

## Judging
- Done when all four cans stand on the counter right beside the stove (on a counter, not on the
  cooktop), each next to another can, and the hand away from all four, at once. It ended during
  the retract after the last release (2 eps).
- "Next to the stove" is tight: the whole group must hug the stove's side edge. Cans 9-18 cm
  from that edge counted; a tidy cluster 31-40 cm from it did not (1 ep: ~1550 steps to rebuild
  it). Measure the edge before the first can goes down.
- Cans touching or a can-width apart both counted (2 eps).
- Still running after the fourth release: a can too far from the stove's edge (most likely), a
  can not found, or the hand still close.

## Flow
1. Priors (2 eps): you start at a counter, one can there or nearby; another on a counter 1-3.5 m
   away (by a toaster oven, or on the far side of the stove); two together near the edge of the
   island / dining counter, on its far or stool side, 5-8 m of driving round its end. The stove
   was beside the start counter (1 ep) or ~3 m away (1 ep).
2. Find the stove and as many cans as you can before carrying: look along the counters, back off
   0.4-0.6 m and turn 90 degrees at a time with `robot.look('all')`; `robot.to_world` on each can
   and on the counter seam beside the cooktop at counter height. Pick the side with free counter.
3. Each can: drive yourself to face it, base 0.45-0.65 m from it (2 eps); System1 `reach for
   the first soda can`, `grasp the first soda can`, `lift the first soda can`. Behind stools,
   stand ~0.2 m back from their backs (the stools stopped the base, 1 ep).
4. Drive back yourself in legs of `robot.drive(to=(x, y), heading=h)` (at most 4 m each),
   ending square to the cluster spot, the base 0.4-0.6 m from it (2 eps). Check
   `robot.state().holding` after each leg.
5. Place: System1 `lower the first soda can next to the stove` (`carry ... to the cluster` first
   when the base stands to the side), `release`, `retract the arm`. First can 8-10 cm from the
   stove's edge near the front; the others touching it or a few cm off, a 2x2 block or a row
   along the edge, every can within ~15 cm of it.
6. A can already "near" the stove: measure its distance to the edge before you build on it (the
   failed cluster was built on one 40 cm off); over ~15 cm, move it in first (a short pick and
   place from the same base pose, ~400 steps).

## Verified parameters
- System1's grasps closed on 4.9-6.8 cm and held through every drive, up to 7 legs and ~460 steps
  (7 carries, 2 eps); one narrowed 0.4 cm.
- `robot.drive` BLOCKED 7 times (2 eps), mostly turning or moving diagonally beside a counter or
  stool: move straight out 0.3-0.5 m first, then turn.

## Common failures and fixes
- System1 navigation failed (1 ep, ~190 steps): `go to the stove` stopped by the fridge and its
  `continue to` drove back toward the start; `search for another soda can` turned back to the
  placed can (2 tries). Drive and look yourself.
- System1's reach went to a can of the cluster instead of the lone can beside it (1 ep): lift 7 cm
  and move over the right one by hand (40 steps), then System1's grasp.
- System1's lowers stopped 3-8 cm high 3 of 10 times (2 eps): one `continue to`, or the last
  2-3 cm by hand straight down.

## Typical step costs
- Horizon 6750. 3582 and 4933 (2 eps). Pick ~150-200; each way round an island 280-460; place
  and retract ~150-200: ~900 per far can, ~400 per near one. Plan ~3200 for two near and two
  far cans.
