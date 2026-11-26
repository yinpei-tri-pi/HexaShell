# DrainVeggies
## Judging
- Done when, after the food has lain in the basin with the water running for a moment, the water
  is OFF again and the food rests inside the pot, near its middle, at once. The pot may stand
  anywhere; the hand need not move away (it fired at the release, 2 eps).
- The food only has to lie in the basin while the stream runs, not under it: carrying it under
  cost ~480 steps and a drop (1 ep); a 100-step wait sufficed (1 ep).
- Water on = the lever stick right of the spout tipped well over to the robot's RIGHT (blue
  stream); off = the stick back upright. Still running: stream on, or the food on the pot's rim.
## Flow
1. Priors (2 eps): base centred on the sink; the pot (two side handles) on the counter 0.66-0.70 m
   to one side (right in both), the food in it.
2. Drive square to the pot, `robot.drive(to=(0, pot_y))` or up to 8 cm nearer the sink (40-45
   steps); System1 reaches, grasps and lifts it by the handle away from the sink (2 eps).
3. `print(robot.state().angles)`: the grasp's angles. Drive back to the sink with it (48-51 steps);
   System1 carries it over the basin and tilts it: one `continue to` each time, `robot.wait(30)`
   once when the food clung (2 eps). Tilt over the basin's open middle: food fallen by a wall or
   the divider took 300-380 steps to grasp (2 eps).
4. Right it yourself: `robot.goto(pitch=..., yaw=..., roll=...)` at the grasp's angles, 39-57
   steps (2 eps); System1's 'turn the pot upright' and a continue left it sideways (1 ep).
5. Set it down upright on bare counter 0.3-0.4 m beside the basin's middle: from there System1
   later carried the food in arm-only (1 ep); farther needed a drive with the food (1 ep). Drive
   sideways with the pot (32-36 steps). System1 lowered it with one continue (1 ep); it tipped it
   twice instead (1 ep): then the grasp's angles and straight down to the grasp height + 1 cm
   yourself. System1 releases and retracts (2 eps).
6. Faucet: base square to the sink, the stick 0.68-0.69 m ahead (2 eps). System1 `reach to the
   sink faucet handle` (183-216 steps), `turn on the sink faucet` (45-55): water 2 of 2. If not:
   `robot.home()`, then the push_arc recipe of TurnOnSinkFaucet.
7. Stream on, food in the basin: `robot.wait(50)`, then at once System1 `turn off the sink faucet`,
   the hand still at the stick: off (1 ep); after a fresh reach it brushed past (1 ep). By hand:
   `robot.to_world('wrist', ...)` on the stick's top, open hand onto it, close (1.2 cm), push the
   top to the robot's LEFT: `robot.goto(by=(0, 0.03, 0.005), speed=0.08)`, off (1 ep).
8. Food in the basin: System1's reach was fine, its grasp closed on nothing (2 of 2). By hand,
   straight above it: pitch 85-92, the yaw turned so the fingers close along the nearest wall
   (yaw -85, 1 ep), down to ~2 cm under its top, `robot.gripper('light')`. Other yaws, or pitch
   55-65, stopped 4-13 cm high on the rim or the spout (1 ep).
9. System1 lifts it (1 of 2 clean): under the spout it ended low and twisted; move 3-5 cm sideways
   off the spout, then straight up at pitch 72, yaw 0 (1 ep). System1 carries, lowers and releases
   it into the pot (2 eps).
## Verified parameters
- Pot holds of 1.4 and 5.0 cm (System1) lasted through lift, drives, tilt and righting (2 eps).
- Food grasps that held: a lemon at pitch 85-92, light, 5.1-6.2 cm (2 grasps); a tomato slice
  leaning on the divider: pitch 52, yaw -90, roll -180, in sideways from the open side, light,
  1.4 cm (1 ep). Light holds reached the pot 2 of 3; one slipped in a carry under the stream.
## Common failures and fixes
- Yaw -90 to -120 at roll near 0 hit the wrist's twist limit; roll -180 went (1 ep).
## Typical step costs
- Horizon 2400. Successes 1783 and 2267 (2 eps): pot fetched and tilted 440-465, righted and set
  down 330-390, faucet on 270-300, wait and off ~140, food into the pot 300-580. Plan ~1700.
