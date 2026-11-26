# DeliverBrewedCoffee

## Judging
- Done when the mug stands on the dining counter right beside the breakfast plate (a few cm out
  from its rim, not on the plate or the food), the plate still on the counter, and the hand well
  away from the mug, all at once. It fired on the retract after the release (1 ep).
- One variant. "The brewed coffee" is the mug on the coffee machine's tray; the dining counter is
  the one with stools, the plate (two foods on it) near its stools' side.
- Still running after the release: the hand still near the mug, or the mug too far from the plate.
- **A mug dropped on the floor is lost**: the failure ended so (1 ep).

## Flow
1. Priors: the robot faces the coffee machine; the mug on its tray 0.35-0.4 m ahead, ~1 m high,
   under the outlet (2 eps); in 1 ep a holder with a black handle hung right over it. The dining
   counter was 2.5-4 m away, behind the start (2 eps): an island with stools along one side.
2. Mug by System1: reach, grasp, lift (169 steps, 1 ep). After the grasp look at the wrist picture:
   in 1 ep System1 closed on the machine's black handle above the mug (3.2 cm, the grasp point
   over the mug's top). Open. Re-aiming from in front, under the head, cost ~250 steps (level
   poses refused, joint limits); what worked: drive 0.38 m to the side with free counter, face the
   mug at a slant (heading -42), the open hand to its body's middle at pitch 15, yaw -65, then
   System1's `grasp the mug again` (1 ep). Check that hold before the drive (Common failures).
3. Leave: back straight out 0.4-0.5 m before any turn (`robot.drive(forward=-0.45)`); turns right
   beside the coffee counter were BLOCKED in both eps.
4. Find the plate: System1's `search for the breakfast plate on the dining counter`, then `go to
   the breakfast plate on the dining counter` (trained on this task; untested here), one try each;
   heading elsewhere, or the gap changed: take over. By hand: turn in 90-degree steps, look with
   both cameras, `robot.to_world` on the plate and the counter's corners; straight legs along the
   open aisle, `robot.drive(to=(x, y), heading=h)`: 1.5-1.8 m in 85-103 steps (1 ep).
5. Stand square to the counter, the plate ~0.7 m ahead (1 ep: across the island, from the side
   without stools). On the stools' side (1 ep) chair backs kept the base ~0.5 m off the edge and
   the last reach was BLOCKED; GarnishPancake placed from there with the base 0.6-0.9 m off.
6. System1: `carry the mug to the breakfast plate`, lower, release, retract (126 steps, 1 ep), onto
   bare counter on the near side of the plate.

## Verified parameters
- Hold through the drive: System1's pinch on the handle, 1.4 cm at pitch 44-52, never changed over
  3 m of driving and four turns (1 ep).

## Common failures and fixes
- A 7.1-7.3 cm hold across the body, the fingers nearly fully open and the hand near level, turned
  in the fingers in every base turn (6.6, 5.7, then 1.1 cm); a drive was refused for it, the model
  drove on, and the mug fell at the counter (1 ep). Such a hold, a refused drive or a note that the
  gap changed: set the mug down on open counter and take it from above by its near wall, one
  finger inside, 1.5 cm under its top (PrepareCoffee: 1.6-2.1 cm closes held 10 of 11).
- Turns beside counters: back out first, turn in open floor (2 eps, 15-35 steps lost each time).

## Typical step costs
- Horizon 1050: tight. Success 674 (1 ep): mug 169, leaving and search 90, drive 290, place 126.
  The failure spent 470 on the mug (the wrong grasp) and dropped it at 888.
- Plan ~700: mug 170, leave and find 100, drive 300, place 130.
