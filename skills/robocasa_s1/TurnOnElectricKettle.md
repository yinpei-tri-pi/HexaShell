<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 25 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (12 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle switch` - S1-ONCE (System1 14 of 18)
2. `press the kettle switch down` - S1-ONCE (System1 10 of 17)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the kettle switch')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the kettle switch`; failed - `reach to the kettle switch again` (after putting things right); no better after that - do it yourself.

Steps 1, 2 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the kettle switch`, `reach to the kettle lever`, `reach toward the kettle switch`, `reach toward the kettle`, `reach to the electric kettle switch`, `reach down to the kettle switch`, `reach to the kettle handle`, `reach for the kettle switch`
- grasp: `close the gripper`, `grasp the kettle switch`
- push: `push the kettle switch down`, `push down the kettle switch`, `push the kettle lever down`
- carry: `move to the kettle switch`, `move down to the kettle switch`, `move the gripper down to the switch`
- press: `press the kettle switch down`, `press the kettle switch`, `press the kettle lever down`, `press down the kettle switch`, `press the switch down`, `press the kettle lever`, `press the electric kettle switch`, `press down the electric kettle switch`
- retract: `retract the arm from the kettle`, `retract from the kettle lever`, `retract the arm`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
