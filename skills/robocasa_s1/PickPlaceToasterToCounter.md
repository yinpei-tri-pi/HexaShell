<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 27 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (8 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the toast in the toaster` - S1 (20 of 21)
2. `grasp the toast` - YOU (System1 27 of 50); failed, `grasp the toast again` did it 25 of 25 times
3. `lift the toast` - S1 (as part of 'lift and carry the toast to the plate on the left': 8 of 8)
4. `carry the toast to the plate on the left` - S1 (as part of 'lift and carry the toast to the plate on the left': 8 of 8)
5. `lower the toast to the plate` - S1 (21 of 21)
6. `release the toast on the plate` - S1 (20 of 20)
7. `retract the arm from the plate` - S1 (21 of 22)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the toast in the toaster')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the toast in the toaster`; failed - `reach to the toast in the toaster again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the toast in the toaster`, `reach toward the toast`, `reach to the toast`, `reach toward the toasted item`, `reach for the toast in the toaster`, `reach to the toasted item in the toaster`, `reach for the toasted item`, `reach for the toast`
- grasp: `grasp the toast`, `grasp the toasted item`, `close the gripper on the toasted item`
- lift: `lift the toast out of the toaster`, `lift the toasted item out of the toaster`, `lift the toasted item`, `lift the toast`, `lift the toasted item out of the toaster toward the plate`
- carry: `carry the toast to the plate`, `carry the toasted item to the plate`, `carry the toast to the left plate`, `carry the toast to the blue plate`, `carry the toast to the right plate`, `carry the toasted item to the plate on the left`, `carry the toast to the plate on the right`, `carry the toast to the plate on the left`
- lower / release: `release the toast onto the plate`, `lower the toast to the plate`, `release the toast on the plate`, `release the toasted item`, `release the toasted item onto the plate`, `lower the toasted item onto the plate`, `lower the toast onto the plate`, `release the toasted item on the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm away from the plate`, `retract the arm from the left plate`, `retract the arm from the plate on the left`, `retract the arm from the plate on the right`, `retract from the plate`, `retract the arm from the blue plate`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
