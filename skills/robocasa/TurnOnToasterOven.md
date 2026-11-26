# TurnOnToasterOven

## Judging
- Done when the timer knob is turned clockwise (as the robot sees it) off OFF, a fair way onto its
  minutes; the episode ends then (2 eps). Only the timer counts, not the temperature, function or
  doneness knob.

## Flow
1. Priors: the knobs are on the right of the oven's front, 0.35-0.43 m ahead of the base and
   1.0-1.18 m up; no drive needed (2 eps). The timer was the bottom of three stacked and the lower
   of two (2 eps); on other models it can sit higher or in a row on top: read the labels.
2. Labels first (no steps): `robot.look('right', crop=..., zoom=5)` or a zoomed wrist picture. The
   timer shows minutes (15 ... 45) or "ON / OVEN TIMER", its pointer at OFF; the others show
   degrees or modes (2 eps). `k = robot.to_world(...)` on its middle.
3. Reach yourself: System1 went to the function knob in 1 of 2 and stopped 2.4 cm short in the
   other (2 eps). Open hand, level and square: `robot.goto(k.xyz, by=(-0.045, 0, 0), pitch=2, yaw=0,
   roll=0, grip='open')`, then `robot.goto(k.xyz)` (1 ep, 29 steps). `dry_run=True` first; if
   refused, pitch 10.
4. `grasp the toaster oven timer knob` (System1 once; held 2.4-4.2 cm, 2 eps), then `turn on the
   toaster oven timer knob clockwise` (System1 once): ended in 31 steps in 1 of 2. In the other the
   wrist turned ~50 degrees but the knob slipped in the fingers (gap 2.4 -> 1.1 cm); the episode went on.
5. Finish the turn yourself, fingers still on it: c = k moved ~5 mm into the oven;
   `robot.arc(c, 45, axis='x')` (+ = clockwise as the robot sees it): it ended (1 ep). Not ended:
   look at the pointer, regrasp level as in 3, turn again.

## Common failures and fixes
- A fix at System1's slanted angles (pitch 34, yaw 30) stopped 3 cm short, the hand pressing the
  panel and pushing the base (1 ep, ~60 steps): come in level and square instead.

## Typical step costs
- Horizon 450. 228 and 332 steps (2 eps), most of it in System1's reach (74-176) and its fixes.
  With your own reach: labels 0, reach ~30, grasp 33-48, turn 31-62, hand turn 17.
