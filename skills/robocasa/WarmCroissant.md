# WarmCroissant
## Judging
- Done when the croissant lies in the pan near its middle, the burner UNDER THE PAN is on and the hand
  has left the croissant, at once. The instruction names no burner: any other one lit does nothing.
- The pan starts centred on its burner, handle angled to a front corner. Name that burner on the whole
  cooktop (front/rear + left/right, or center) before going to the knobs.
- Still running after a knob turned: the wrong knob, too small a turn, or the hand still near the
  croissant (a front burner's knob sits close under it): open, back the hand straight out ~20 cm, look.
## Flow
1. Priors: the croissant on a plate on the counter beside the stove, ~0.5 m to the side (2 eps); the
   pan on the rear-right or front-right burner (2 eps).
2. Croissant, all System1 (2 of 2): drive sideways till it is ahead (`robot.drive(left=0.49)`, 1 ep);
   `reach to the croissant`, `grasp the croissant` (6.5-6.6 cm), `lift the croissant`; drive back
   toward the pan when it is far (1 ep); carry, lower onto the pan, release, retract (500-550 steps).
3. Which knob: zoom on the panel (`robot.look('left', crop=..., zoom=4)`); each burner knob shows a
   small diagram with its burner's dot filled (2 eps). Left to right: FL, RL, (centre), RR, FR; the
   rear-right was second from the right (1 ep). The oven's display and dials sit among them.
4. System1's knob reach failed 2 of 2 (stopped at the oven display; hovered its whole 400-step budget
   at the panel's edge). Reach yourself, from TurnOffStove's stance (12 eps there, 1 in
   SimmeringSauce): base square, 0.38-0.42 m behind the knob and 0.35-0.38 m to its side; for a knob
   0.2 m ahead and 0.2 m right, `robot.drive(forward=-0.22, left=0.17)`. `dry_run` the pre-pose first.
5. At off the bar stands upright (TurnOffStove). Pre-pose 8-10 cm in front at its height, pitch 0-15,
   yaw 0, roll 0, grip='open'; straight in to its face (`robot.to_world` on it); close. Turn with roll
   only: `robot.goto(knob, roll=-30)`, then -60 (SearingMeat: roll -60 lit it, 14 eps; a move to -25
   lit one, SimmeringSauce). On is counter-clockwise seen from the robot; off is an end stop, the other
   way does not turn. Roll - refused: grasp at roll 180 and turn to 120 (SearingMeat).
6. Also worked (1 ep): pitch 50 from 0.47 m behind and 0.24 m aside, then System1's grasp (2.1 cm) and
   turn: SUCCESS. Top-surface knob: pitch 90 onto it, close, + yaw (TurnOffStove step 7, reversed).
## Common failures and fixes
- 1100 steps and no flame (1 ep): base 0.4-0.69 m behind the knob, under 0.2 m aside; level poses
  NOT reachable, so pitch 45-60 grasps; turns at pitch 45 (`robot.arc(knob, -40, axis='x')`, or roll
  -65) swung the wrist into the panel: BLOCKED 4 times, the grip slipped 3 times. Never arc about x
  for a knob; take step 4's stance, grasp at pitch 0-15 and change only the roll.
- Elbow "fully bent" reaching down to the knob: the base is too close; back to step 4's stance (2 eps).
## Typical step costs
- Horizon 1650. Croissant 500-550 (2 eps). Win at 1004: the knob took 458 after three base moves and a
  home; the loss had 1130 left for the knob and used them all. By hand from the right stance:
  stance 30, pre-pose 60, in and close 30, turns 20-60 (TurnOffStove: 150-210). Keep it under 400.
