<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (16 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the fridge door handle` - S1 (16 of 16)
2. `push the fridge door closed` - S1 (15 of 16)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the fridge door handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the fridge door handle`; failed - `reach to the fridge door handle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the left fridge door`, `reach to the right fridge door`, `reach to the fridge door`, `reach to the right fridge door handle`, `reach to the fridge door handle`, `reach to the left fridge door handle`, `reach toward the fridge door`, `reach for the left fridge door handle`
- grasp: `grasp the right fridge door handle`, `grasp the left fridge door handle`
- push: `push the right fridge door closed`, `push the left fridge door closed`, `push the fridge door closed`, `press the door firmly closed`, `press the fridge door firmly closed`, `press against the door to seat it firmly`, `push the right fridge door the rest of the way open`, `press the door firmly shut`
- carry: `move to the left fridge door`, `move to the right fridge door`, `move the arm to the right fridge door`, `move the arm to the left fridge door`, `move to the fridge door handle`, `move the arm out of the fridge`, `move the arm back to clear the fridge`
- retract: `retract the arm from the right fridge door`, `retract the arm from the right door`, `retract from the right fridge door`, `retract the arm from the left door`, `retract the arm from the left fridge door`, `back the base up`, `back the base up slightly`, `retract the arm`
- navigate: `reposition the base`, `reposition the base to the right fridge door`, `reposition the base to align with the door`, `reposition the base to prepare to close the door`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
