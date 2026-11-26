# ArrangeBreadBowl

## Judging
- Done when both breads (the heated one and the one already in the bowl) are in the bowl, one may lie
  on the other, the bowl rests on the dining counter and the hand is well away from it. The oven door
  may stay open.
- The dining counter is the top the seats stand at (stools or chairs, knee room under its edge), not
  the work side of an island. A kitchen may have two seated tops and only one counts: released with
  the hand away and still running means the wrong top (10, 33: both ran out of steps moving it again).
- A bread or the bowl on the floor is lost (5 of the 10 failures).

## Flow
1. Priors: oven door open, the heated bread on its rack; the bowl, a bread in it, on the same counter
   ~0.5 m to one side; the dining counter 1.5-4 m away, out of view.
2. Rack: System1 reach and pull. Its pull missed the wire, rack unmoved, in 9 of 30 eps. Then one try
   of your own: `wire` = the front wire's point (`robot.to_world`), `robot.goto(wire, by=(-0.07, 0,
   0.07), pitch=45, yaw=0, roll=90, grip='open')`, `robot.goto(wire)`, close, `robot.goto(by=(-0.15,
   0, 0))`, open: ~80 steps (0, 16, 60). If that move stops short (the oven's top pushes the wrist
   flatter: an upper rack) or the close finds nothing, leave the wire and give System1 `reach to the
   bread on the rack`: its reach drew rack and bread out in 4 of 5 eps (23, 28, 49, 55; 120-180
   steps). More wire attempts cost 350-640 steps (13, 18, 23, 28); 13 and 28 ran out of steps.
3. Bread: System1 reach, grasp, lift, carry, lower, release, retract, the base still. Held with the
   fingers nearly fully open it is a wedge: no base drive; System1's carry got it to the bowl 11 of 12.
4. Bowl: System1 reach to the rim, grasp the rim (wrist picture: the wall between the fingers, not a
   bread), lift.
5. System1 `search for the dining counter` (no seats in view: turn yourself, 8 eps) and `go to the
   dining counter`: the right top in 17 of 20 successes. Stopped at the work side of an island (3, 9,
   10, 104): drive round that top's end to the seated side yourself, short legs, looking after each
   (3, 9, 104: 150-260 steps).
6. System1 carry over the counter, lower, release, retract.

## Verified parameters
- Rim pinches closed at 1.1-3.4 cm in the successes; the slips were in that range too.

## Common failures and fixes
- The rim pinch let go 5 times: in System1's lift (18 T30, 55 T46: all to the floor; 47 T12: the
  bowl stayed on the counter), in System1's search turn (80 T15), and at the end of a 2 m drive and a
  94-degree turn, the gap shrunk 2.6 to 2.1 cm over the legs (47 T24). Keep the trip short; read the
  gap after each leg; still shrinking: set the bowl down on the nearest counter and regrasp the rim.
- The bread slipped out in a `continue to carry the bread to the bowl` twice, the gap shrunk in the
  carry before: 0 T13 (5.1 to 4.3 cm, off the counter's edge to the floor), 8 T7 (a wedge, onto the
  counter: ~600 steps to recover, out of steps at the last release). Gap shrinking and the hand short
  of the bowl: finish the carry yourself, one `robot.goto` to just above the bowl (as 8 T41).

## Typical step costs
- Horizon 1350. Successes 730-1290, median ~930 (20 eps): rack and bread reach ~180, bread into the
  bowl ~200, bowl up ~150, to the dining counter 150-250 (to 440 with your own legs), set down ~60.
  6 of the 10 failures ran out of steps (8, 10, 13, 18, 28, 33).
