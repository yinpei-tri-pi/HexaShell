# ClearSinkSpace
## Judging
- Done when every object in the basin (one or two in our eps, not food: a rolling pin, a straw)
  rests on the countertop beside the sink, touching the counter itself, and the hand has moved
  well away from each one. It fired during System1's `retract the arm` after the last release (2
  eps).
- Not on the produce lying on that counter, not on the sink's rim or drainer, not on another
  counter. Leave the produce where it is.
- A round pink or red patch on the basin floor is the drain, part of the sink (1 ep).
- Still running: an object is still in the basin (look into all of it, a second basin too), one
  lies on the rim or over the basin's edge, or the hand is still close to one.
## Flow
1. Priors (2 eps): the objects lie on the basin floor toward its back; the counter left and right
   of the sink has room, with produce standing on it. The base faces the sink: no drive was
   needed (2 eps).
2. Each object by System1 (the rolling pin: every step, 1 ep): reach to it in the sink, grasp, lift
   out of the sink, carry to the counter next to the sink, lower, release, retract. Its carries
   stopped with the object still over the basin's edge (2 of 2): `continue to carry ...` once.
   Set it down 0.4-0.55 m to the side of the start line, on bare counter (2 eps).
3. A thin thing (a straw), 2 eps: System1's reach stopped 32 cm above it, a `continue to` 13 cm
   above; the hand went down by hand to a to_world point on the straw, then System1's grasp closed
   at 1.0 cm and its lift held (1 ep). In the other, System1's grasp (2.4 cm) came up empty;
   by hand: pitch 88, yaw across the straw, grip 0.55, from 9 cm above down to its top; closed at
   4.7 cm (stopped on something else), rose 5 mm still closed: held at 0.5 cm (1 ep).
4. After that hand grasp, System1's lift brought the straw up, but `holding` read False at 0.5 cm
   and System1 refused `carry ...` (1 ep). Carry it by hand: `robot.goto` 30 cm sideways over the
   counter, down to ~3 cm above it, `robot.gripper('open')`; then System1 `retract the arm` (1 ep).
## Verified parameters
- System1's holds: rolling pin 4.2 cm through lift, a 0.5 m carry and release (1 ep); straw
  0.8-1.0 cm through lift and carry (1 ep).
## Common failures and fixes
- A thin thing reported held at 2 cm or more is likely pinched by its edge or not held at all:
  look at the wrist picture before the lift; held, a straw reads under 1 cm (2 eps).
- System1 refuses `lift`/`carry` steps when `holding` is False: for a thin thing you hold (seen
  in the wrist picture), do them by hand (1 ep).
## Typical step costs
- Horizon 1800. Successes 585 (one straw) and 903 (a rolling pin and a straw) (2 eps). One object
  by System1, retract included, 440-585; the straw by hand ~440 (1 ep). Plan ~500 an object.
