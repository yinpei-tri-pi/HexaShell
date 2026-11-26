# OrganizeCoffeeCondiments

## Judging
- Done when both named items rest on the coffee machine's counter near the mug and the hand is
  well away from both; it fired on the retract after the second release.
- Lying counts (1 ep), and a bottle that slipped onto the counter by the mug counted where it
  landed (5 eps): do not stand a fallen one up (5 eps spent 100-500 steps on it).
- Near is generous: a hand's width or two from the mug, either side (1 ep spent ~370 steps moving
  one that was near enough). Inside the mug does not count (1 ep).
- The syrup bottle or the cinnamon (the labelled jar with a white cap), and the honey bottle; a
  third thing at the back of the shelf stays.

## Flow
1. Priors (29 of 30 eps): the robot faces the open wall cabinet above the coffee machine's
   counter, the mug on that counter within reach: no drive. Once the mug was on another counter
   ~1.3 m away: drive there holding the item.
2. The carry is yours (the table): System1's carry swings the bottle back past the counter's
   front edge before going down (43 of 58). Of its 7 slips in 58 carries, the 4 there fell to
   the floor, out of reach (4 of the 5 failures); all 11 slips over the counter were recovered
   or counted.
3. Carry by hand: one `robot.goto` from where the lift left it to ~10 cm above bare counter
   beside the mug, angles kept, `speed=0.1`; then `print(robot.state())`. Over the counter all
   the way: in front of the edge after the lift, first forward. The coffee machine, the first
   item or an open door in between: down first, then sideways low, under the door (untested).
   Do not drive round a door (1 ep: the base ended back, the bottle hung over the floor and fell).
4. Second item: on the other side of the mug or in front of it, not against the first.

## Verified parameters
- Holds of 4-8 cm on all three (30 eps); the width did not tell which would slip.

## Common failures and fixes
- The first item's reach, grasp or lift knocked the other over (5 eps): look at it after each;
  correct a short reach straight in along the hand's direction, clear of the other.
- A lying item: reach and close by hand across its body (System1's reach ran its whole budget,
  1 ep); System1 `pull the cinnamon out of the cabinet` (held 3 of 3); carry by hand; lay it
  down as it is.
- Syrup: close on the body or the neck, not the sloping shoulder (it stayed on the shelf, 1 ep).

## Typical step costs
- Horizon 1950; successes 878-1588 (median ~1200); System1 reach ~120, the rest 40-60 each.
