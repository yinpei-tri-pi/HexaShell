# SetupBowls

## Judging
- Done when each bowl stands on the dining counter in front of a different stool: in line with
  that stool's middle, near the counter edge the stool faces (not pushed deep in), let go, and the
  hand well away from both. Any two stools; which bowl goes where does not matter.
- One wording; the cabinet starts open. It fired as System1 retracted from the second bowl (1 ep).
- Still running: a bowl between two stools or far in from the edge, both at one stool, hand near.

## Flow
1. Priors (2 eps): both bowls on the open wall cabinet's lowest shelf, ~0.5 m above the counter,
   ~0.6 m ahead, one at each side, 22-23 cm across. The dining counter was behind you, its
   stools on the far side of an island, 5-9 m round by the aisle.
2. Bowl: System1 reach, `grasp the bowl`, `lift the bowl out of the cabinet` (4 of 4, closes
   2.1-3.2 cm). Its reach went to the other bowl once (1 ep): take that one, they are alike here.
3. Out: `robot.drive(forward=-0.45)` straight back before any turn. A turn at the cabinet swung
   the bowl into the open door (gap 1.6 -> 4.3 cm); it slid out on the next drive, onto the
   floor, out of reach: the failure (1 ep).
4. Stools: drive there yourself. System1's `go to the dining counter` and its carry "to the
   dining counter in front of a stool" each reached the island, not the stools' side (2 eps).
   Turn and look; `robot.find('left', 'stool')` found them (score 0.93-0.94 seen square, 0.27-0.40
   at a slant); `robot.to_world` on each seat and on the counter edge in front of it. Round the
   island's end in straight legs (`robot.drive(to=(x, y), heading=h)`), `holding` checked after each.
5. Stand behind the stool, base square to the edge, ~0.5 m back from it (2 eps). System1 `carry
   the bowl to the counter in front of the stool` stopped at the edge; one `continue to` brought
   it over the counter (3 of 3). Then measure: the bowl's centre must be in line with the stool's
   middle (once 30 cm off along the edge: slid over by `goto`, the hand's angles kept, 1 ep). Then
   System1 lower, release, retract. Counted: released with the hand on the near rim ~9 cm inside
   the edge (2 bowls, 1 ep).
6. Back to the cabinet by the same legs, home the arm first (the empty arm hit the fridge on a
   diagonal leg, 1 ep), to the base pose of the first pick. The second bowl to the next stool.

## Verified parameters
- Base behind the stool, ~0.5 m from the edge, heading square to it: carry + continue + lower +
  release + retract took 188-224 steps (2 bowls, 1 ep).
- A rim pinch narrowed 3.0 -> 2.4 cm on the way and `robot.drive` refused once; driving on, it
  held to the stool (1 ep).

## Common failures and fixes
- Bowl lost after a turn next to the open door (above): back out first, turn in open floor.
- Once the base stood off the counter's end, facing along the stools' edge: the carry set the bowl
  30 cm short of the stool (1 ep, never judged). Square to the stool from behind it counted.

## Typical step costs
- Horizon 2700, the tightest of the bowl tasks. Success 1997 (1 ep): pick 233, to the stool
  350, place 224, back 393, pick 182, to the stool 427, place 188. The failure had used 1694 when
  the bowl fell. Plan: the first bowl down by ~850, back at the cabinet by ~1250.
