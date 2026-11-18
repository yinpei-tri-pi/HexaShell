<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 19 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the stove rear-right knob` - S1-ONCE (System1 4 of 6)
2. `grasp the stove rear-right knob` - S1-ONCE (System1 3 of 4)
3. `turn the stove rear-right knob clockwise` - S1-ONCE (System1 3 of 6)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the stove rear-right knob')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the stove rear-right knob`; failed - `reach to the stove rear-right knob again` (after putting things right); no better after that - do it yourself.

Steps 1, 2, 3 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the stove front-left knob`, `reach to the stove front-right knob`, `reach to the stove rear-left knob`, `reach to the stove rear-right knob`, `reach for the stove rear-right knob`, `reach for the stove front-left knob`, `reach for the stove front-right knob`, `reach to the stove front-center knob`
- grasp: `grasp the stove front-left knob`, `grasp the stove rear-right knob`, `grasp the stove front-right knob`, `grasp the stove rear-left knob`, `grasp the front-left knob`, `grasp the knob`, `grasp the front-right knob`, `close the gripper on the knob`
- turn: `turn off the stove front-left knob clockwise`, `turn off the knob clockwise`, `turn off the stove rear-right knob clockwise`, `turn off the stove rear-left knob clockwise`, `turn off the stove front-right knob clockwise`, `turn off the front-left knob clockwise`, `turn off the front-right knob clockwise`, `turn off the rear-left knob clockwise`
- retract: `retract the arm from the knob`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
