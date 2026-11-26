# AdjustToasterOvenTemperature

## Judging
- "Increase ...": turn the temperature knob clockwise as the robot sees it; "Decrease ...":
  counterclockwise. The scale's numbers rose clockwise (2 eps). It ends once the knob has turned a
  fair way (a quarter turn is plenty); a nudge of a few degrees does not count.
- Only the temperature knob counts, not the function, doneness or timer knob beside it.

## Flow
1. Priors: the robot faces the oven; the knobs are 0.35-0.45 m ahead of the base, 1.15-1.25 m up,
   no drive needed (2 eps). Four dials in a row (temperature the third from the left) and two
   stacked on the right (temperature the upper) in our 2 eps; other models place them otherwise.
2. Read the labels first (no steps): `robot.look('wrist', crop=..., zoom=4)` on the dials. The
   temperature dial shows Warm and degree numbers, the function dial modes (Broil, Bake), the
   timer minutes or OFF (2 eps). `k = robot.to_world(...)` on its middle.
3. `reach to the toaster oven temperature knob` (System1 once), the words saying which ("..., third
   from the left", "upper"): right in 1 of 2; in the other it stopped 6 cm short at a slant, a
   finger on the front (2 eps). Check the wrist picture: the fingers astride that dial's grip.
4. Fixing the reach: back off, then level and square: `robot.goto(k.xyz, by=(-0.05, 0, 0), pitch=10,
   yaw=0, roll=0, grip='open')`, then in to k. A slanted move straight at it stopped 4.4 cm short;
   pitch 5 was refused, 10 reachable (1 ep).
5. `grasp the toaster oven temperature knob` (System1; held 0.9-4 cm, 2 eps), then `turn the toaster
   oven temperature knob clockwise` (increase) or `... counterclockwise` (decrease), System1 once:
   it ended in 48-87 steps (2 eps).
6. Turned too little, still holding (untested here): c = the dial's centre; `robot.arc(c, 30,
   axis='x')` turns it clockwise, -30 counterclockwise (TurnOnToasterOven, 1 ep); look, repeat.

## Common failures and fixes
- Slanted reach and fix pressing on the front (1 ep, ~80 steps lost): come in level and square.

## Typical step costs
- Horizon 450. 210 and 282 steps (2 eps): labels 0, reach 88-90 (+80 for the fix), grasp 35-64,
  turn 48-87.
