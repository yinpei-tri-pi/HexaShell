# AddSugarCubes
## Judging
- Done when both sugar cubes rest on the plate itself (bare plate beside the cake, not on the cake
  or the rim), the cake still on the plate, the plate not pushed, and the hand lifted clear of both
  cubes, at once. Success came during the final retract (2 eps).
- One wording. The two cubes may look different (one white, one brown, 2 eps); either goes first.
## Flow
1. Priors: you stand at the dining counter by a stool, facing it; the plate with a cake slice and
   the two small cubes (~2-2.5 cm) lie side by side within reach ahead: no drive was needed (2 eps).
2. Each cube by System1: reach, grasp, lift, carry, lower, release, then one retract at the end;
   every step done at once but one carry, which needed one `continue to` (2 eps).
3. Asked for the white cube, System1 grasped the brown one beside it both times (2 eps): fine, both
   go on the plate; carry the one it holds and name it so.
4. After each grasp: `state().holding`, width near the cube's (1.7-2.8 cm, 2 eps); a narrowing to
   1.3 cm on the lift still placed (2 eps). Before `lower`, the cube must be over bare plate: one
   carry ended over the rim, `continue to carry ...` moved it in (1 ep).
5. The second cube on bare plate away from the first: they ended 7-11 cm apart (2 eps). A cube on
   the other cube or on the cake does not count.
## Common failures and fixes
- A cube dropped on the counter (not seen here): `robot.measure(('left', (x, y)))`, then from above
  at pitch 90, open, down to its `.on_z`, close; then give System1 the lift.
## Typical step costs
- Horizon 900. Successes 532 and 564 (2 eps): a cube 248-300 (reach 69-87, grasp 33-54, lift 25-32,
  carry 40-59, lower 38-43, release 30-32), final retract ~15. Keep 300 for the second cube.
