# FreezeBottledWaters
## Judging
- Done when both bottles rest on freezer shelves, each wholly behind the shelf's front edge
  (lying down counted, 1 ep), and the freezer door is fully shut, at once.
- Not counted: a bottle on the door bins, the bottom basket or the compartment floor. One that
  fell to the floor of the compartment could not be reached again: failed (1 ep).
- A door that looks closed may still stand a little open: twice a push System1 judged done left
  a gap that one more push closed (2 eps).
## Flow
1. Priors (2 eps): the base starts at the counter facing the two bottles, 0.33-0.45 m ahead,
   14-15 cm tall. The fridge stands ~1 m to the side: a side-by-side, the freezer one tall
   compartment (left 1 ep, right 1 ep), its door open wide to its outer side; leave the other,
   shut door alone. Shelves at ~0.75, ~1.08 and ~1.39 m (2 eps). Use the middle one.
2. Each bottle by System1: reach, grasp, lift (4 of 4 held, 4.7-5.4 cm; one reach stopped 20 cm
   short: one `continue to`). Then `carry the first bottled water into the freezer`: System1 drove
   the base there itself (2 of 2, 39-55 steps); once it stopped 0.25 m farther back: drive square
   yourself, base 0.4-0.6 m behind the shelf's front edge (`robot.to_world` on it) (3 bottles).
3. The last bit is yours: System1's lowering, `continue to` included, stopped at the front lip
   (3 of 4); the 4th it set at the top shelf's front, lost on the retract. Keep its angles; facing +x:
   `robot.goto((edge_x + 0.12, y, shelf_z + 0.11))`, the grasp point 8-12 cm behind the edge and
   10-13 cm over the shelf for its mid-height hold (3 bottles, 2 eps; 17 steps once). Second
   bottle ~15 cm beside the first (1 ep).
4. BLOCKED with a stretched-arm note, or `short of target` before the edge: hold the arm still and
   `robot.drive(forward=0.10)` (1 ep: 0.115 m carried it 12 cm in at once; before that two System1
   tries and four arm re-aims at other pitches lost ~400 steps against the shelf above).
5. Release by System1, then look: the bottle must stand apart from the fingers. Back the hand out
   level yourself, `robot.goto(by=(-0.15, 0, 0.01))`, look again, then System1 retracts. After a
   release at the front of the top shelf, System1's retract left that bottle on the compartment
   floor, out of reach (1 ep).
6. Second bottle: System1 `go to the bottled water on the counter` (37 steps, 1 ep), then as 2-5.
7. Door, from outside its swing: base back 0.2-0.4 m, then sideways until it is past the door's
   free edge (`robot.to_world` on it), facing the door's outer face (heading turned ~30 deg toward
   it, 1 ep). System1 `reach to the freezer door handle`, `push the freezer door closed`, one
   `continue to`; a last gap: `robot.drive(forward=0.05)` with the hand on the door (fired, 1 ep).
## Verified parameters
- System1's handle grasp, then push from outside the swing: shut in 59 steps (1 ep).
- From beside the door's inner face, System1 lost the handle and stuck at a joint limit: 150
  steps, then ~200 more to back out and go round (1 ep).
## Common failures and fixes
- A bottle gone after the retract: look in the compartment before closing; the door stays open
  until both stand on a shelf. The one on the floor then cost ~1100 steps of tries (1 ep).
- Backing 0.44 m and the slide after it both BLOCKED short (1 ep); System1's reach and push still
  worked from there.
## Typical step costs
- Horizon 3900. Success 1667 (1 ep): first bottle placed by 547, second by 1069, door ~600 (340 of
  it the push from inside the swing). Plan per bottle ~500, door ~250.
