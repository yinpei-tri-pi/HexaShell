# PlaceEqualIceCubes

## Judging
- Done when each of the two glasses holds exactly two cubes (in it, or resting on its other cube)
  and the hand has risen well clear of all four. A third cube in one glass spoils it: count before
  each release. It fired during the retract after the fourth release (2 eps).
- The bowl and one glass are by the base at the start; the other glass stands 0.7-0.9 m to the side
  along the dining counter (2 eps), out of the arm's reach from the bowl.

## Flow
1. Look at the start pictures: the bowl, the near glass (beside it) and the far one. `robot.to_world`
   on the far glass's rim with `z=` at its top (clear glass reads through on depth).
2. Near glass first, two cubes, all by System1 from the start stance: reach, grasp, lift, carry,
   lower, release, retract, one step per turn (4 cubes, 2 eps; one regrasp, below). Name the
   glasses by side as you see them ("the left glass of water" worked too, 2 eps).
3. Far glass: cube 3 grasped and lifted at the bowl, then drive the base sideways yourself until the
   glass is 0.48-0.5 m ahead and 0.04-0.1 m right of the base's line, e.g.
   `robot.drive(to=(glass_x - 0.49, glass_y + 0.07))` (38-42 steps, the cube held, 2 eps). System1
   carries, lowers, releases there. Drive back to the bowl stance (39-45 steps) for cube 4, lift it,
   drive again.
4. After each release, look before the retract: the fingers must be open and out of the glass.

## Verified parameters
- System1's good holds 3.9-4.5 cm (2 eps); a light hold by hand at 2.3 cm also reached the glass
  (1 ep).

## Common failures and fixes
- System1's grasp closed to 0.5 cm, an edge pinch (1 ep): open, lift 5 cm, re-take the cube from
  the wrist view, descend straight down at pitch 90 to just above it, `robot.gripper('light')`:
  2.3 cm, carried to the glass by System1 (1 ep).
- System1's release opened the fingers only part way and its retract dragged the glass off along the
  counter, fingers caught inside (1 ep, ~65 steps to fix): set the glass back down where it stood,
  `robot.gripper(0.4)` to free the pads from its walls, then `robot.goto(by=(0, 0, 0.13))`. After a
  release, if the fingers are still inside the glass, lift straight up yourself.
- System1's reach went to another cube than the words named (1 ep): any cube will do; just check one
  is centred between the fingers.
- A lowering that ended ~4 cm short of the glass's middle: `continue to lower the last ice cube
  into the right glass of water` (1 ep).

## Typical step costs
- Horizon 2850. Successes 1530 and 1548 (2 eps): a cube to the near glass 290-390 steps, to the far
  glass 365-470 with the drives.
