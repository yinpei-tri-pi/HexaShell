# AfterwashSorting
## Judging
- Done when, at once: both foods of the kind named in the plural ("peachs", "broccolis") lie in ONE
  bowl, the food of the other kind in the OTHER bowl, and the water is off. Each food rests on the
  bowl's inside, well in from the rim: set the second of the pair beside the first, not on it.
  Either bowl may take the pair.
- The two of a kind may look different (a dark and a light green broccoli, 1 ep).
- Water runs at the start, the lever stick tipped over to the robot's RIGHT; a short push of its top
  back LEFT, until it stands upright, stops it (2 eps). Off = no blue see-through column under the
  spout: zoom on it.
- Still running: the stream still shows, or a food sits on the rim, on another food, or outside.
## Flow
1. Priors (2 eps): the foods lie at the back of the basin, near the drain; a bowl stood at the
   counter's front edge on each side of the sink, 0.4-1.0 m from its middle. The base faces the
   sink, once 0.37 m off its middle: `robot.drive(left=...)` first (1 ep).
2. The pair first, into the larger or nearer bowl, then the odd one. System1 did every step for 5
   of 6 foods with no help; its carries reached bowls 0.45-0.7 m to the side of the base (2 eps).
   A bowl ~1 m away: drive toward it holding the food.
3. A small food against the basin wall (a lemon, 1 ep): System1's grasp closed above it twice;
   descents at pitch 56-90 stopped 3-11 cm above it (7 tries). What reached it, base ~0.12 m right
   of it: enter over the basin's middle at pitch 112, yaw 87, `robot.goto` down beside it to 1.5-2
   cm below its top, `robot.gripper('light')` (7.0-7.3 cm). Then lift, carry and open it yourself:
   System1's lift after that grasp opened the fingers (1 ep).
4. Faucet last, base back in front of the sink. System1 `reach to the sink faucet handle` ended
   with the stick between the open fingers, coming from its right (yaw 46-70), 4 of 4 here and in
   AirDryFruit (214-248 steps); then `push the sink faucet handle to turn off the water`: off
   within 15-29 steps (2 of 2). `turn off the sink faucet` left it on (2 of 2): avoid those words.
5. By hand from that pose: to_world the stick's top (x, y, z) in the wrist picture;
   `robot.goto((x, y - 0.015, z - 0.008), pitch=17, yaw=81, roll=0, grip='close')`;
   `robot.push_arc((x, y + 0.035, z - 0.06), -35, axis='x', push=(0, 1, 0.15), press=0.03,
   tilt=0)`: off at once (1 ep). Or close on the stick 1.5 cm below its top and `robot.arc((x, y +
   0.035, z - 0.065), -32, axis='x')` (1 ep, AirDryFruit).
## Verified parameters
- System1's grips held to the bowl: peaches 6.4 cm, broccoli 6.3-7.5 cm, tomato 6.3 cm (2 eps).
- Water on, the stick's top sat 3.4-3.5 cm right of its pivot, 6-6.5 cm above it (2 eps, one in
  AirDryFruit): the pivot in step 5.
## Common failures and fixes
- The lemon cost ~1000 steps: high closes, BLOCKED descents and homes, a base move, a System1 lift
  that let go (1 ep). One System1 grasp, then step 3 at once.
- Closed on the stick and pulled it left with `goto`: the fingers slid along it (1 ep). Push it.
- `robot.home()` with the hand tipped (pitch 125) at a far bowl: BLOCKED by an upper cabinet. Bring
  the hand back toward the base, lower and level, then home (1 ep).
## Typical step costs
- Horizon 3000. Successes 1385 and 2188 (2 eps). One food by System1, retract included, 280-400;
  faucet by System1 230 (1 ep); the lemon ~1000, the faucet ~450 with failed tries (1 ep). Plan:
  foods ~1200, faucet ~300.
