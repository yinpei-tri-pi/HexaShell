# OpenElectricKettleLid

## Judging
- Done when the lid has swung fully open. A short press on the lid's release button does it: the
  lid then rises by itself and the episode ends within a few steps; the hand may stay where it is
  (2 eps).
- The release button is not the power switch low on the handle side (that turns the kettle on).
- Still shut a few steps after a press: the press missed the button.

## Flow
1. Priors: a small round button on top of the handle, where the handle meets the lid, ~0.3-0.35 m
   ahead of the base and 1.12-1.16 m up; no drive needed (2 eps).
2. `reach to the kettle button` (System1 once, 71-76 steps): the open hand ended over the handle,
   pitch 70-72, the button by a fingertip or between the fingers (2 eps). Check the wrist picture.
3. `press the kettle button` (System1 once): the lid opened in 16 steps in 1 of 2. In the other it
   pressed with the fingers open, one each side of the button, and nothing moved (2 eps).
4. Press by hand (1 ep, 42 steps): `b = robot.to_world('wrist', (u, v))` on the button's middle;
   `robot.goto(by=(0, 0, 0.03))` to clear the handle; `robot.goto(b.xyz, by=(0, 0, 0.03),
   grip='close')`; a wrist look: the button under the middle of the closed fingers;
   `robot.gripper('close')`; `robot.goto(b.xyz, by=(0, 0, -0.014), speed=0.07)`: it opened on the
   way down.

## Verified parameters
- Closed hand at System1's angles (pitch 70, yaw 38), centred over the button, straight down to
  1.4 cm below the measured point (1 ep).

## Common failures and fixes
- An open-handed press straddled the button (1 ep): close the fingers first, then press.

## Typical step costs
- Horizon 300. 92 steps with System1 alone, 159 with the press by hand (2 eps).
