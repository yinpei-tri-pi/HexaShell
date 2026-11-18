<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 5 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the blender lid` - S1 (24 of 24)
2. `grasp the blender lid` - S1 (25 of 28); failed, `grasp the blender lid again` did it 3 of 3 times
3. `lift the blender lid` - S1 (8 of 8)
4. `carry the lid to the blender pitcher` - S1 (7 of 8)
5. `lower the lid onto the blender pitcher` - S1 (9 of 9)
6. `release the lid` - S1 (14 of 14)
7. `retract the arm` - S1 (28 of 29)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the blender lid')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the blender lid`; failed - `reach for the blender lid again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the blender lid`, `reach to the blender lid`, `reach toward the blender lid`, `reach for the blender lid on the counter`, `reach for the right blender pitcher`, `reach to the blender pitcher handle`, `reach to the blender lid on the counter`, `reach to the blender lid on the scale`
- grasp: `grasp the blender lid`, `grasp the lid`, `grasp the blender lid handle`, `grasp the blender pitcher handle`, `grasp the blender handle`, `grasp the pitcher handle`, `grasp the right blender pitcher`, `grasp the lid's handle`
- push: `push the cabinet left door closed`
- lift: `lift the blender lid`, `lift the lid`, `lift the blender lid off the counter`, `lift the blender pitcher`, `lift the lid off the right blender`
- carry: `carry the lid to the blender pitcher`, `carry the blender lid to the blender pitcher`, `carry the lid to the top of the blender pitcher`, `move to the cabinet left door`, `move the blender pitcher away`, `carry the blender pitcher to the left`
- lower / release: `release the blender lid`, `lower the lid onto the blender pitcher`, `release the lid`, `lower the blender lid onto the blender pitcher`, `lower the lid onto the pitcher`, `lower the lid onto the top of the blender pitcher`, `release the lid on the blender pitcher`, `release the lid on top of the blender pitcher`
- press: `press the lid securely onto the pitcher`, `press the lid down to secure it`, `press the lid firmly onto the top of the blender pitcher`, `press the lid firmly onto the pitcher`, `press the lid down onto the blender pitcher`, `press the lid down onto the left blender pitcher`
- retract: `retract the arm`, `retract the arm from the blender`, `retract the arm from the blender pitcher`, `retract the arm away from the blender pitcher`, `retract the arm from the cabinet door`, `retract the arm from the left blender pitcher`, `retract the arm from the left blender`
- navigate: `reposition the base to the right`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
