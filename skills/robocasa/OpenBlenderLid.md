# OpenBlenderLid

## Judging
- Done when the lid lies on bare counter by itself and the hand is well away from it. On the
  blender's base, a board, a plate or another item, or on the floor, it does not count. It ended
  during the release in 2 of 2.

## Flow
1. Priors: the blender stands straight ahead, the lid's raised middle ~0.33 m ahead of the base and
   1.37-1.39 m up, free counter to its right (2 eps). Choose the landing spot on bare counter
   beside it before the pick, clear of the base and of other things.
2. System1 did every step in 2 of 2, one turn each: `reach to the blender lid`, `grasp the blender
   lid` (on the raised middle at pitch 75-80, closed on 6.0-6.1 cm), `lift the blender lid` (up ~7
   cm and back toward the base), `carry the blender lid to the counter`, `lower the blender lid to the
   counter` (down to ~1.0 m, 0.35-0.47 m right of its start), `release the blender lid` (2 eps).
3. Name the spot in the carry and lower words when there is a choice ("... to the counter to the
   right of the blender"), and look after the carry: the lid over bare counter, not over the base.
4. Not ended after the release: look. Hand still close: `retract the arm`, or
   `robot.goto(by=(-0.10, 0, 0.15))`. Lid on an item or tipped against the base: grasp it again and
   set it on bare counter.
5. Grasp by hand (CloseBlenderLid, 17 eps): pitch 90, yaw 0, open, 10 cm over the knob, down to its
   top - 0.008, close, `robot.goto(by=(0, 0, 0.03))`, read the Grip. Then straight up 10 cm before
   any sideways move: low moves near the jar hit it (CloseBlenderLid, 6 eps).

## Common failures and fixes
- None in the pilot. The jar is clear or dark and `measure`/`find` may miss it (CloseBlenderLid):
  use `robot.to_world` on the lid's rim.

## Typical step costs
- Horizon 450. 268 and 280 steps, six System1 turns (2 eps): reach 90-96, grasp 29-39, lift 38-41,
  carry 41-46, lower 38, release 25-27.
