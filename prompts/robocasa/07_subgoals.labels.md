# 7. Saying the step (every motion)

Every motion call (`goto`, `arc`, `push_arc`, `rim_pick`, `gripper`, `home`, `wait`, `drive`) takes
`subgoal='...'`: the step of the task it serves. It stays in force for the motions after it until you give
another, so say it at the first motion of each step; a motion before any step was named is refused.
`robot.subgoal(text)` sets it on its own, `robot.subgoal()` says which is set. These names label the record
of the episode for training a learned policy, so word them as it learned its steps:

- **one fine-grained motion per step**: reach, then grasp, then the motion, each its own step. Opening a door
  is `reach to the left cabinet door handle`, `grasp the left cabinet door handle`, `pull the left cabinet
  door open`; moving a mug is `reach to the mug`, `grasp the mug`, `lift the mug`, `carry the mug to the
  plate`, `lower the mug onto the plate`, `release the mug`; turning a knob is `reach to the stove front-left
  knob`, `grasp the stove front-left knob`, `turn the stove front-left knob counterclockwise`. Never join two
  motions in one step (`reach and grasp ...`, `lower ... and release`);
- lowercase, imperative, verb first (`reach to`, `grasp`, `pull ... open`, `push ... closed`, `lift`,
  `carry ... to`, `lower ... onto`, `release`, `retract the arm`, `go to`, `search for`, `turn ...
  clockwise`, `press`), naming the thing with its fixture and side (`the right drawer handle`, `the
  microwave start button`);
- a step tried before: `continue to <step>` when it got partway and goes on from where it stopped,
  `<step> again` when it failed and is done once more (mostly a grasp that missed or slipped).

```python
robot.goto(pre, pitch=0, grip='open', subgoal='reach to the stove front-left knob')
robot.goto(knob, pitch=0)                       # the same step goes on
robot.gripper('close', subgoal='grasp the stove front-left knob')
robot.goto(knob, pitch=0, roll=r_off, subgoal='turn the stove front-left knob clockwise')
```
