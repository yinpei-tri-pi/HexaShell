# MakeIcedCoffee
## Judging
- Done when one ice cube is inside the glass of coffee (in it, not on the rim or beside it), let go,
  and the hand away from both cubes, the one left in the bowl too; it fired on the retract (2 eps).
  One cube is enough; the other may stay in the bowl.
## Flow
1. Priors: a bowl with two cubes and the glass of coffee side by side at the front of the counter,
   ~0.3-0.4 m ahead, 0.18-0.27 m apart, either one on the left (2 eps). No drive was needed.
2. System1 did every step at once (2 eps): `reach for an ice cube in the bowl` (the larger one was
   named both times), grasp (pitch 79-84), lift out of the bowl, carry to the glass, lower, release
   over the opening, retract.
3. Look after the grasp: one cube between the pads, the other still in the bowl. After the lower:
   the cube inside the rim's circle in the wrist picture, then release.
4. By hand, if System1 misses twice (untested here): from above with `yaw=thing.grip_yaw`, down to
   the cube's `on_z` (a thing under 4 cm high), `robot.gripper('light')`; lift 10 cm; carry 5-10 cm
   above the rim to over the glass's middle; open there; `robot.goto(by=(0, 0, 0.10))`, then away
   from the bowl as well as the glass.
## Verified parameters
- Held at 4.4 and 3.4 cm; the gap shrank 0.2-0.9 cm on the lift, then held steady (2 eps). Released
  with the grasp point at 1.05-1.09 m over the glass, pitch 77-80 (2 eps).
## Common failures and fixes
- None in the pilot. A cube that falls beside the glass or back into the bowl is not lost: take it
  (or the other one) again.
## Typical step costs
- Horizon 750. 311-332 steps (2 eps): reach 76-78, grasp 41-48, lift 39-47, carry 46-60, lower 37-59,
  release 33-48, retract 7-24.
