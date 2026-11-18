<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 9 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (4 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reposition the base to face the drawer` - S1 (29 of 29)
2. `reach to the drawer handle` - S1 (20 of 20)
3. `grasp the drawer handle` - S1 (19 of 21)
4. `pull the drawer open` - S1 (as part of 'pull the drawer open and release': 29 of 29)
5. `release the handle` - S1 (as part of 'pull the drawer open and release': 29 of 29)
6. `reach to the straw inside the drawer` - S1-CHECK (10 of 12)
7. `grasp the straw` - S1-CHECK (29 of 37); failed, `grasp the straw again` did it 6 of 7 times
8. `lift the straw out of the drawer` - S1 (30 of 30)
9. `search for the glass cup on the dining counter` - S1 (30 of 30)
10. `go to the glass cup on the dining counter` - S1 (30 of 30)
11. `carry the straw to the glass cup` - S1-CHECK (19 of 27); stopped partway, `continue to carry the straw to the glass cup` finished it 8 of 8 times
12. `lower the straw into the glass cup` - S1 (as part of 'lower the straw into the glass cup and release': 25 of 25)
13. `release the straw` - S1 (as part of 'lower the straw into the glass cup and release': 25 of 25)
14. `retract the arm` - S1 (28 of 30); stopped partway, `continue to retract the arm` finished it 3 of 3 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reposition the base to face the drawer')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reposition the base to face the drawer`; failed - `reposition the base to face the drawer again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the straw`, `reach into the drawer to the straw`, `reach to the straw in the drawer`, `reach to the straw inside the drawer`, `reach for the drawer handle`, `reach for the straw in the drawer`, `reach for the straw inside the drawer`
- grasp: `grasp the straw`, `grasp the drawer handle`
- pull: `pull the drawer open`, `pull the drawer wider open`, `pull the drawer further open`, `pull the drawer partially open`, `pull the drawer handle to open the drawer partially`
- lift: `lift the straw out of the drawer`, `lift the straw`, `lift the straw clear of the drawer`
- carry: `carry the straw to the glass cup`, `carry the straw to the glass cup on the dining counter`, `carry the straw over the glass cup`, `move the arm away from the drawer handle`
- lower / release: `release the straw into the glass cup`, `lower the straw into the glass cup`, `release the drawer handle`, `release the straw inside the glass cup`, `release the straw`, `lower the straw into the glass cup on the dining counter`
- retract: `retract the arm`, `retract the arm from the glass cup`, `retract the arm from the drawer handle`, `retract the arm from the handle`, `retract the arm away from the glass cup`, `retract from the drawer handle`, `retract the arm from the drawer`, `retract the arm with the straw`
- navigate: `go to the glass cup on the dining counter`, `search for the glass cup on the dining counter`, `reposition the base to face the drawer`, `search for a glass cup on the dining counter`, `reposition the base to align with the drawer`, `reposition the base`, `reposition the base to face the drawer handle`, `reposition the base to prepare to open the drawer`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
