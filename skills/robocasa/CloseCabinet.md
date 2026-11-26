# CloseCabinet

## Judging
- Done when every door of the cabinet is pushed fully shut, flat in its front: "doors" = a pair, both;
  "door" = one. The episode ends by itself the moment the last one shuts; no release or hand-away needed.
- An upper wall cabinet straight ahead; its doors start wide open, swung out toward the robot about
  their outer vertical edges, beside the base (2 eps). Still running: a door left a crack open.

## Flow
1. No drive and no measuring first: System1 reached and pushed every door from the start pose (2 eps,
   4 turns each, the left door first). One door: `reach to the cabinet door`, `push the cabinet door
   closed`.
2. After each push, look: the door's free edge level with the cabinet front (and with the other door).
   A shut door stayed shut while the hand went to the other one (2 eps).
3. By hand, only if a `continue to` still leaves a door open (untested here): push it from OUTSIDE,
   never reaching across it (as in CloseFridge). `robot.to_world` on the door's hinge edge (where it
   meets the cabinet side) = hinge. Closed gripper, pitch 0, the hand 5 cm off the door's outer face
   (the side away from the cabinet's middle), 0.30-0.38 m from the hinge (OpenCabinet's push); then
   `robot.push_arc(hinge, 90, axis='z')` for a left-hinged door, `-90` for a right-hinged one.
   `.stop` 'angle', or BLOCKED at the cabinet front, = shut; look to confirm.

## Common failures and fixes
- None in the pilot. From OpenCabinet: a hand or arm passing a door swung it, and `robot.home()` near
  one moved it (2 eps there): after a by-hand push, back the hand straight out before anything else.

## Typical step costs
- Horizon 750. A pair took 278-353 (2 eps): each reach 88-95, each push 39-88 steps.
