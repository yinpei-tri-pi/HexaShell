# SimmeringSauce
## Judging
- Done when the pan stands on the burner the instruction names, its bowl centred there, the tomato and
  the onion both lie in it touching its floor near the middle (not stacked, not on the rim), and that
  same burner is lit, at once. Success fired the moment the knob turned, the hand still on it (2 eps).
- The burner: front/rear + left/center/right, or plain center on some stoves. Count it on the whole
  cooktop; the pan on a neighbour, or a neighbour's knob lit, does not count.
## Flow
1. Priors: pan, tomato and onion on the counter beside the stove (0.45-0.6 m to the right, 2 eps), the
   pan's handle toward the front; the base starts at the stove.
2. Pan (2 eps, System1 but the drives): `robot.drive(left=...)` till the handle is ahead (-0.49 for a
   handle 0.57 m right, 1 ep); `reach for the pan handle`, `grasp the pan handle` (1.7-2.8 cm), `lift
   the pan`; drive sideways with it lifted till the burner is ~0.4 m ahead (0.4-0.65 m, no slip, 2 eps).
3. `carry the pan to the front center burner` put it over the next burner once (1 ep). Check the bowl
   against the burner you counted; shift it: `robot.goto(by=(dx, dy, 0))`, dx, dy = burner minus bowl
   middle (`robot.to_world` on both), angles kept (22 steps, 1 ep). Then lower, release, retract.
4. Vegetables (4 of 4 in, 2 eps): one base spot between counter and pan reached both and the pan (1
   ep); else drive to the far one and back, holding it lifted (1 ep). Second one: `lower the onion into
   the pan beside the tomato`; if it hovers over the first, finish the descent yourself 3-4 cm toward
   the free side, then release.
5. Knob: zoom on the controls (`robot.look('left', crop=..., zoom=4)`): each burner knob shows a small
   diagram, its burner's dot filled (2 eps); oven dials (TEMPERATURE, timer) can sit among them. Knob
   on the top surface: System1 did reach, grasp (3.4 cm) and turn: SUCCESS (1 ep, 146 steps). On a
   front panel its reach went to an oven dial (1 ep; in WarmCroissant 2 of 2 missed): reach yourself.
6. Front knob by hand, TurnOffStove's stance: base 0.38 m behind the knob, 0.37 m to its side, square
   (`robot.drive(to=(-0.186, -0.32))` for a knob at (0.19, 0.04), 1 ep). Pre-pose 10 cm in front at its
   height, pitch 5, yaw 0, roll 0, open; in to its face (`robot.to_world` on it); close (4.6 cm);
   `robot.goto(knob, roll=-25)`: lit at once (1 ep). On is counter-clockwise seen from the robot
   (- roll); at off it does not turn the other way. If roll - is refused: grasp at roll 180, turn to
   120 (SearingMeat). Top knob by hand: pitch 90 onto it, close, + yaw (TurnOffStove step 7, reversed).
## Common failures and fixes
- Base 0.38 m behind the knob but nearly in line with it (0.04 m aside): nothing at knob height
  reachable at any pitch, even from home (~160 steps, 1 ep). 0.33 m sideways fixed it (step 6).
- Onion lowered over the tomato: a `continue to` did not move it aside (1 ep); shift it yourself.
## Typical step costs
- Horizon 3450. Wins at 1520 and 1652 (2 eps): pan 530-540, tomato 380-430, onion 370-405, knob 146
  (System1, top) or 372 (by hand, front). Plan ~1700; keep a front knob under 250.
