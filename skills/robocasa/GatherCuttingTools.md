# GatherCuttingTools
## Judging
- Done when the knife AND the peeler both lie on the cutting board, each with its middle (the
  middle of its whole length, not where you held it) well inside the board toward its centre,
  each lying on the board itself, and the hand has moved well away from the board, at once. It
  fired in the final `retract the arm from the cutting board` (2 eps). The drawer may stay open.
- "the drawer on the left / right" = the closed top drawer beside the base on that side, right
  under the board (2 eps; as in OpenDrawer).
- Still running: a tool's middle near the board's edge or off it; the hand still over the board.
## Flow
1. Priors (2 eps): the drawer's handle 0.55-0.67 m to that side, 0.24-0.29 m ahead, ~0.77-0.79 m
   high (a bar, 1 ep; a round knob, 1 ep); the board (~27 x 19 cm) on the counter just above it;
   the knife and the peeler lie at the drawer's front.
2. Stance: drive so the handle is straight ahead, 0.47-0.48 m off (40-44 steps, 2 eps). From
   there the arm reached the drawer, both tools and the board with no other drive (1 ep).
3. Open: System1 reach (one `continue to` once), grasp, pull: a bar 1 of 1, out ~44 cm (1 ep). A
   knob: its grasp closed beside it (1 ep), and re-reaches cost ~390 steps. By hand at a knob:
   `robot.to_world` on its face (x, y, z); pitch 45-55, yaw 0, roll 0, open, to (x + 0.01, y, z);
   close (held 2.1-3.0 cm, 3 grasps); then System1's pull, or `robot.drive(forward=-0.25)` (out
   ~26 cm more, 1 ep). At a bar: the OpenDrawer recipe.
4. Look: both tools wholly out from under the counter top; else pull further first.
5. Each tool: System1 reach, grasp, lift. Read the Grip line before the lift: 2.5-2.8 cm held
   through System1's lift and carry (2 of 2, 1 ep); 0.6 and 2.1 cm fell back into the drawer in
   its lift (1 ep). A narrow hold: open, take it yourself, deeper: pitch 90, yaw = grip_yaw, the
   grasp point at or just under the handle's top (wrist `robot.to_world` on it), close, then
   straight up `robot.goto(by=(0, 0, 0.26))` (held 2.9 cm, 1 ep); low closes held in
   CuttingToolSelection too.
6. Do not press on the drawer: descents that stopped 3-4 cm above its floor (the hand on its
   front, by a knife lying along it) slid it back in, twice (1 ep). For such a knife tilt past
   vertical, pitch 111-113 (the fingertips toward the front, the wrist away), down over its
   handle: reached, held 2.0 cm, lifted straight up at that pitch (1 ep).
7. Carry by System1 `carry the knife to the cutting board`: one `continue to` in 3 of 4 carries
   (2 eps), then lower and release (4 of 4). Put the first along one half of the board, the second
   beside it, both middles near the board's centre line: two side by side fitted (2 eps).
8. System1 `retract the arm from the cutting board`: success came during it (2 eps).
## Verified parameters
- Knob grasps by hand at pitch 45-55, yaw 0, roll 0 held 3 of 3; one slipped in a 0.25 m
  backward drive, the other pulled (1 ep).
- From a base 0.48 m behind the handle the board's centre (0.79 m ahead) was reached by System1's
  carries; a pitch-90 dry run there said "stretched" 5 cm further on (1 ep).
## Common failures and fixes
- Small re-poses at a knob (pitch 12-76, changing the yaw) BLOCKED or stopped short 4-15 cm 7
  times; homing BLOCKED; base back and forth 4 times (1 ep). Use the grasp of step 3 at once.
- A tool dropped back into the drawer stays in reach: measure it again, grasp it by hand (2 tools,
  1 ep).
## Typical step costs
- Horizon 2400. 978 all by System1 (1 ep): stance 40, drawer 250, knife 355, peeler 320, retract
  13. 2198 (1 ep): knob 560, drawer re-pulls ~380, regrasps by hand ~420. Plan ~1100.
