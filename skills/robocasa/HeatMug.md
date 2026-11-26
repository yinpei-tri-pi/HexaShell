# HeatMug
## Judging
- Done when the mug stands wholly inside the microwave, the door is pushed fully shut and the hand is
  away from the mug, at once. The oven need not be turned on.
- The microwave starts OPEN, its door swung out on the left. Open nothing: a toaster oven (wire rack,
  two dials, drop-down door) may stand ahead of the robot; opening and shutting it by mistake cost
  ~250 steps (1 ep).
- Still running: the door a few cm ajar (System1's push left it so; one `continue to` shut it, 1 ep),
  or the mug's rim out past the front.
## Flow
1. Priors: the base starts facing the mug on the counter, the microwave beside it: a wall unit
   ~0.5-0.75 m to the left (1 ep) or over the stove, its floor ~1.4 m high (1 ep). Find its keypad and
   open door in the start pictures before moving.
2. Reach by hand (System1's went to a peeler, 1 ep): `m = robot.measure('mug')`; pre-pose 7-8 cm
   behind and 3-4 cm above its body's middle, pitch 25-35, yaw 0-12, grip='open'; then into the
   body's middle. If the grasp pinches the rim (under 2 cm), open and `robot.gripper('close')`
   yourself at mid-body: 6.9-7.0 cm held (2 grasps, 1 ep). System1's own reach and grasp took the
   handle (1.4-1.6 cm) and it held through the drive and the insert (1 ep).
3. Lift, arm in, then stand square to the opening: base centre 0.12-0.15 m right of where the mug
   will stand, ~0.5 m behind it, right of the open door (2 eps; as in SteamInMicrowave).
4. Counter or wall unit: System1 carried, lowered, released and retracted (1 ep, 345 steps). Over the
   stove its carry rolled the mug under the lip (2 tries, 200 steps). By hand, body grasp, pitch 25,
   yaw 8: lift till the mug's bottom clears the lip (grasp point 1.515 for a floor at 1.41), straight
   in to ~0.25 m past the front, lower until short of target, open, straight back out 0.25 m (1 ep,
   ~130 steps). Set it mid-turntable, not at the front edge.
5. Door: System1's `reach to the microwave door` put the hand outside its free edge; `push the
   microwave door closed` swung it nearly shut; `continue to push the microwave door closed`: SUCCESS
   (1 ep, 240 steps). By hand: round the free edge from outside, as in WaffleReheat step 6.
## Common failures and fixes
- Over-the-stove oven, mug brought in from the door's side: the forearm hit the open door's edge
  (BLOCKED 6 times) and the carries swung the door part-way over the opening (1 ep, ~450 steps). Come
  in from the right of the door. Door in the way: set the mug down, closed fingers on the door's
  inside face, `robot.drive(turn=-50, about=hinge)` swung it wide again (1 ep).
- Pushing that door shut from below its bottom edge: BLOCKED, out of steps (1 ep).
- Elbow "fully bent" (too close in) at the mug: `robot.drive(forward=-0.1)` first (1 ep).
## Typical step costs
- Horizon 1800. Win at 965 (1 ep): looks and drives 150, mug 230, insert and retract 345, door 240.
  The loss spent ~600 on the insert past the door and ran out closing it. Plan: mug 300, drive 100,
  insert 400, door 400.
