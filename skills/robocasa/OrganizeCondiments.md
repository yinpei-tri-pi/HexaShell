# OrganizeCondiments

## Judging
- Done when all three condiments/shakers from the counter are inside the open cabinet, wholly behind
  its front, the fourth item is still on the counter, and the hand is well away from all four, at
  once. Success fired in the retract from the cabinet after the third release (2 eps).
- The three: sauce, syrup, ketchup, mustard, mayonnaise or oil/vinegar bottles and salt/pepper
  shakers or mills. The fourth is something else (a metal milk jug; a small red-lidded tub: 2 eps):
  leave it where it stands, and don't knock it off the counter.
- Where on the shelf does not matter; all six stood upright where they were let go (2 eps).

## Flow
1. Priors: the cabinet right above the start pose stands open, its lowest shelf at 1.41-1.46 m, about
   0.5 m above the counter; an open door can hang down beside the items (2 eps). The four items
   0.2-0.4 m ahead, up to ~0.47 m to the sides (2 eps). Measure them by pointing: 'hot sauce bottle'
   also matched the brown bottle beside it (1 ep).
2. An item more than ~0.3 m to the side: `robot.drive(to=(0, y), heading=0)`, y within ~0.1 m of the
   item's, before System1's reach (2 drives, 27-34 steps, 1 ep).
3. Per item, System1: reach, grasp, lift, carry to the cabinet, lower onto the shelf, release,
   retract from the cabinet. Put each beside the last one: `carry the red hot sauce bottle into the
   cabinet to the right of the white salt shaker` worked (1 ep).
4. Before each release, check the bottom is over the shelf and past its front edge: releases with the
   grasp point 0.51-0.58 m ahead of the base all counted (6 of 6, 2 eps), 7-17 cm past the front (1 ep).

## Item under an open door or tight beside an appliance (1 ep, ~800 steps)
- System1's grasp closed in front of it, then pinched a 0.9 cm edge (2 tries); hand moves from
  above or pitched down ran the wrist into the door (BLOCKED 4 times), `robot.home()` too.
- What worked: back the base out, `robot.drive(to=(x - 0.55, y + 0.24), heading=-25)` (x, y the
  bottle: the base off to its freer side, turned toward it); lower the open hand in place to ~20 cm
  over the counter FIRST, then in at pitch 40, yaw -50 beside the bottle, then pitch 24 to the neck
  just under the cap; close: 4.2 cm, held. System1's lift; drive back in front of the opening (1 ep).
- The tall bottle then stopped at the shelf lip (System1's carry, twice): raise it 2 cm by hand,
  `robot.drive(forward=0.15)`, then System1's lower and release (1 ep).

## Verified parameters
- Holds: shakers 4.3-4.4 cm, bottles 3.6-5.9 cm (6 items, 2 eps); a neck under the cap 4.2 cm.

## Common failures and fixes
- System1's carry stopped in front of the shelf 2 of 6 times: one `continue to` brought it in once;
  the other time see above.
- `robot.home()` with the wrist under the open door was BLOCKED (1 ep): `robot.drive(forward=-0.22)`
  freed it (22 steps).

## Typical step costs
- Horizon 2250. Successes at 1028 and 1624 (2 eps, 24-43 replies). A clean item 330-360 (reach 58-93,
  grasp 43-63, lift 29-42, carry 38-53, lower 43-60, release 32-48, retract 41-53); the hard one ~800
  (1 ep). Plan ~1100.
