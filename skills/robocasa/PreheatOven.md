# PreheatOven

## Judging
- Done when the oven's temperature knob is turned clockwise (as the robot sees it) a good way,
  a quarter turn or more onto its degree marks; the episode ends then. The other knob (the timer)
  does not count. If a clear quarter turn clockwise does not end it, read the dial's marks: some
  may run the other way.

## Flow
1. Priors: the oven sits under a microwave or in a tall cabinet, straight ahead; two knobs on the
   panel above its door, about half a metre apart, ~0.28-0.30 m ahead of the base and 0.93-0.98 m
   up (2 eps). The temperature knob was the right one, labelled "TEMPERATURE °F" with degree marks
   (2 eps); on other ovens it may be the left one: read the label in a zoomed picture first.
2. `reach to the oven temperature knob` (System1 once, 121-122 steps): it went to the right knob in
   2 of 2. `grasp the oven temperature knob` (System1; held 4.3-6.2 cm, 2 eps). Check in the wrist
   picture that the fingers are on the knob's grip, not beside it.
3. `turn the oven temperature knob clockwise` (System1 once): ended in 28 steps in 1 of 2; in the
   other the fingers slid off the knob's tab (gap 6.2 -> 0.7 cm) and it stayed short (2 eps).
4. Finish by hand (1 ep, 104 steps): a level pose from the start stance stopped with the elbow fully
   bent: `robot.drive(forward=-0.23)`. Then t = `robot.to_world` on the tab's middle;
   `robot.goto(t.xyz, pitch=0, yaw=0, roll=90, grip='open')` (the fingers above and below the tab);
   `robot.gripper('close')` (held 1.8 cm); `robot.goto(t.xyz, pitch=0, yaw=0, roll=120)`, then
   `roll=155`: the knob followed and it ended.

## Verified parameters
- At pitch 0, yaw 0, a larger roll turned the knob clockwise (1 ep).

## Common failures and fixes
- System1's turn can slip off the tab: after it, check the gap and the pointer; regrasp level as
  in 4 rather than asking System1 again.

## Typical step costs
- Horizon 450. 210 and 311 steps (2 eps): reach 121-122, grasp 40-61, turn 28-45; the hand fix
  (drive, regrasp, two wrist turns) 104.
