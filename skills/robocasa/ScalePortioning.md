# ScalePortioning

## Judging
- Done when the meat lies on the plate on the dining counter, near its middle, the hand well away -
  and only if, before that, it rested on the digital scale's platform near its middle, let go,
  the hand backed off, for a few seconds. It fired in the retract from the plate (pilot 2, A/B 2).
- The instruction names the meat (a drumstick or a steak here). Other food in the fridge: leave it.
- A drop ends the episode: on the floor or under a stool the meat is out of reach (A/B: 9 of 10
  episodes dropped it at least once).

## Flow
1. Priors: the meat on a fridge shelf 1.0-1.45 m up; the scale, a flat silver platform on the
   counter beside the fridge (left 0.6-1.1 m in 5 kitchens, right in 2); the plate at the dining
   counter's edge in front of a stool, on the stools' side, 2-4 m away (pilot 2, A/B 5).
2. System1: `reach to the steak in the fridge`, `grasp the steak`, `lift the steak out of the
   fridge`; check the hold (3) before the base moves.
3. The hold, from `robot.state()`: "holding (A cm; B cm when it closed)".
   - A steak held across its body, 5.3-7.4 cm, rode every drive that was not BLOCKED (A/B 6 eps).
     Narrower is a pinch on its edge: 1.9 cm fell out in the pull from the fridge, 2.9-3.7 cm in
     drives (A/B 3). A drumstick at 2.0-2.3 cm rode the drives in 3 of 4 eps.
   - Shrunk by a cm or more since it closed (5.8 -> 2.9 cm off the scale, A/B 1): it is sliding.
   - Either way, set it back down and regrasp by hand: `robot.measure` it; open hand ~7 cm above
     its middle, pitch ~85, `yaw=thing.grip_yaw`; down to `thing.on_z` at `speed=0.09`; close
     (5.8-7.4 cm, rode every drive after, A/B 4). Lift with `robot.goto(by=(0, 0, 0.10))` or
     System1's `lift the steak` (kept 3 of 3), not its pull (it opened the fingers, A/B 1). A
     'light' re-grip on the way set the fingers under the last width and it slipped (A/B 2).
4. To the scale yourself: back straight out 0.5-0.7 m, then `robot.drive(to=..., heading=...)`
   legs to stand square to its counter, the platform ~0.5 m ahead (point at it: 'digital scale'
   by name measured the fridge).
5. System1: `carry the steak to the digital scale` (often one `continue to`; it kept the hold 9 of
   10 times, pilot 2 + A/B 8), `lower the steak onto the digital scale`, `release ...`, `retract
   the arm from the digital scale`. Then `robot.wait(60)`; look: the meat still on the platform.
6. System1: `reach to the steak on the digital scale`, `grasp ...`, `lift the steak off the
   digital scale`; check the hold (3).
7. To the plate yourself, the hand tucked as the lift left it. Contact jolts the meat out (A/B 2:
   a 174-degree turn 0.6 m from the scale counter BLOCKED; a sideways drive along the open fridge
   door): turn only in open floor, ~0.8 m or more from counters, stools and doors, after a look.
   Measure the plate once from the aisle, go round the counter's end in 1-2 m legs, and stop on the
   stools' side facing it, the plate 0.45-0.6 m ahead (pilot 2, A/B 4).
8. Onto the plate by hand: System1's `carry the steak to the plate on the dining counter` opened
   the fingers above the plate 4 of 5 times (A/B; the meat fell to the floor or the base). `p =
   robot.to_world(cam, (u, v)).xyz` on the plate's middle, `a = robot.state().angles`;
   `robot.goto((p[0], p[1], p[2] + 0.14), pitch=a[0], yaw=a[1], roll=a[2])`; down at `speed=0.09`
   until the meat touches the plate; `robot.gripper('open')`; System1 `retract the arm from the
   plate` (A/B 1, 76 steps).

## Typical step costs
- Horizon 2100. Successes 1355-1888 (pilot 2, A/B 2): to the scale and onto it 400-500, wait and
  off it 280-380, to the plate 370-600, onto it 80-210. Plan ~1400; a regrasp costs 50-100 steps.
