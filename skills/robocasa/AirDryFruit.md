# AirDryFruit
## Judging
- Done when, at once: every fruit named (listed with commas; a name may repeat: "mango, mango")
  lies on the cutting board by itself, touching it, well in from its edges; the water is off; and
  the hand is well away from every fruit (as after a retract). It fired the moment the water went
  off (2 eps).
- A fruit resting on another, or over the board's edge, does not count. Round fruit can roll: lower
  it until it nearly touches the board before opening.
- Water runs at the start, the lever stick tipped over to the robot's RIGHT; a short push of its top
  back LEFT, until it stands upright, stops it (2 eps). Off = no blue see-through column under the
  spout: zoom on it.
- Still running: the stream still shows, a fruit is still in the sink or off the board, or the
  hand is next to a fruit.
## Flow
1. Priors (2 eps): the fruit lie in the back half of the basin, near the drain; the cutting board
   lies flat at the counter's front edge beside the sink, its middle 0.6-0.7 m to the side. The
   base faces the sink: no drive was needed (2 eps).
2. Every fruit step by System1, as in its table: all 3 fruits held from the basin to the board (2
   eps). Its lowering stopped 10-11 cm above the board 2 of 3 times: `robot.measure('cutting
   board')` for the board's top, then `continue to lower ...` once; released with the grasp point
   2.5-5 cm above the top, the fruit stayed (1 ep).
3. A later fruit beside the earlier ones on bare board: `lower the red mango onto the cutting board
   beside the yellow mango` (1 ep). Three fruits: leave a gap between them.
4. Faucet last. System1 `reach to the sink faucet handle` ended with the stick between the open
   fingers, coming from its right (yaw 46-70), 4 of 4 here and in AfterwashSorting (214-248 steps);
   then `push the sink faucet handle to turn off the water`: off within 15-29 steps (2 of 2, both
   tasks). Use the push words: `turn off the sink faucet` left it on (2 of 2, both tasks).
5. By hand from that pose (1 ep): open; to_world the stick's top (x, y, z) in the wrist picture;
   `robot.goto((x, y + 0.005, z - 0.015), grip='open')` at the reach's angles (pitch 17, yaw 67);
   `robot.gripper('close')` (held 1.7 cm); `robot.arc((x, y + 0.035, z - 0.065), -32, axis='x')`:
   off. Or the push (1 ep, AfterwashSorting): `robot.goto((x, y - 0.015, z - 0.008), pitch=17,
   yaw=81, roll=0, grip='close')`, then `robot.push_arc((x, y + 0.035, z - 0.06), -35, axis='x',
   push=(0, 1, 0.15), press=0.03, tilt=0)`.
## Verified parameters
- System1's holds: pear 6.9 cm, mangoes 5.4-5.8 cm; the gap shrank up to 0.7 cm on the way and the
  fruit still held (2 eps).
- With the water on, the stick's top sat 3.4-3.5 cm right of its pivot, 6-6.5 cm above it (2 eps,
  one in AfterwashSorting): the pivot in step 5.
## Common failures and fixes
- System1's `grasp the sink faucet handle` after its reach closed fully in front of the stick (1
  ep): skip the grasp, give it the push.
- A hold made by your own calls: System1's next lift, carry or lower let go of it 4 of 4 times in
  sister tasks (2 eps). After a grasp by hand, carry and release by hand too.
## Typical step costs
- Horizon 2850. Successes 933 (one fruit) and 1164 (two) (2 eps). One fruit by System1, retract
  included, 435-555; the faucet 277 by System1, 378 with the by-hand finish (1 ep each). Plan
  ~500 a fruit and ~300 for the faucet: three fruits ~1800.
