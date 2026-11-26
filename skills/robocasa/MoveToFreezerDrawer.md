# MoveToFreezerDrawer

## Judging
- Done when both named fruits/vegetables lie inside the freezer drawer that starts pulled out (low,
  under the freezer side) and the hand has moved away from both. It fired during the retract after
  the second release (pilot 2, A/B 5 of 6). Leave the drawer open; the doors do not matter.
- Only that drawer counts: in one kitchen neither arm found it, and food put in a drawer pulled open
  by the robot did not count (A/B 1 seed). None open in view: back up, look low on both sides.
- "the lime and lemon" = one of each; "the lemons" / "the lemon wedges" = two alike, maybe on two
  shelves (A/B 1). They sit 1.0-1.45 m up, 0.45-0.7 m ahead; other things nearby are not part of it.
- A thing on the kitchen floor is lost, below the arm's reach (A/B 2 eps): prevent the drop (3).

## Flow
1. The start view often cuts off the drawer: back the base ~0.3 m and look (pilot 2); it was open
   at the bottom right or left, its floor 0.3-0.55 m up. Then `robot.drive(to=(-0.03, 0.02))` back
   to about the start, for System1's reach (pilot 1, A/B 1).
2. Each item by System1, one step per turn: `reach to the lime on the fridge shelf`, `grasp the
   lime`, `lift the lime off the shelf`, check the hold (3), `carry the lime to the open freezer
   drawer on the right` (the side as you see it), `lower the lime into the middle of the open freezer
   drawer`, `release the lime into the freezer drawer`, `retract the arm from the freezer drawer`.
3. After the lift, read `robot.state()`: "holding (A cm; B cm when it closed)".
   - Three quarters or more of the width it closed at: System1's carry is safe. Such holds rode
     every carry (pilot 4, A/B 16: round fruit and broccoli heads 5.5-7.7 cm, a carrot 3.4-4.1 cm,
     a wedge 3.8 -> 2.8 cm).
   - Shrunk to half or less: it is sliding out. Broccoli held by its stalk (3.9 -> 1.9 cm) and a
     lemon wedge (3.0 -> 1.3 cm) fell to the floor in System1's next carry (A/B 2 eps); a kiwi held
     at 4.5 cm slipped out in the lift (A/B 1). Lower it back onto the shelf, open, and grasp it
     again across its widest part: broccoli across its head (7.7 cm, rode the carry, A/B 1).
   - A thin wedge still pinched ("closed fully", but visible between the pads): System1 refuses a
     carry with nothing "held"; carry it yourself, base still: `robot.goto` up to ~(0.25, y, 1.15),
     over the drawer's middle, down into it, open (2 of 2 ended in the drawer, A/B). A low waypoint
     close in (0.25 m ahead, 0.85 m up) stopped with the elbow fully bent (A/B 1).
4. After the reach: the named one between the fingers, not its neighbour (pilot 1, A/B 1).
5. Before each release: the item over the drawer floor inside its walls, not over the front lip;
   `lower ... into the middle of the open freezer drawer` took it inside (pilot 1, A/B 5). Releases
   came with the grasp point 0.5-0.7 m up (pilot 2, A/B 6).
6. System1's carry may drive the base back 0.3-0.5 m itself; for the next item drive back in front
   of the shelf yourself (`go to the kiwi`: `robot.drive(to=(-0.02, 0.0), heading=0)`, 24-30 steps,
   A/B 5). Stopped a few cm short against the open door: close enough, do not push on.

## Common failures and fixes
- `reach to the freezer drawer` first stopped in mid-air (pilot 1): it is already open; start with
  the first item. A grasp that ran out with the fingers open: `continue to grasp the kiwi` (pilot 1).

## Typical step costs
- Horizon 1800. Successes 674-777 with this plan (A/B 2), 683-913 (pilot 2): 300-430 steps an
  item. A put-back and regrasp costs ~150, a carry of your own ~100.
