# TurnSinkSpout

## Judging
- Done when the spout - the arched tube the water comes from, not the lever stick beside it - is
  swung well over to the side the instruction names, as the robot sees it: "right" = its outlet
  moved to the robot's right. Swing it far, 40 degrees or so, up to its stop; a small swing does
  not count. Success came during the swing, the hand still on it (2 eps).
- Variants: "Turn the sink spout to the left." / "... to the right." (both pilot eps: right).
- The water may be on or off at the start; it does not count: leave the lever alone.

## Flow
1. Priors: the outlet 0.50-0.53 m ahead, 1.09-1.27 m high, over the basin; the upright tube
   0.67-0.69 m ahead; the lever right of the tube (2 eps). No drive needed (2 eps).
2. `reach to the sink spout` by System1: 72-77 steps (2 eps). Check the wrist picture: the arched
   tube between the open fingers near the outlet, the lever clear. Stopped ~5 cm short and above
   once: `robot.to_world('wrist', ...)` on the tube, one `robot.goto` there at the same angles
   (23 steps; 'short of target' by 1 cm was fine, 1 ep).
3. `grasp the sink spout` by System1: 40-42 steps, held 4.2 cm at pitch 32-42 (2 eps).
4. `turn the sink spout to the right` (or `... to the left`) by System1: success after 24-39
   steps; the hand swung 10-13 cm sideways (2 eps).
5. By hand (untested here): held, `robot.arc(tube, 20, axis='z')`, tube = to_world on the upright
   tube at the grip's height; + swings the outlet to the robot's right, - to its left; a look
   after each, 2-3 arcs. RinseSinkBasin: grips from above (pitch 90, yaw across the arch, 3-6 cm
   behind the nozzle) held through 12 arcs; pitch 35-60 grips slipped in 15-20 degree arcs.

## Common failures and fixes
- None in the pilot. A swing that stops early (gap note): look; outlet not yet well over:
  re-grasp from above (step 5) and arc on.

## Typical step costs
- Horizon 300. Successes 138 and 179 (2 eps): reach 72-77 (+23 for the fix), grasp 40-42,
  turn 24-39.
