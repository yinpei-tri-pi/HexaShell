# RetrieveIceTray

## Judging
- Done when the ice cube tray rests on the DINING counter (the one with the stools and a glass
  cup, not the counter beside the fridge) and the hand has backed well away from it. The freezer
  door may stay open. It fired during the retract after the release (1 ep).
- The fridge is side by side, both doors shut; the FREEZER is the door with the ice/water dispenser
  (2 of 2 eps; left 1 ep, right 1 ep). The tray lies on the freezer's highest shelf near its front,
  1.35-1.45 m up (2 eps), its long side pointing in (1 ep).
- A tray dropped inside the freezer fell to its bottom, under a shelf, out of reach: lost (1 ep,
  ~1400 steps spent on it). Securing the grasp matters more than anything else here.

## Flow
1. Door: find the dispenser door in the start pictures. System1 `reach to the left freezer door
   handle` (or right: the dispenser's side), grasp, `pull the freezer door open`, once `continue
   to`: wide in 214 steps (1 ep). Its pulls let go after a crack in the other ep (2 tries): then
   close the hand on the bar again and swing with the base: `robot.drive(turn=-60, about=hinge)`
   for a left door (+ for a right one), hinge = the door's outer edge a few cm behind its front,
   `dry_run=True` first: ~80 deg open (1 ep). MakeIceLemonade's recipe for these doors (grip,
   swing, leaving the door), mirrored, is the verified one.
2. Base square in front of the opening: after a swing, back out along its heading until clear of
   the door's free edge, then across at heading 0 (67 steps, 1 ep), then forward until the tray's
   near end is ~0.53-0.54 m ahead (2 eps), the base within ~0.15-0.2 m of the tray's line: 0.29 m
   off, the forearm met the centre divider (1 ep). A drive stopped on the door's edge: slide clear.
3. Grasp by hand (System1: one grasp slipped on its lift, two closed beside it, 2 eps): pinch the
   near end's lip (a corner of it worked), fingers closing up-down. `robot.to_world` on the lip;
   `robot.goto(lip, by=(-0.10, 0, 0), pitch=15, yaw=heading, roll=90, grip='open')`, then straight
   in to the lip at its top edge's height, close: 2.2 cm held (1 ep, pitch 18).
4. `pull the ice cube tray out of the freezer` by System1 (held, came out level, 1 ep). Check
   `holding` and the gap before anything else.
5. Out and over: back the base straight out ~0.8 m clear of both doors (52 steps), turn toward the
   room (43), find the dining counter, `robot.to_world` on its edge and top, drive to face it
   ~0.45 m from its edge (53) (1 ep). System1: carry, lower (+ one `continue to`), release, retract.

## Verified parameters
- Tray 0.24 x 0.14 x 0.06 m in 2 views; dining counter top ~0.92 m, its edge ~1.2 m behind and to
  the right of the freezer stance (1 ep). System1's release ran its budget but let go (1 ep).

## Common failures and fixes
- The model moved System1's correct reach (dispenser bar) to the other door's bar: that door was
  the fridge; opening and searching it cost ~700 steps (1 ep). Trust the dispenser.
- System1's own tray grasp at pitch 45, roll ~85 closed at 5.2 cm; its lift then pulled the hand
  57 cm back and the tray fell (1 ep). Grasp by hand as in 3.
- After letting go of the bar with the arm in the door's swing, drives and `home()` were BLOCKED
  (1 ep, ~100 steps): back the hand out along its pointing direction first.

## Typical step costs
- Horizon 2550. Success 2088 (1 ep), ~700 of it on the wrong door and ~370 on grasp misses. Plan:
  door 300-450, stance 100, grasp 150, out and to the counter 200, place and retract 280: ~1150.
