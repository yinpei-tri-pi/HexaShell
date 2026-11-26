# PlaceIceInCup

## Judging
- Done when both ice cubes are in the glass cup (the second may rest on the first) and the hand has
  risen well clear of them. It fired during the retract after the second release (2 eps).
- The bowl, the glass and a pitcher stand together on the dining counter, the base already at
  them; the glass is the short clear tumbler, not the pitcher.

## Flow
1. Everything by System1, one step per turn: reach, grasp, lift, carry, lower, release, and a
   retract at the end (2 eps); its one miss is below.
2. After each grasp read the width: a good hold is about the cube's size (4.9-5.7 cm, 2 eps).
   A thin pinch (System1 closed at 1.2 cm between two cubes, 1 ep) let go on the lift; the cube
   stayed in the bowl. Then grasp it yourself:
   - Clear ice reads through on depth: its pixels gave the bowl floor (1 ep). Take the cube's middle
     with `robot.to_world('wrist', (x, y), z=floor + 0.03)`, not the depth point.
   - `robot.goto((x, y, floor + 0.14), pitch=90, yaw=<square to the cube's faces>, grip='open')`,
     look, re-take the middle from the closer wrist view, descend to ~3 cm above that floor,
     `robot.gripper('light')`: 5.1 cm, held to the glass (1 ep). Then System1 lifts.
3. Before each release: the cube over the glass's mouth. The glass reads through on depth: take its
   rim with `robot.to_world('left', px, pair=('right', px2))` (1 ep: its centre 2.6 cm from the
   grasp point; the release went in).
4. After the second release, `retract the arm`: up and away from the glass.

## Common failures and fixes
- System1's reach can line up between two cubes; its grasp then pinches an edge (1 ep). Check the
  wrist picture after the reach: one cube centred between the open fingers.

## Typical step costs
- Horizon 1200. Successes 700 and 717 (2 eps): per cube 260-460 steps (the slow one with the
  regrasp by hand, 86 of them).
