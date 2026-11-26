# SetBowlsForSoup

## Judging
- Done when each bowl rests on its own plate (one bowl per plate, either way round), well inside
  the plate's rim near its middle, and the hand has moved well away from both bowls. Doors and
  order do not matter. It fired as System1 retracted from the second bowl (2 eps).
- One wording. The bowls start in a closed two-door wall cabinet in front of you; the two plates
  lie on the dining counter, each in front of a stool, across the room.
- Still running after the second release: a bowl on a rim or half off, a plate pushed, hand near.

## Flow
1. Priors (2 eps): both bowls on the cabinet's lowest shelf, ~0.5 m above the counter and ~0.6 m
   ahead, one behind each door, 20-23 cm across. The plates were behind you (seen after backing
   out and turning to heading 145-165), on the stools' side of an island: 3-4 m off, 5-8 m round.
2. Doors: System1 reach, grasp, pull for each door (3 of 4 pulls opened wide). The right one
   stalled half open once, and its `continue to` swung the LEFT door further: look which moved.
   Grip arcs of 32-38 degrees on 1.0 cm closes slipped off the bar twice (1 ep). What opened it:
   with the left door open, the hand in through that opening at handle height, turned to yaw -45,
   then -65, so the fingertips pass behind the right door's free edge; then pulled round its
   hinge in two `goto` legs ending at yaw +20 (1 ep, ~240 steps). Else OpenCabinet's arcs of 20-25.
3. Bowl: System1 reach (one `continue to` in 2 of 4), grasp, `lift the bowl out of the cabinet`
   (it ends near the base). Read the gap: a 0.9 cm rim pinch slipped out on the lift (1 ep);
   1.4-3.7 cm held (3 picks). Shallow, or the reach stuck at the opening: `robot.rim_pick(bowl,
   dry_run=True)` for the pinch point; from ~13 cm in front of it at its height go straight in at
   pitch 45, roll 90, and close (2.9 cm, held; a pre-pose 6 cm above it was BLOCKED by the shelf
   above, 1 ep). The same grasp as GatherTableware's bowl.
4. Out: `robot.drive(forward=-0.45)` straight back first, then turn: a turn at the cabinet was
   BLOCKED (1 ep), a sideways drive there hit the bowl on the open door (gap 2.4 -> 4.5 cm, 1 ep).
5. Plates, by your own drives (System1's went to the wrong side of the island in SetupBowls, 2
   eps): turn and look; `robot.find('left', 'plate')`, `robot.to_world` on the plates and the
   island's ends. Go round the island's end in straight legs, `robot.drive(to=(x, y),
   heading=h)`, the bowl clear of walls and panels at corners (a turn at one pressed it, 1 ep).
6. Stop behind the stools, square to an empty plate, its centre 0.5-0.66 m ahead (4 placements,
   2 eps). System1 carry, lower, release, retract did all four. Before the release the bowl must
   be over the plate's middle.
7. Back to the cabinet by the same legs; stop where the first pick worked (`robot.drive(to=...)`
   to that base pose), the second bowl ~0.6 m ahead. Same steps, onto the other plate.

## Verified parameters
- A rim pinch narrowed in drives (2.8 -> 2.2, 2.7 -> 1.8 cm) and `robot.drive` refused once; drive
  again and it carried as it was: all held to the plate (3 carries; SetupBowls 1 more).
- A dropped bowl is lost (SetupBowls: it slid out after hitting a door, fell to the floor, 1 ep).

## Typical step costs
- Horizon 5400. Successes 3153 and 3384 (2 eps): doors 630-680 (+240 later for the stuck one),
  each pick 185-400, each way between cabinet and plates 485-580, each placement 165-210. Aim for
  ~3000: room for a failed door or grasp, not for a lost bowl.
