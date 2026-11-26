# PortionInTupperware

## Judging
- Done when EACH container holds exactly one cooked food and one vegetable from the plate, each
  resting inside it (well in from the walls, not across a rim, not only on the other item), and
  the hand is well away from all four, at once. It fired during the retract after the fourth
  release (2 eps).
- The plate holds two cooked foods (seen: hot dogs, a corn dog, a hot dog with ketchup) and two
  vegetables (seen: a cucumber, a bell pepper, round green ones). Both cooked foods in one
  container fail: decide before the first reach which pair goes where, and count after each release.
- Still running: a pair mixed up, an item on a rim, or the hand still near.

## Flow
1. Priors: you face the dining counter, the large plate 0.35-0.7 m ahead. The two containers are
   large open boxes (one deep, one shallow in 1 ep): beside the plate left and right (1 ep), or
   behind it, 0.75-0.85 m ahead (1 ep). Aim with `robot.to_world` on a container's floor (1 ep);
   in PackIdenticalLunches 'tupperware' found none and clear ones measured flat.
2. Each item: S1 reach, grasp, lift, carry, lower, release; no base moves were needed beside the
   plate (1 ep). Check the reach: 2 of 8 went to the neighbour (a nearer cucumber; the other hot
   dog) (2 eps); a wrong cooked food is fine if the pairs still work out, else a short `goto`
   over the right one, then S1's grasp.
3. Grasp: 7 of 8 at once (4.1-6.4 cm). A corn dog closed to 0.8 cm, a pinch on its top: open,
   then S1 `grasp the corn dog lower on its body again` held at 2.8 cm (1 ep).
4. Carry to a container behind the plate: S1 stopped over its near rim 4 of 4 times (1 ep); one
   `continue to carry ...` brought 3 over the floor. Once the container's middle was out of reach
   (NOT executed, 12.6 cm short): `robot.drive(forward=0.1, left=0.1)` with the item held, then
   S1's lower (1 ep). Lower only with the item over the floor, clear of the walls.
5. Lower and release: put the second item beside the first. S1's lower let go of one hot dog
   early; it landed inside (1 ep). After the fourth release, S1 `retract the arm from the right
   tupperware container`.

## Verified parameters
- Every lift and carry held (8 of 8, holds 2.8-6.4 cm, 2 eps); the base drive of 0.14 m with a hot
  dog held cost 17 steps (1 ep).

## Common failures and fixes
- None lost an item (2 eps). Steps went on continues for the far container (27-39 each) and on
  wrong-item reaches: look at the wrist picture after each reach and after each carry.

## Typical step costs
- Horizon 1950; successes at 1090 and 1250 (2 eps). Per item 240-345 (S1 reach 70-94, grasp
  27-51, lift 21-45, carry 38-48, lower 23-48, release 29-48). Plan ~1200.
