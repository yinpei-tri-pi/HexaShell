<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle` - S1 (24 of 24)
2. `grasp the kettle` - S1-CHECK (27 of 32); failed, `grasp the kettle again` did it 4 of 5 times
3. `lift the kettle` - S1-CHECK (as part of 'lift and carry the kettle to the front-left stove burner': 16 of 19)
4. `carry the kettle to the front-left stove burner` - S1-CHECK (as part of 'lift and carry the kettle to the front-left stove burner': 16 of 19)
5. `lower the kettle onto the front-left stove burner` - S1 (20 of 20)
6. `release the kettle` - S1 (25 of 25)
7. `reach to the stove front-left knob` - S1-ONCE (System1 15 of 16)
8. `grasp the stove front-left knob` - S1-ONCE (System1 19 of 19)
9. `turn the stove front-left knob counterclockwise` - S1-ONCE (System1 7 of 18)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the kettle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the kettle`; failed - `reach to the kettle again` (after putting things right); no better after that - do it yourself.

Steps 7, 8, 9 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the kettle`, `reach to the stove front-left knob`, `reach for the kettle`, `reach to the stove front-right knob`, `reach for the stove front-left knob`, `reach for the stove front-right knob`, `reach for the kettle on the counter`, `reach for the front-left stove knob`
- grasp: `grasp the kettle`, `grasp the stove front-left knob`, `grasp the stove front-right knob`, `grasp the kettle handle`, `grasp the front-left stove knob`, `grasp the front-left knob`, `grasp the stove center knob`, `grasp the front-right stove knob`
- lift: `lift the kettle`
- carry: `carry the kettle to the stove burner`, `carry the kettle to the stove front-right burner`, `carry the kettle to the front-left stove burner`, `carry the kettle to the stove front-left burner`, `carry the kettle to the front-right stove burner`, `carry the kettle to the front-left burner`, `carry the kettle to the front-right burner`
- lower / release: `release the kettle`, `lower the kettle onto the front-left stove burner`, `lower the kettle onto the stove burner`, `lower the kettle onto the front-left burner`, `lower the kettle onto the stove front-right burner`, `lower the kettle onto the burner`, `lower the kettle onto the stove front-left burner`, `lower the kettle onto the front-right stove burner`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the front-left stove knob counterclockwise`, `turn on the front-left knob counterclockwise`, `turn on the front-right knob counterclockwise`, `turn on the stove front-left knob`, `turn on the stove front-right knob`, `turn on the front-left knob`
- retract: `retract the arm from the kettle`, `retract the arm`, `retract the arm from the knob`, `retract the arm from the stove knob`, `retract the arm from the stove front-left knob`, `retract the arm from the front-right stove burner`, `retract the arm from the stove`, `retract the arm from the front-left stove burner`
- navigate: `search for the kettle on the counter`, `go to the kettle on the counter`, `search for the stove burner`, `go to the stove burner`, `search for the stove`, `search for a stove burner`, `go to a stove burner`, `reposition the base`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
