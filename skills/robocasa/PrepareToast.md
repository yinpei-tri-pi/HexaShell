# PrepareToast

## Judging
- Done when the bread lies on the cutting board near its middle, the jam stands on the bare
  counter (not on the board), the board still on the counter, EVERY door of the cabinet shut
  flush, and the hand well away from the bread, all at once. It fired on the last door push (2 eps).
- One variant. The cabinet by the toaster starts open: one door (1 ep) or a pair (1 ep). A door
  even slightly ajar counts as open.
- Still running at the end: a door not quite flush (most likely), or the bread near the board's
  edge.

## Flow
1. Priors: the open wall cabinet is ahead; the bread and the jam side by side at the front of its
   bottom shelf, 1.42-1.5 m high, 0.52-0.58 m ahead; the board on the counter below, 0.4-0.47 m
   ahead, a knife and the toaster beside it (2 eps). Bread and jam need no drive (2 eps).
2. Bread first, by System1 (2 eps): reach (one `continue to` each time; in 1 ep it ended at the
   jam: measure the bread in the wrist picture, the open hand 12 cm in front of it and 2.5 cm
   above its centre, then in to the centre), grasp, lift, carry (one `continue to` each time;
   still over the board's edge in 1 ep: `robot.goto((cx - 0.01, cy, 1.03))` at the carry's
   angles, (cx, cy) the board's measured centre), lower, release, retract.
3. Jam by System1 (2 eps): reach (one `continue to` each time), grasp, lift, carry to bare
   counter beside the board (not over the board or the knife), lower (one `continue to` in 1 ep),
   release, retract. In 1 ep it tipped over on the shelf as the bread came out; System1 still
   grasped and placed it.
4. A pair of doors (1 ep, 485 steps, no drive): System1's `reach to the right cabinet door
   handle` stopped below the handle at the door's free edge (2 tries); `push the right cabinet
   door closed` from there shut it flush; then `reach to the left cabinet door`, `push the left
   cabinet door closed`: success.
5. One door (1 ep): opened, it stood beside the base, its handle 0.1 m behind the base's point;
   System1's reach from the start stopped at a joint limit (138 steps). Back 0.4 m first, then
   sideways 0.3 m toward the door, facing the cabinet; then the reach.
6. A door left part open: base square in front of the cabinet's middle, 0.15 m further back than
   the start (1 ep); System1's reach (closed hand on the door's face) and push made it nearly
   flush; a level straight push 7 cm further in, `robot.goto(by=(0.067, 0, 0))`, shut it (1 ep).
   As in ArrangeTea: base 0.45-0.65 m back from the doors' middle; closed, level, yaw 0, to 10-23
   cm out, then straight in to 1-5 cm past their front.

## Verified parameters
- System1's holds (2 eps): bread 5.3-6.9 cm, jam 5.9-6.3 cm; none slipped.

## Common failures and fixes
- One door: System1 grasped the handle and pushed; the handle slipped, the door stopped most of
  the way shut, and the hand ended stretched out low at the counter; `robot.home()` was BLOCKED
  and freeing the arm cost ~250 steps (1 ep). Push with the hand on the door's outer face near its
  free edge, from in front of the cabinet, not by the handle from the side.

## Typical step costs
- Horizon 3750. Successes 1557 and 1990 (2 eps): bread ~500, jam 510-575, doors 485 (a pair) and
  970 (one door, with the detour above). Plan ~1600.
