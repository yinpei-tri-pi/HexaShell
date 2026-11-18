<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 29 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (15 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the cabinet door handle` - S1 (16 of 16)
2. `grasp the cabinet door handle` - S1-CHECK (16 of 23); failed, `grasp the cabinet door handle again` did it 7 of 7 times
3. `pull the cabinet door open` - S1 (15 of 16)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the cabinet door handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the cabinet door handle`; failed - `reach to the cabinet door handle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `reach to the cabinet door handle`, `reach for the cabinet door handle`, `reach for the left cabinet door handle`, `reach for the right cabinet door handle`, `reach toward the left cabinet door handle`, `reach toward the right cabinet door handle`
- grasp: `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the cabinet door handle`, `grasp the handle`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the cabinet door open`, `pull the cabinet right door open`
- push: `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the cabinet door the rest of the way open`
- retract: `retract the arm slightly`
- navigate: `back up the base`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
