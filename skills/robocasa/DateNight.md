# DateNight

## Judging
- Done when the candle (the decoration) and the named bottle (beer, wine ...) both rest on the
  dining counter (the one with stools or chairs) and the hand has moved well away from both, at
  once. Upright, the spot and the doors (open or shut) do not matter.
- The cabinet is the wall cabinet the base faces at the start, its doors shut: a pair (1 ep) or a
  single door (1 ep). The two things stand at its shelf front, one toward each side.
- Still running: one is still in the cabinet or held, or the hand is still beside it.

## Flow
1. Priors (2 eps): the things stand ~0.55 m ahead, their feet 1.42-1.53 m up, 0.2-0.4 m apart
   sideways; the dining counter is across the aisle 1.8-2 m behind, an island (2 eps).
2. Doors: System1 reach, grasp, pull opened 2 of 3 doors at once. The third (a right door) was let
   go barely open, and `continue to` swung the left door wider instead (1 ep). Finish a short door
   by hand as in OpenCabinet: grip its handle, hinge = its outer edge at handle height
   (`robot.to_world` on the edge), `robot.arc(hinge, 34)` (+ for a right hinge), then 35-40 more;
   when the arm would stretch, `robot.drive(turn=22, about=hinge[:2])` (1 ep: fully open).
3. Leaving a door: open, back the hand off along the door's outward face, then down below the
   cabinet, then home (as in ArrangeBreadBasket): a home after only a 14 cm back-off pushed the door
   half shut (1 ep).
4. Bottle: System1's reach went to the open door and pushed it wider (1 of 2). Then by hand: level
   (pitch 0, yaw 0) 12 cm in front of the body's middle, straight in, and System1's grasp held 4.8
   cm across the body; carried fine (1 ep). A neck hold (2.5 cm) slipped as System1 lifted it out
   and the bottle fell onto the robot's base: ~730 steps to get it back (1 ep). Check the wrist
   picture before the lift; a hold on the neck or cap: open and grasp lower.
5. To the dining counter: System1's `carry the beer to the dining counter` drove the base there
   itself, 2 of 2 in 1 ep (54-101 steps); after your own drive it is a short carry over the top
   (1 ep). Driving yourself: back straight out ~0.4 m before turning (after 0.23-0.26 m, turns and
   diagonal legs next to the side counter were BLOCKED 6 times, 2 eps), then legs round the
   island's end, facing its stool side (2 eps).
6. Lowering: System1 stopped high 3 of 3 times (the hand 16-19 cm above the counter); one
   `continue to` set each down (2 eps). Release and retract: 3 of 3.
7. Back to the cabinet by your own drive to the start pose, 140-165 steps (2 eps). Look at the
   doors: a short-opened door had swung shut again (1 ep).
8. Candle (on a holder): System1 reach was slow but right, 187-306 steps (2 eps); grasp 2.8-4.0 cm,
   lift out, carry, lower (+ one `continue to`), release, retract: 2 of 2; the retract ended both.

## Verified parameters
- Holds: bottle body 4.8 cm (kept), neck 2.5 cm (slipped); candle or its holder 2.8-4.0 cm (2 eps).
- Released by System1 with the grasp point 7-11 cm above the counter top, inside its edge (3 times,
  2 eps).

## Common failures and fixes
- The dropped bottle (1 ep): low reaches over the robot's own base were BLOCKED or refused many
  times before a pitch-145 grasp held 5.2 cm: prevent it (step 4).

## Typical step costs
- Horizon 4800. Successes 1764 and 3033 (2 eps). Clean: doors 240-420, the bottle out ~270, to the
  counter 180-300, each set-down 110-230, back 140-165, the candle out 290-430, its trip 100-240.
  Lost: the dropped bottle ~730, the short door ~380 (1 ep). Plan ~1800.
