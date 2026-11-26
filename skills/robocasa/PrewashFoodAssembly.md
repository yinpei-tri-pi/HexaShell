# PrewashFoodAssembly
## Judging
- Done when the food rests in the bowl (near its middle), the bowl stands wholly inside the sink
  basin, below its rim, the water runs, and the hand is well away from the bowl, all at once. It
  fired as the lever turned, the hand at the faucet (2 eps).
- Water on = the thin lever stick right of the spout tipped well over to the robot's RIGHT (as in
  TurnOnSinkFaucet); look for the blue stream under the spout.
- Still running: no stream; the bowl on the basin's rim or on a drainer basket; the food out of
  the bowl; the hand still at the bowl.
## Flow
1. Priors (2 eps): you face the open cabinet, the food at the front of its shelf, another object
   behind it; the bowl on the counter under the cabinet. The sink is elsewhere: 1.85 m to the
   left (1 ep), behind the robot (1 ep).
2. Food into the bowl by System1: reach, grasp (holding 4.7-6.3 cm), lift, carry to the bowl,
   lower, release: all at the first try, in the bowl by step 255-269 (2 eps). Retract.
3. Bowl by System1: `reach to the rim of the bowl` (one finger inside the rim, one outside, away
   from the food; once it closed already), `grasp the bowl`, `lift the bowl`: holding 2.7-3.7 cm,
   the food stayed in (2 eps). Look in the wrist picture that the food is still in it.
4. `go to the sink` by System1 with the bowl held: there 2 of 2 (63-86 steps, 0.9-1.9 m). Then
   System1 carries it over the larger open basin (not a wire basket, 1 ep), lowers, releases and
   retracts: all first try, bowl level on the basin floor by step 617-631 (2 eps).
5. Stance for the lever: to_world its top in the left and right cameras. 0.73-0.78 m ahead,
   within 0.07 m to the side, worked (2 eps); 1.1 m away: drive square to it first (42 steps, 1 ep).
6. System1 `reach to the sink faucet handle` (208-220 steps), then `turn on the sink faucet
   handle`: on at once (1 ep). The other reach closed fully beside the stick, the turn moved
   nothing, a grasp-and-arc slipped off: ~550 steps (1 ep). After one System1 miss do it by hand,
   the recipe of TurnOnSinkFaucet: `robot.home()`; stick top (x, y, z) from the right AND left
   camera (6-9 cm further = the wall: the nearer); pitch=0, yaw=20, roll=180, grip='open':
   `robot.goto((x - 0.096, y - 0.058, z - 0.013), ...)`, `robot.goto((x + 0.017, y - 0.017, z -
   0.013), ..., speed=0.08)`, `robot.push_arc((x, y + 0.01, z - 0.07), 60, axis='x', push=(0.34,
   -0.94, 0), press=0.05, tilt=0)` (on in 20 of 20 there, scripted).
7. Zoom on the spout for the stream; the hand at the lever is far enough from the bowl (2 eps).
## Verified parameters
- Rim pinches by System1 at pitch 57-66, roll -76 to -79: held through a 0.9-1.9 m drive and the
  lowering into the basin (2 eps).
- The lever push that worked by hand (1 ep, after an arc had tipped it part way): closed fingers
  level (pitch 10, roll -165) just LEFT of the stick at its top, then `robot.goto(by=(0, -0.065,
  -0.013), speed=0.10)`.
## Common failures and fixes
- Closing on the stick and arcing it about its hub: "short of target", then the stick slipped out
  of the fingers (2 tries, 1 ep). Push it with push_arc instead (step 6).
- A move across the stick toward its left side BLOCKED and pulled the arm back (1 ep): go round
  it, first sideways in front of it, then in.
## Typical step costs
- Horizon 1650. Successes 924 and 1218 (2 eps): food in the bowl 255-307 with the retract, bowl
  picked 105-140, sink and basin 230-280, lever 280 by System1 with a drive (1 ep), ~550 by hand
  (1 ep). Plan ~1000.
