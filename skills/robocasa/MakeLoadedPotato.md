# MakeLoadedPotato
## Judging
- Done when the potato, the cheese and the condiment all rest on the cutting board itself and the hand
  has backed well away from all three, at once. Each must lie near the board's middle: set them close
  together around its centre, touching the board, not out at its ends, over an edge or on each other.
- The microwave door may stay open. The condiment varies: a bottle (mustard, ketchup, oil, syrup), a
  jar or a shaker; it and the cheese start on the counter by the board.
- Still running after the last release: the hand still close to an item (success fired on the final
  `retract the arm from the cutting board`, 2 eps), or an item off the board's middle.
## Flow
1. Priors: the base starts square before the closed microwave (on a counter, or over the stove); the
   potato lies on a plate inside. The board was ~1 m and ~1.7 m to the side (2 eps), often out of view.
2. Door and potato by System1 (2 eps): reach, grasp the handle (one closed on nothing: `again` held),
   pull open; `reach to the potato in the microwave`, grasp (6.0-7.2 cm), `lift the potato out of the
   microwave` (it came out in that step, 1 ep).
3. To the board, arm in: microwave doors hinge on the left and stand open toward the robot. Board on
   the right: straight sideways drives (0.95 + 0.77 m, 1 ep). Board on the door's side: after backing
   only 0.3 m, the potato hit the door's lower edge on the sideways drive, the gap shrank 5.9 -> 4.7 cm
   (1 ep). Back ~0.55 m first (as in WaffleReheat), then sideways, then forward.
4. Stand with the board's middle ~0.5 m ahead, within 0.15 m to the side (2 eps): System1 reaches the
   board and all three items from there.
5. Potato: carry, lower, release. System1's lower stopped high once; after one `continue to` still
   8 cm up: by hand, `robot.goto` straight down until short of target (1 ep). Set it just beside the
   centre, leaving room for the other two.
6. Snag: after the release the potato rose with the open fingers, twice (1 ep, ~200 steps). Lower it
   back onto the board, turn the open hand's yaw ~60 degrees while it rests, then straight up 12 cm:
   freed (1 ep). Look after every retract.
7. Cheese and condiment by System1: 4 of 4 grasps (cheese 5.2 cm, shaker 4.4 cm; a jar by its lid),
   2 eps. Name the spot: `carry the cheese to the cutting board beside the potato`. The condiment's
   carry once stopped over bare counter past the board: `carry ... again` fixed it (1 ep).
## Common failures and fixes
- Lowering the slipping potato onto the counter near the open door: BLOCKED, the base pushed (1 ep).
  Drive clear of the door first, then set it down on the board.
## Typical step costs
- Horizon 3000. Wins at 1704 and 1981 (2 eps): door 300-480, potato out 180-260, drives and potato on
  the board ~320 (+200 for the snag), cheese 380-400, condiment 340-450. Plan for ~2000.
