# ReorganizeFrozenVegetables

## Judging
- Done when both named vegetables sit inside the tupperware, the tupperware rests wholly on a
  freezer SHELF (not a door bin, not a drawer, not over the front edge), and the hand is well away
  from all three. Only the end counts: a vegetable may also go in once the container is on the shelf.
- The freezer door starts open; the fridge is side by side (2 eps). The container is on the counter
  beside the fridge (0.7 m to its side, 1 ep).
- Anything on the floor is lost (2 of 2 eps ended so: both vegetables when the loaded container
  slipped; an onion dropped on a jammed withdrawal).

## Flow
1. Priors: the vegetables sit near the front of freezer shelves 1.0-1.45 m up, 0.55-0.7 m ahead
   (2 eps). The start base faces the fridge's middle; with the freezer to one side the arm hit the
   opening's side (1 ep): first slide the base so its line runs through the opening's middle.
2. Vegetables by System1: reach, grasp, `lift the potato out of the freezer` (brings it out, 2 of 2
   held, 1 ep). Asked for the pepper, its reach went to the onion (1 ep): either order is fine.
3. Never pull a held vegetable out by driving the base or `robot.home()` with the hand in the
   opening: BLOCKED, and it dropped (2 times, 1 ep; the second fell to the floor). Back the hand out
   along its pointing direction first, e.g. `robot.goto(by=(-0.2, 0, 0.02))`, then drive.
4. Around the open freezer door, hand ~1.39 m up: back 0.4 m, slide ~0.7 m toward the counter,
   forward ~0.5 m (3 trips, 113-120 steps each, 1 ep); then System1 carry, lower, release into the
   container, retract (2 of 2, 1 ep).
5. Container (SeparateFreezerRack's recipe, the same container and freezers): grasp a short wall's
   middle, pitch 90, yaw = heading+90 (fingers close across the wall), from 10 cm above down to ~3 cm
   above `.on_z`, close. System1's rim pinch closed at 3.4 cm and narrowed to 1.9 on its lift
   (1 ep): set it down and grasp the wall again. Lift only 6-9 cm, hand 0.22-0.26 m ahead of the
   base (SeparateFreezerRack).
6. Carry: back ~0.9 m before sliding sideways, no turns, slide until square to the opening, then
   forward. On the vegetables' short route (0.4 m back) the container hit the door's handle, the gap
   went 1.9 -> 4.1 cm, and System1's `carry the tupperware into the freezer` let it go (1 ep).
7. Into the freezer (SeparateFreezerRack, 2 eps there): still far back, tilt to pitch 60, yaw =
   heading, roll -90 (after the heading+90 grasp), grasp point 6 cm above the shelf, `dry_run=True`
   first; drive the BASE straight in, legs of 0.31-0.38 m with a look between, until the grasp point
   is 3.5 cm before the shelf's front edge; lower at speed=0.06-0.08 to 1.3-4 cm above the shelf;
   open; up 6.5 cm and 1.2 cm in, then back 0.4 m. Choose a shelf with room above the tallest
   vegetable: the corn stood upright in the container (1 ep).

## Verified parameters
- Vegetable holds 6.2-7.3 cm by System1 (1 ep).

## Common failures and fixes
- A gap-change note while carrying the container: it touched something; stop, back off, look
  before going on (1 ep lost it on the next step).
- After your own `robot.gripper('light')` on the onion, System1's `lift the onion out of the
  freezer` opened the fingers (1 ep): check `holding` after its lift.
- Reaches by hand stopped short against the opening's side again and again (1 ep, ~300 steps): the
  base was not square to the opening.

## Typical step costs
- Horizon 2700. Both vegetables were in the container by step 1134 (1 ep): pick 180-260, drives
  113-120 each way, place 160-185. Container in SeparateFreezerRack: grasp 75-90, carry 130-150,
  tilt and drive in 75-95, release 75-95. Plan: vegetables 1150, container 600.
