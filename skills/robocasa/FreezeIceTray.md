# FreezeIceTray
## Judging
- Done when the ice cube tray lies on a freezer shelf, wholly inside behind its front edge (not on
  the door bins, the bottom basket or the floor), and the freezer door is fully shut, at once.
- Both pilot runs failed the same way: the tray slipped out during a drive at the freezer and
  ended leaning on its foot, its top edge 0.22-0.28 m up; no pose grasped it there (2 eps, 500 and
  1000 steps of tries). The hold on the way is the task: a tray on the floor is lost, stop trying.
## Flow
1. Priors (2 eps): the tray lies on the counter by the sink ~0.45 m ahead, its long side pointing
   away from the base: 25-26 cm long, 9-10 cm wide (wider than the open fingers), 3-5 cm high.
   The fridge was behind the base both times (2.5 m and 6 m away): a side-by-side, the freezer
   the left tall compartment, its door open. Shelves ~0.75, ~1.08, ~1.38 m (2 eps).
2. Find the freezer, hand empty: `robot.drive(forward=-0.5)`, then turn 90 at a time and look (a
   turn by the counter BLOCKED, 1 ep); or System1 `search for the freezer` (106 steps, found it,
   1 ep; `go to the freezer` with it out of view went to the sink twice, 1 ep). `robot.to_world`
   on its shelf edge, plan straight legs down open aisles, turn back to the tray. Driving there
   and back empty cost 440 and 783 steps (2 eps).
3. System1 reach (137-141 steps), grasp, lift (2 of 2 held). Its grasp pinches one long side
   near the near end. Compare `robot.state()` after the lift with the Grip at the close: 6.9 cm
   at the close, 5.0 after the lift (1 ep) - that tray fell later. Narrowed ~1 cm or more: lower
   it back onto the counter, open, and grasp again nearer the middle of the long side (untested).
4. Carry with the arm as System1 left it: no `home()`, no hand turn. Drive in legs and
   `print(robot.state())` after each. The gap shrank on every leg (3.7 -> 3.5 -> 3.3 and
   5.0 -> 4.5 -> 3.7 cm, 2 eps); the tray fell on the last short leg at the freezer both times
   (a 0.45 m forward drive; a 90 deg turn with a slide, repeated after a refusal as slipping).
   Gap down ~1 cm, or a refused drive: set it on the nearest counter and grasp again before the
   last leg (untested). Fewest legs, turns early and far from the freezer.
5. Last leg straight: base square to the open compartment, 0.4-0.6 m behind the middle shelf's
   front edge (as in FreezeBottledWaters). System1 `carry the ice cube tray into the freezer`; if
   it stops at the lip, by hand: tray level just over the shelf, its near end well past the
   front edge, lowered to 1-2 cm above it (untested). Release, look (flat, wholly inside), back
   the hand out straight.
6. Door: back the base straight out ~0.5 m (1 ep), System1 `reach to the freezer door handle`
   (once it took the fridge's other handle, 1 ep: check), `push the freezer door closed`, one
   `continue to`: shut (1 ep, 241 steps, with a System1 grasp of the handle before the push).
## Verified parameters
- System1's grasps: 3.9 and 6.9 cm, hand pitch 54-58, roll 65-91 (2 eps); its lift 74-80 steps.
- Drives ~55 steps per metre; a 3.95 m straight leg 208 steps (1 ep).
## Common failures and fixes
- Floor recovery after the drop: dozens of dry runs, wrists BLOCKED on the open door and the
  sill, a base nudge to stand the tray up (2 eps): none reached it.
## Typical step costs
- Horizon 2400. No success. Plan: find the freezer 100-200, grasp and lift ~250, carry ~55 a
  metre plus checks, a regrasp ~150, placing 150-250, door ~250.
