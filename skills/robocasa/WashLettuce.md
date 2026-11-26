# WashLettuce
## Judging
- Done once the lettuce has been under the running stream for a while, its middle right under the
  stream, below the outlet: held in the colander, lying in it or in the basin all counted. Water:
  the lever's top tipped well over to the robot's RIGHT; it stays on; a blue column shows.
## Flow
1. Priors: the lever, a thin stick beside the spout, is ~0.65-0.85 m ahead; the lettuce sits in a
   colander beside the sink. Do not drive forward. Water first, then the colander under the stream
   you can see (30 eps).
2. Before System1's reach, `to_world` the lever's top in the right AND left camera (not a pixel on
   the spout or the wall). System1's turn put the water on in 12 of 30 eps. If not, only these:
   - **Fingers still closed on the stick** (`holding`): from there `robot.arc(c, 40-48, axis='x')`,
     c the pivot, 2-4 cm to the robot's left of the hand and 3-6 cm below it: water on in 6 of 9
     eps, even where it stopped short or BLOCKED. Look first.
   - **Hand open or closed on nothing** (9 of 30 eps), or the arc did not take: the top has often
     moved 1-5 cm back toward the wall. Back out ~10-13 cm, re-measure it (zoomed), then pitch=0,
     yaw=20, roll=180, grip='open': `robot.goto((x - 0.096, y - 0.058, z - 0.013), ...)`, then
     `robot.goto((x + 0.017, y - 0.017, z - 0.013), ..., speed=0.08)`. **Push only if that move
     reached its target** ('at ... ±N mm'): `robot.push_arc((x, y + 0.01, z - 0.07), 60, axis='x',
     push=(0.34, -0.94, 0), press=0.05, tilt=0)`, whatever way it stops. From the top as it is now:
     water on 10 of 10; all 5 from elsewhere failed (an old top, mid-stick, no contact move).
     Stopped short: back out, re-measure, redo both moves. Stick over 0.20 m right or 0.15 m left of
     the hand: arm retracted, `robot.drive(left=...)` to put it ~0.10 m right of the hand (2 eps).
   - Nothing else (from above, from the side, other arcs, pulls): 25-37 such cells cost 840-1030
     steps in 3 eps, all out of steps. Last resort (2 eps): closed fingertips just left of the top,
     pressed right and a little down.
   Fingers still on the stick: `robot.gripper('open')` before the retract (a retract holding it
   shut the water off, 1 ep).
3. Colander: drive sideways, heading kept, until it is ~0.4-0.5 m straight ahead. By hand (3 eps):
   pitch 90, yaw ±90, on the near rim away from the lettuce, one finger inside, ~2 cm below the
   top; held at 2.9-5.3 cm (4 of 4). Back to the sink the same way, the stream ~0.4-0.5 m ahead;
   check `holding` (2 of 22 drives dropped it).
4. Stream missing the lettuce after System1's carry: measure both, move the held colander level by
   that offset and a few cm down into the basin **at `robot.state().angles`** (without them the hand
   rolled and tipped it, 3 eps), then `robot.wait(50-100)`. BLOCKED: up 2-3 cm, slide. Never let go.
## Verified parameters
- Rim holds of 1.6-5.4 cm came through the lift, the drives and System1's carry (20 eps).
## Common failures and fixes
- Lettuce loose in the basin (colander let go 2 eps, dropped 3): lifting it by hand slipped 7 of 9
  times, ~600-700 steps each. Push it under the stream with the closed hand low behind it (1 ep),
  or grasp the colander's rim and slide it (1 ep).
## Typical step costs
- Horizon 1650. Success 709-1587 (26 eps). Water on by ~250-330 (System1 or the arc) or ~440-790
  (the push), then ~380-560 more. The 3 that ran out had water only at ~1090-1290.
