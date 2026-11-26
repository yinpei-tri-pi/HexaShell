# TurnOffMicrowave

## Judging
- Done when STOP has been pressed AND the hand has then backed well away from it. The display and
  the panel light did not change (2 eps): you learn that it took only by backing off. Both pilot
  eps spent 100-150 steps re-pressing a few cm off the panel; it ended only when the hand left it,
  at 227 and 258 of 300 steps.
- Do not press START afterwards: it starts it again. The door and the item inside do not matter.

## Flow
1. Priors: the robot stands before the microwave; STOP (labelled STOP or STOP/CLEAR) was the bottom
   right key of the keypad, 0.25-0.31 m ahead of the base and 1.15-1.17 m up (2 eps). START sits
   beside or above it (TurnOnMicrowave): read the labels in a zoomed picture.
2. `reach to the microwave stop button` (System1 once): closed hand, level, in front of STOP in 1 of
   2; in front of the number keys in the other (2 eps). Check the wrist picture.
3. Your reach: `s = robot.to_world('wrist', (u, v))` on STOP's middle; `robot.goto(s.xyz,
   by=(-0.035, 0, 0), pitch=0, yaw=0, roll=0, grip='close')` (2 eps). The panel is close: 10 cm in
   front, as in TurnOnMicrowave, may be refused here.
4. `press the microwave stop button` (System1 once), or press yourself: `robot.goto(s.xyz, by=(0.015,
   0, 0))`. "Short of target" 1-2.5 cm before that, the base pushed a little, is a touch (2 eps).
5. Right after each press, back off: `robot.goto(by=(-0.20, 0, 0))`; in TurnOnMicrowave success
   fired on the way (10 eps). Only if it is still running then: re-aim on STOP from a wrist
   picture and press again, then back off again.

## Verified parameters
- TurnOnMicrowave (10 eps): closed hand, pitch 0, yaw 0, roll 0, press target 1.5 cm past the
  face, retreat 20-22 cm straight back.

## Common failures and fixes
- Pressing 3.5-4 cm past the face, or at yaw -23: the wrist hit the end of its travel or the base
  was pushed back (2 eps). Press only 1.5 cm past.
- Retreats of 4-7 cm between presses (2 eps) are too short to tell anything: back off 20 cm.

## Typical step costs
- Horizon 300. Plan: System1 reach ~70 (or yours 10-15 after a look), press 20-45, back-off ~15;
  a second press and back-off ~45.
