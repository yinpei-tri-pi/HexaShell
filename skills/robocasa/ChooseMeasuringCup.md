# ChooseMeasuringCup

## Judging
- Done when the cup the task names (the smaller or the larger) rests on the counter top the drawer is
  built into (right above it, or along the same run: 0.8 m to the side counted, 1 ep), the OTHER cup
  is not on that counter (leave it in the drawer), and the hand is well away from the placed cup, at
  once. Success fired in the retract after the release (2 eps).
- The drawer may stay open; closing it is not needed.
- "left drawer" / "right drawer": the top drawer right beside the base on that side (as in
  OpenDrawer): its handle 0.42 m to the right (1 ep), 0.73 m to the left (1 ep); a drawer on the
  other side also showed (1 ep).
- The two cups are the same model, one about twice the other's size, lying side by side in the
  drawer; which side is random (the smaller lay on the right in 2 eps).
- Still running: the cup still held or the hand close to it.

## Flow
1. `robot.to_world` on the handle bar: (hx, hy, hz). `robot.drive(to=(hx - 0.47, hy), heading=0)`:
   square in front of it, in line (2 eps, 33-48 steps). Then System1: reach to the handle, grasp,
   pull the drawer open, release the handle (2 eps; the drawer came ~34 cm out).
2. System1 `reach to the smaller measuring cup` put the hand above the named cup (2 of 2, 103 steps
   each). Check in the wrist picture that it is that one, not the other.
3. Grasp it yourself (System1's grasp: 1 slipped out on the lift, 1 closed on nothing). In the wrist
   picture `robot.to_world('wrist', (x, y))` on the handle close to where it joins the cup: its top
   height z. `robot.goto((x, y, z + 0.10), pitch=90, yaw=a, roll=0, grip='open')`, `a` the handle's
   own direction in degrees from x (a handle lying along x: 0; the pads then close across it), then
   `robot.goto((x, y, z - 0.003))`, `robot.gripper('close')`.
4. System1 `lift the smaller measuring cup` (held 2 of 2 after your grasp); check the other cup stayed.
5. The counter top right above the drawer was in reach from that base (1 ep: carry 38, lower 48,
   release 38 steps). If you backed the base off, drive sideways clear of the open drawer, then
   forward to a clear patch of the same counter (1 ep: 0.8 m sideways and 0.32 m in, 79 steps).
6. System1: carry to the counter, lower, release, retract; the retract ended the episode (2 eps).

## Verified parameters
- Handle grasps: pitch 90, yaw -17 and -43 (a handle lying at about -45 degrees), the grasp point at
  the handle's top or 0.3 cm under it: closed 1.7 and 4.0 cm, both held through the lift, carry and
  lowering (2 eps).
- Grasp points 0.34 and 0.40 m ahead of the base worked (2 eps).

## Common failures and fixes
- After System1's missed grasp the hand sat 5 cm over the handle at pitch 80; a move straight onto it
  stopped 5 cm short and tilted the cup, the lift after it stopped with the elbow fully bent, and
  `robot.home()` was BLOCKED (1 ep, ~150 steps). Go up first to 10 cm over the handle at pitch 90
  (`dry_run=True`; if it says "from home", home first), then straight down.
- Backing the base 0.15 m with the hand over the drawer front dragged the drawer 13 cm further out,
  the cup with it (1 ep): measure the handle again after any base move.

## Typical step costs
- Horizon 1800. Successes at 778 and 962 (2 eps): drive 33-48; reach the handle to drawer open
  273-284; cup reach 103; your grasp 39-150 (after System1's failed one, 70-91); lift 38-58; carry,
  lower and release 124-133; retract 27-35. Plan ~800.
