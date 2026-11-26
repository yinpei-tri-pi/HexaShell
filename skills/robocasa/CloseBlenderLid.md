# CloseBlenderLid
## Judging
- Closed = the lid down in the jar's mouth, level, no rim showing anywhere, and the hand well
  away (System1's retract); it ends the moment that holds. Resting on the rim, a few degrees
  tipped, is not closed (Flow 5 tells it).
- Seated, level and the hand well away, it ends by itself. Still running after System1's
  retract: it is not fully home (a rim edge showing, a slight tilt) - Flow 5, then Flow 4.

## Flow
1. System1 does the steps of its table. Its whole pass took 350-460 steps of 900 (13 eps); keep
   the rest for one repair.
2. Lift dropped the lid back on the counter (9 of 30 eps): grasp the knob yourself from straight
   above, the hand's yaw as System1 left it or 0: k = `robot.to_world('wrist', <knob top px>)`,
   `robot.goto(k + (0, 0, 0.08), pitch=90, roll=0, grip='open')`, then down to k - 1 cm,
   `robot.gripper('close')`: closes of 6-8 cm held (6 eps, 40-170 steps), then System1
   `lift the blender lid again`. The fingers stop on the knob's top (too wide): grip 2-3 cm
   off its centre (2 eps). The jar in the way (BLOCKED): first drive the base 0.15 m to the
   lid's side (1 ep). Going for the rim, lip or tab instead cost 400+ steps (2 eps).
3. The mouth's centre C, while the jar is clear: triangulate the rim's left and right edges,
   `robot.to_world('left', (x, y), pair=('right', (x2, y2)))`, C midway; the jar is clear or dark
   and `measure` / `find` miss it.
4. Seat by hand, when System1's lower and one press left it on the rim or tipped: holding the
   knob, `robot.goto(by=(0, 0, 0.04), speed=0.04)`; one level move putting the lid's centre over
   C (the knob is seldom at it); then straight down at `speed=0.02` until it stops (BLOCKED or
   short of target: normal); System1 `release the lid`, `retract the arm` (about 200 steps; 16 eps
   seated it so). Full speed near the rim, or diagonal moves, hit it.
5. Check once, after the retract, no steps: `robot.to_world('wrist', ...)` on 5-6 points of the
   lid's flat top ring (not the knob), fit a plane with numpy: slope over 0.1 = tipped (1 ep:
   0.2, it was). Tipped: grasp the knob (Flow 2), lift 3 cm at `speed=0.03`, move 6-10 mm toward
   the low side, lower and release as in 4 (it then ended, 1 ep). Level but still running: press
   it straight down once more holding the knob (Flow 4), release, retract.

## Common failures and fixes
- The lid fell to the floor in a carry (1 ep): it cannot be picked up there.
- `robot.home()` near the jar: BLOCKED or threw the lid (prior tool); use `robot.goto`.

## Typical step costs
- Successes ended at 473 (System1 but a re-grasp by hand, press included) and 886 (a re-grasp
  and two seats by hand).
