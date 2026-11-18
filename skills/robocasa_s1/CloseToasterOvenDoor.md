<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 24 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (24 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the toaster oven door handle` - S1 (30 of 30)
2. `push the toaster oven door closed` - YOU (System1 16 of 30); stopped partway, `continue to push the toaster oven door closed` finished it 8 of 43 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the toaster oven door handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the toaster oven door handle`; failed - `reach to the toaster oven door handle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the toaster oven door handle`, `reach to the toaster oven door`, `reach for the toaster oven door handle`, `reach toward the toaster oven door handle`, `reach for the toaster oven door`, `reach toward the toaster oven door`, `reach towards the toaster oven door`, `reach to the toaster oven door knob`
- grasp: `grasp the toaster oven door handle`, `grasp the toaster oven door`, `grasp the bagel on the toaster oven door`
- pull: `pull the toaster oven door open`, `open the toaster oven door`
- push: `push the toaster oven door closed`, `close the toaster oven door`, `push the toaster oven door the rest of the way open`, `push the toaster oven door fully closed`, `press the door firmly closed`, `push the toaster oven door partially closed`, `push the door closed`, `push the right toaster oven door closed`
- lift: `lift the toaster oven door`, `lift the toaster oven door partially closed`
- carry: `move to the toaster oven door`, `move to the toaster oven door handle`
- retract: `retract the arm from the toaster oven door`, `retract from the toaster oven door`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
