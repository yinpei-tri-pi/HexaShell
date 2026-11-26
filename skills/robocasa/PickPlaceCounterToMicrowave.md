# PickPlaceCounterToMicrowave

## Judging
- Done when the food rests ON the plate inside the microwave (not beside it on the microwave's
  floor; the plate left inside), the fingers open and the hand well away. It fired in the retract
  after the release (2 eps). The door starts wide open; leave it so (shutting it is not asked).

## Flow
1. Priors: the base starts square in front of the open microwave, built in (let go ~1.2 m up)
   or over the stove (~1.5 m); its door is hinged on the left and juts out toward the robot
   (2 eps). The food sits in a dish on a counter, not always near: 0.56 m to the left behind the
   open door (1 ep), 1.5 m away past the fridge (1 ep). Not in view: one System1 `search for the X
   on the counter` turned the base toward it (1 ep).
2. Go to it yourself, arm at home, until it is 0.45-0.7 m ahead (2 eps). On the door's side, back
   out ~0.5 m, sideways past the door's free edge, then forward: food at y 0.57, `robot.drive(to=
   (-0.54, 0.17), heading=0)`, `to=(-0.54, 0.72)`, `to=(-0.15, 0.72)` (1 ep).
3. Reach, grasp, lift with System1 (1 ep, first tries). Its grasp failed: by hand, 10 cm above
   it, pitch 90, `yaw=thing.grip_yaw`, open; down to ~2.5 cm below its top; `robot.gripper('light')`
   (1 ep).
4. Back to the start pose, the hand drawn in as the lift left it: the same legs reversed, the last
   `robot.drive(to=(0, 0), heading=0)` (2 eps). Check `holding` and the gap after each leg.
5. From there System1: `carry the X to the plate in the microwave`, `lower the X onto the plate in
   the microwave`, release, `retract the arm from the microwave` (2 eps, all first tries). Look
   before the release: low over the plate's middle.

## Verified parameters
- Held through four drive legs: onion 7.3 cm (System1), broccoli 6.1 cm 'light' (by hand; the gap
  fell to 5.1 cm, a drive refused to start on it, the same drive again carried it) (2 eps).

## Common failures and fixes
- A straight drive toward food behind the open door was BLOCKED by it, and System1's grasp from
  there ran out its budget with the fingers open, the arm against the door (1 ep): go round (step 2).

## Typical step costs
- Horizon 1050. Successes 614 and 764 (2 eps): finding and driving to the food 25-119, the door
  detour 107 more (1 ep), reach 77-94, grasp 48, lift 48, drive back 142-144, carry 48-55, lower
  45-75, release 31-46, retract 17-20.
