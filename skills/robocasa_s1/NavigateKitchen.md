<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 15 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `search for the shelves` - S1 (few tries seen)
2. `go to the shelves` - S1 (few tries seen); stopped partway, `continue to go to the shelves` finished it 0 of 4 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('search for the shelves')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to search for the shelves`; failed - `search for the shelves again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach toward the stand mixer`
- lift: `raise the arm`
- carry: `move the arm backward`, `move to the sink`, `move close to the sink`, `move the arm back`
- lower / release: `lower the arm`, `lower the arm to a resting position`
- retract: `retract the arm`, `retract the arm to prepare to navigate`, `retract the arm slightly`, `retract the arm from the microwave`, `retract the arm from the fridge`, `retract the arm from the toaster oven`, `retract the arm to a safe pose`, `retract the arm to a resting pose`
- navigate: `go to the stove`, `search for the stove`, `go to the fridge`, `search for the fridge`, `search for the sink`, `go to the sink`, `go to the toaster oven on the counter`, `go to the dishwasher`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
