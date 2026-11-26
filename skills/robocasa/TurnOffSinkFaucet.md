# TurnOffSinkFaucet

## Judging
- Done the moment the water stops: the stream (the blue column under the spout) is gone. On, the
  thin lever stick leans over to the robot's RIGHT; moving its top back LEFT a little, toward
  upright, stops it. All the way upright is fine too. The hand may stay at the stick (2 eps).
- Its fore-aft tilt (temperature), the spout and the things in the basin do not count.
- Still running: the stream still shows - the stick was not moved, or was pushed further right.

## Flow
1. Priors: the stick stands just right of the spout's upright tube, its top ~1.0 m high, 0.71-0.74
   m ahead and 0.17-0.20 m right of the start (2 eps); in TurnOnSinkFaucet 0.67-0.85 m ahead,
   0.32 m right to 0.06 m left (20 eps). Do not drive forward.
2. `reach to the sink faucet handle` by System1: 174-192 steps; both times the open fingers ended
   either side of the stick (2 eps). Zoom the wrist picture: the stick between the fingers, not
   the tube. `robot.measure('sink faucet handle')` found a paper-towel holder (1 ep).
3. One more System1 step, `turn off the sink faucet handle`: in the pilot `grasp the sink faucet
   handle` and `push the sink faucet handle off` each stopped the water within 19-22 steps; the
   hand moved under 1 cm left and a few mm up, the fingers still open (2 eps).
4. Still running, the fingers around the stick: `robot.goto(by=(0, 0.02, 0.005), speed=0.05)`,
   then look at the stream (untested). The hand not there: to_world the stick's top in the right
   AND left camera (the nearer is right, TurnOnSinkFaucet); closed hand at pitch 0, yaw 0, 2 cm
   right of the top and 1 cm below it; then the same 2 cm move left (untested).

## Common failures and fixes
- None in the pilot. The tube stands just left of the stick: keep left moves short and slow.

## Typical step costs
- Horizon 300. Successes 196 and 211 (2 eps): reach 174-192, then 19-22. After a failed System1
  step ~100 are left: go straight to step 4, no second System1 try.
