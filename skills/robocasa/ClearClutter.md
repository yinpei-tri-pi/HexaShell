# ClearClutter
## Judging
- Done at the end when every produce item (fruit or vegetable; 2 in our eps) lies on the tray,
  touching it, well in from its rim; nothing else is on the tray; the water is off; and the
  produce was washed before: all of it in the basin at once, nothing else in there, while the
  water ran a moment (`robot.wait` 30 or 60 with the stream on, 2 eps). It fired at the last
  release (2 eps).
- Things that are not produce stand there too (a bottle, a rolling pin, a wrapped snack, a box
  grater: 2 eps). Leave them; one in the basin at the wash or on the tray spoils it.
- Water starts off; on = the lever stick tipped well over to the robot's RIGHT and a blue
  see-through column under the spout.
- Still running: the stream is on, an item is off the tray or on its rim, or one missed the wash
  (redo: all in, on, wait, off).
## Flow
1. Priors (2 eps): the produce and the other things stand at the counter's front edge left or
   right of the sink, 0.4-0.9 m to the side; the tray lay 0.6-0.7 m right of the start. Zoom the
   left and right pictures on both sides and name every produce item first.
2. Each item into the basin: drive until it is in front of the hand (0.3-0.8 m, 2 eps); System1
   reach, grasp, lift; drive back in front of the sink; System1 carry, lower, release, retract (4
   items, 2 eps). A double sink: the larger basin did (1 ep).
3. An item beside a tall thing (an apple behind a bottle, 1 ep): System1's grasp pinched its edge;
   pitch 85-90 descents stopped 2-4 cm above it (5 tries). Pitch 125, yaw 0 (the hand's body away
   from the bottle) reached 2 cm below its top; `robot.gripper('light')` held at 7.2 cm. Then
   lift, carry and release it yourself: System1's lift, carry and lower let go of it (3 of 3).
4. Water on, by hand, from the start pose (TurnOnSinkFaucet's recipe: on in 20 of 20 scripted eps):
   `robot.home()`, `robot.drive(to=(0, 0), heading=0)`. The stick's top (x, y, z): to_world in the
   right AND left camera; two readings 6-9 cm apart: the nearer. Stick more than 0.20 m right or
   0.15 m left of the hand: `robot.drive(left=...)` so that it is 0.10 m right of the hand. pitch=0,
   yaw=20, roll=180, grip='open': `robot.goto((x - 0.096, y - 0.058, z - 0.013), ...)`, then
   `robot.goto((x + 0.017, y - 0.017, z - 0.013), ..., speed=0.08)`; push only if that reached its
   target (from short stops 0 of 5, WashLettuce): `robot.push_arc((x, y + 0.01, z - 0.07), 60,
   axis='x', push=(0.34, -0.94, 0), press=0.05, tilt=0)`; 'jammed', 'angle', 'stalled' stops are
   normal. Stream seen: `robot.wait(30)`.
5. Water off: `robot.goto(by=(-0.06, -0.03, 0))`, `robot.home()`; System1 `reach to the sink faucet
   handle`, then `push the sink faucet handle to turn off the water` (off 2 of 2 in AfterwashSorting
   and AirDryFruit). Still on: to_world the top again (x, y, z); closed hand at the stick's right
   side, `robot.goto((x, y - 0.015, z - 0.008), pitch=17, yaw=81, roll=0, grip='close')`,
   `robot.push_arc((x, y + 0.035, z - 0.06), -35, axis='x', push=(0, 1, 0.15), press=0.03,
   tilt=0)` (1 ep, AfterwashSorting). Here, closed 1.5 cm right of the top at pitch 43, yaw 55,
   roll 15, `robot.goto(by=(0, 0.043, 0.012), speed=0.05)` turned it off (1 ep).
6. Each item to the tray: System1 reach to it in the sink, grasp, lift out; drive in front of the
   tray (0.2-0.95 m, 2 eps); System1 carry, lower, release; the second beside the first (2 eps).
## Verified parameters
- System1's holds of 6.0-7.3 cm held through drives of 0.2-0.95 m (2 eps).
## Common failures and fixes
- Faucet by trial: System1's reach closed on the housing or 5 cm beside the stick (2 of 2), its
  `turn on the sink faucet` left it off (2 of 2); pulls toward the basin only tilt the stick fore
  and aft (1 ep): ~1150 steps for on and off. Use steps 4-5.
## Typical step costs
- Horizon 3300. Successes 2198 and 2958 (2 eps). One item to the sink, drives included, 360-470
  (the apple 840, 1 ep); to the tray 300-450; the faucet on, wash and off 470 (1 ep). Plan ~2200.
