<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 30 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (14 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the right drawer handle` - S1 (14 of 14)
2. `grasp the right drawer handle` - S1-CHECK (14 of 23); failed, `grasp the right drawer handle again` did it 9 of 9 times
3. `pull the right drawer open` - S1 (14 of 14)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the right drawer handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the right drawer handle`; failed - `reach to the right drawer handle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the right drawer handle`, `reach to the left drawer handle`, `reach to the right drawer`, `reach for the right drawer handle`, `reach for the left drawer handle`, `reach toward the left drawer handle`, `reach to the right drawer front`, `reach toward the right drawer handle`
- grasp: `grasp the right drawer handle`, `grasp the left drawer handle`, `grasp the handle`, `grasp the drawer handle`, `close the gripper on the handle`, `close the gripper on the left drawer handle`
- pull: `pull the right drawer open`, `pull the left drawer open`, `pull the drawer open`, `pull the right drawer further open`, `pull the right drawer wider`, `pull the right drawer wider open`
- push: `push the right drawer closed`
- lift: `lift the straw out of the right drawer`
- lower / release: `release the right drawer handle`
- navigate: `reposition the base to align with the right drawer`, `go to the right drawer`, `rotate the base to align with the right drawer`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
