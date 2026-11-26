# TurnOnStove

## Judging
- Only the named burner's knob counts: done the moment it is on, a flame or glow on that burner;
  a short turn from off was enough (1 ep). Other knobs and the pan do not matter; the hand may
  stay on the knob.
- Variants: "Turn on the <front left / rear right / front center / ...> burner of the stove."
- All knobs start off, bars upright. On = COUNTER-clockwise seen from the robot (the arrow
  printed by each knob, 2 eps): the hand's roll going down (-).
- Which knob: left to right FL, RL, [FC, RC], RR, FR, counted from the outer ends (TurnOffStove).
  The oven's numbered dials are not burner knobs: a row of 8 had two at its left end (1 ep). The
  square printed above each knob has a dot where its burner is (bottom middle = front centre,
  top right = rear right, 1 ep): read it zoomed in the left or right camera; the wrist camera
  rolls with the hand.
- Still running: no flame on the named burner - turned too little, or the wrong knob.

## Flow
1. Priors: knobs on the range's front, 0.81-0.85 m high, 0.21-0.25 m ahead of the start, 9-12
   cm apart (2 eps). Zoom on the row and to_world the named knob before any move.
2. `reach to the stove <named> knob` by System1 once, 170-216 steps: the right knob (1 ep), the
   knob two over (1 ep). Wrong one: back 6 cm, along the row, in again, same angles (40 steps).
3. `grasp the stove <named> knob` by System1: held the round body, 5.1-5.6 cm (2 eps).
4. `turn on the stove <named> knob counterclockwise` by System1: lit in 24 steps (1 ep); in the
   other its fingers slid down the bar for 100 steps (gap 5.1 to 2.1 cm), the knob hardly turned
   (1 ep). Not lit: no second try, turn it yourself at once.
5. By hand: open, back 5 cm. Grasp point on the knob's axis at the bar's front face (to_world),
   pitch 0-15, yaw 0, roll 0 (across the upright bar), from 6-9 cm out; close;
   `robot.goto(roll=-60)` keeps the position and turns it (SearingMeat, 14 eps). `dry_run=True`
   first; roll 0 or -60 refused: grasp at roll 180, turn to 120 (SearingMeat).
6. Refused both ways, BLOCKED or a joint note: the start stance is too close for your own turns
   (two arcs stalled there, 1 ep). Drive back and away sideways until the knob is ~0.4 m ahead
   and ~0.35 m aside: `robot.drive(forward=-0.22, left=0.17)` for one 0.2 m ahead, 0.2 m right
   (TurnOffStove, 12 eps); redo step 5.

## Common failures and fixes
- `robot.arc` about a centre off the grasp point swung the hand sideways: BLOCKED, the gap
  narrowing (1 ep). Keep the grasp point on the axis and change only the roll.

## Typical step costs
- Horizon 450. Success 228: reach 170, grasp 34, turn 24 (1 ep). Failure 444: reach 216, fix 40,
  grasp 27, System1 turn 100, arcs 61 (1 ep). Step 5 from System1's pose ~100 (untested), step
  6 150-210 in all (TurnOffStove): after System1's reach there is room for one of them.
