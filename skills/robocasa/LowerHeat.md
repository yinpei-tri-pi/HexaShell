# LowerHeat

## Judging
- Done the moment the kettle's burner knob is turned from high down to low: CLOCKWISE seen from
  the robot (hand roll +), back TOWARD off, part of the way. Off does not count. The burner
  stays lit; the hand may stay on the knob (2 eps).
- Low is NOT the printed small-flame mark at the far end of the scale: both pilot eps first
  turned the knob counter-clockwise to it (away from off); it did not count and cost 150-250
  steps (2 eps). It counted on the way back, the bar some 70-80 degrees round from off (2 eps).
- The knob: the instruction names none. The kettle sits on the only lit burner (rear right 1 ep,
  rear left 1 ep); its knob is the one bar turned away from upright (off).
- Still running: not turned back far enough, or turned the wrong way.

## Flow
1. Priors: knobs on the range's front, 0.81-0.85 m high, 0.17-0.23 m ahead, 0.21-0.25 m aside of
   the start (2 eps). Both eps worked from the start pose; no drive.
2. `reach to the stove <kettle's> knob` by System1 once (89-150 steps): near it both times, the
   last 2-10 cm by hand at the same angles (9-63 steps, 2 eps).
3. `grasp the stove <kettle's> knob` by System1: held the round body at 5.6-5.8 cm (2 eps).
4. Turn it yourself (System1's turn went the wrong way once, too little once): clockwise legs of
   30 degrees at most, a look after each, until the episode ends. Held as System1 left it:
   `robot.arc(c, 30, axis='x')`, c = the knob's centre on its axis (+ = clockwise from the robot,
   1 ep). Square on: `robot.goto(k, pitch=0, yaw=0, roll=r + 30)`, k the grasp point, r the roll
   now (1 ep). 14-33 steps a leg, 4 legs from the knob's far stop (2 eps). Never one big turn.
5. A leg BLOCKED, 'short of target' with a joint note, or a roll NOT reachable: swap the fingers.
   Open, back 4-5 cm, regrasp at the roll 180 degrees round (dry_run both: roll 34 was not
   reachable where -146 was, 1 ep; 166 went on after a stall at 51, 1 ep); on clockwise.
6. Regrasp on the bar: pre-pose 4-5 cm in front, pitch 0, yaw 0, roll along the bar (TurnOffStove:
   roll -θ), open; straight in onto the bar's front face (to_world it); close. Holds of 1.3-2.1
   cm on the bar turned it every leg; a 5.5 cm hold on the round body slid to 2.7 cm (2 eps).

## Common failures and fixes
- Counter-clockwise toward the printed small flame: BLOCKED at the knob's stop (2 eps). Reverse.
- The wrist picture turns with the hand: read the bar's angle in the left or right camera.
- Letting go to look at the pointer, then regrasping: ~100 steps each time (2 eps). Keep it held
  and keep turning clockwise.

## Typical step costs
- Horizon 750. Successes 514 and 557 (2 eps), ~250 of them on the wrong-way turn. Plan ~300:
  reach 90-150, fix 10-60, grasp 30-45, 3-5 legs of 14-33.
