<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 23 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (23 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the microwave start button` - S1-ONCE (System1 30 of 30)
2. `press the start button` - S1-ONCE (System1 30 of 30)
3. `retract the arm` - S1 (27 of 30); stopped partway, `continue to retract the arm` finished it 0 of 6 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the microwave start button')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the microwave start button`; failed - `reach to the microwave start button again` (after putting things right); no better after that - do it yourself.

Steps 1, 2 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach for the microwave start button`, `reach toward the microwave start button`, `reach to the start button`, `reach to the start button on the coffee machine`, `reach the microwave start button`, `reach for the start button on the coffee machine`, `reach toward the start button`
- grasp: `close the gripper`
- push: `push the start button`
- carry: `move to the microwave start button`, `move forward to the start button`, `move the arm to the microwave start button`
- press: `press the microwave start button`, `press the start button`, `press the start button on the microwave`, `press microwave start button`, `press the start button on the coffee machine`
- retract: `retract the arm`, `retract the arm from the microwave`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
