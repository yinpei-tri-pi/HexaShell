# AdjustWaterTemperature

## Judging
- Done when the lever stick is tipped the other way fore-aft AND the water still runs, at once.
  Cold: its top tipped AWAY from the robot (1 ep, it counted); hot: tipped TOWARD the robot. Tip
  it clearly past upright, a few cm of the top, not just to upright.
- Variants: the water "is cold ... run the water hot" or the reverse; the stick starts leaning
  a little the other way.
- Water on = the stick leans well over to the robot's RIGHT, near its stop (TurnOnSinkFaucet). It
  starts on, but only just: a small nudge of the top to the left stops the water. Keep it
  pressed right while you tip it fore-aft.
- Still running: the stream (blue column under the spout) gone = the stick came back left (1 ep);
  stream on = not tipped far enough yet.

## Flow
1. Priors: the stick just right of the spout's tube, top 1.02-1.07 m high, 0.73-0.75 m ahead,
   0.14-0.27 m right of the start (2 eps). Do not drive forward. Stick more than 0.20 m right of
   the hand: `robot.drive(left=...)` first so it is ~0.10 m right of it (TurnOnSinkFaucet); at
   0.27 m right the arm ended stretched straight after System1's turn (1 ep).
2. `reach to the sink faucet handle` by System1 (183 steps, 2 eps): fingers around the stick
   (1 ep) or 6.6 cm right of it (1 ep: up 5 cm, over, down onto its upper half, same angles,
   32 steps).
3. `grasp the sink faucet handle` by System1: held 2.1-3.4 cm (2 eps). The stream must still run.
4. `turn the sink faucet handle` by System1 once. Cold: it moved the grip 3 cm away, 2 cm right,
   1 cm down: done in 34 steps (1 ep). Hot: it pulled 3 cm back but rolled the wrist 35 degrees;
   the stick came upright and the water stopped (1 ep).
5. By hand from the grasp, the angles kept: cold `robot.goto(by=(0.03, -0.02, -0.01))`, hot
   `robot.goto(by=(-0.03, -0.02, 0))` (System1's cold move, mirrored for hot: untested); look at
   the stream. Water off while held: `robot.goto(by=(0, -0.02, 0))` presses it back right
   (untested). Not held: TurnOnSinkFaucet's two moves (pitch 0, yaw 20, roll 180, open) put the
   stick in the hand; `robot.gripper('close')` then pushes it right as the left finger closes;
   then the tip (untested).

## Common failures and fixes
- Stretched arm after System1's turn (pitch -4, yaw 68, 0.72 m ahead, 0.29 m right): every
  `goto` and dry run NOT executed; a 3 cm sideways drive while holding made the stick slip out;
  `robot.home()` then cost 161 steps and the budget (1 ep). Never drive holding the stick; from
  a stretch only `robot.home()` moves the arm, so avoid it with step 1's drive.
- Keep the hand's angles fixed while tipping: the wrist roll in System1's hot turn went with the
  water stopping (1 ep).

## Typical step costs
- Horizon 450. Success 296 (1 ep): reach 183, fix 32, grasp 47, turn 34. Failure: reach 183,
  grasp 48, turn 37, home 161, 9 left. Plan ~300; keep ~120 for one by-hand tip.
