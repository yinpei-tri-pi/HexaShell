# ResetCabinetDoors

## Judging
- Done when every leaf of the 2-3 open cabinets is fully shut; a pair counts only with both
  leaves in. It ended by itself the moment the last leaf shut, during a push (2 eps).
- All were upper wall cabinets, 5-6 open leaves on 2-3 walls (2 eps): one in front of you, others
  1-2 m along the wall, round a corner, or across the kitchen behind you (1 ep).
- Still running: a leaf 1-2 cm proud at its free edge still counts as open (ep1 hunted ~450 steps
  for one System1 had left ajar at step 339), or a cabinet not found yet.

## Flow
1. Open upper leaves stand out into the room at 1.4-1.6 m, often cut off at the top of 'left'
   and 'right'; from 1-1.4 m back the whole upper row showed (2 eps). After the cabinet in front
   of you, back off and look along the wall both ways; still running after all you saw, turn
   round (`robot.drive(turn=90)`, look, twice): the last one was across the kitchen (1 ep).
2. Per cabinet: base square to its front (heading = facing it), 0.5-0.6 m from the front line, in
   front of the leaf (2 eps). Then System1: `reach to the right cabinet door`, `push the right
   cabinet door closed` (often one `continue to`), `retract the arm from the right cabinet door`;
   the other leaf the same. Fingers on the outer face, no grasp: it shut 6 of 10 leaves (2 eps),
   2 stayed 1-2 cm proud, 2 failed at a corner (step 4).
3. Check each leaf before leaving it: `robot.to_world` at handle height near its free edge, near
   its hinge and on the closed fronts beside it. Shut fronts read the same depth within a few mm
   (2 eps); 1 cm out is open: press it (step 5).
4. Leaves of two cabinets meeting handle to handle in a corner (1 ep): close the one in front
   first, from a base square to its own cabinet. System1 pushing from the corner's bisector
   shoved both leaves together (2 tries, ~600 steps lost).
5. By hand, closed fingers on the flat face just hinge-side of the handle, never on it:
   - nearly shut: a press straight into the front until `short of target` (the frame);
   - wide open: `robot.push_arc(hinge, -angle, push=<into the face>, press=0.04, tilt=0)` for a
     right-hinged leaf (left: +angle), angle = how far it stands open; hinge = (the front line's
     x, the hinge edge's y, handle height). A leaf closes by swinging its free edge back to the
     front line: push its outer (handle) face.
6. Between cabinets: arm retracted, base 0.7-0.9 m off the counter. Open leaves, a side counter
   and a corner stopped the base 5 times (2 eps): back straight out, then turn.

## Verified parameters
- Press (3 presses, 1 ep; base heading 0 here, turn the offsets with the heading):
  `f = robot.to_world(cam, (x, y)).xyz` on the face; `robot.goto(f, by=(-0.04, 0, 0), pitch=5,
  yaw=0, grip='close')`; `robot.goto(f, by=(0.03, 0, 0), speed=0.08)`: stopped short, shut
  (pitch 4-21, yaw square to the front, 7-23 steps).
- push_arc on two right-hinged leaves (mirror for a left one), from fingers 5-6 cm in front of
  the face, pitch 0, yaw 26-30 toward it: 39 and 55 degrees both went "all the way", shut (104
  steps each, 1 ep).

## Common failures and fixes
- Grasping the handle cost ~1000 steps on one leaf and ~500 on another (1 ep): the held leaf
  bound, stalled at an elbow stop, once was pushed toward its open stop; a drive `about=` its
  hinge was BLOCKED partway (2 tries). Push the face instead.

## Typical step costs
- Horizon 3300. 2775 and 2559 (2 eps). A clean leaf by System1 ~200 (reach 70-110, push 40-65,
  +20-55 continue, retract 45-65); press ~50-60; push_arc with set-up ~140; drives 30-110. Lost:
  corner ~600, held handles 500-1000, the late hunt ~450. Plan ~1800 for 6 leaves.
