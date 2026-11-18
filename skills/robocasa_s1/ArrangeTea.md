<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle` - S1 (21 of 21)
2. `grasp the kettle` - S1 (23 of 24)
3. `lift the kettle` - S1 (6 of 6)
4. `carry the kettle to the tray` - S1 (16 of 18)
5. `lower the kettle onto the tray` - S1 (as part of 'lower the kettle onto the tray and release': 29 of 29)
6. `release the kettle` - S1 (as part of 'lower the kettle onto the tray and release': 29 of 29)
7. `reach to the mug in the cabinet` - S1 (27 of 27)
8. `grasp the mug` - S1 (29 of 29)
9. `pull the mug out of the cabinet` - S1 (few tries seen)
10. `carry the mug to the tray` - S1 (29 of 30)
11. `lower the mug onto the tray` - S1 (as part of 'lower the mug onto the tray and release': 20 of 20)
12. `release the mug` - S1 (as part of 'lower the mug onto the tray and release': 20 of 20)
13. `reach to the left cabinet door` - S1 (30 of 30)
14. `push the left cabinet door closed` - S1 (28 of 30); stopped partway, `continue to push the left cabinet door closed` finished it 3 of 3 times
15. `retract the arm from the left cabinet door` - S1 (23 of 23)
16. `reach to the right cabinet door` - S1 (29 of 29)
17. `push the right cabinet door closed` - YOU (System1 17 of 33); stopped partway, `continue to push the right cabinet door closed` finished it 7 of 55 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the kettle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the kettle`; failed - `reach to the kettle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the right cabinet door handle`, `reach to the left cabinet door handle`, `reach to the left cabinet door`, `reach to the right cabinet door`, `reach to the cabinet door handle`, `reach to the kettle`, `reach to the kettle switch`, `reach to the kettle lid`
- grasp: `grasp the kettle`, `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the cabinet door handle`, `grasp the kettle non electric`, `grasp the kettle lid`, `grasp the kettle handle`, `grasp the cabinet right door handle`
- pull: `pull the right cabinet door open`, `pull the left cabinet door open`, `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`, `pull the condiment bottle out of the cabinet`
- push: `push the left cabinet door closed`, `push the right cabinet door closed`, `push the cabinet door closed`, `push the kettle lid closed`, `push the left cabinet door the rest of the way open`, `push the right cabinet door the rest of the way open`, `push the cabinet right door closed`, `push the cabinet left door closed`
- lift: `lift the kettle`, `lift the bowl out of the cabinet`, `lift the shaker out of the cabinet`, `lift the kettle non electric`, `lift the kettle out of the cabinet`, `lift the liquor out of the cabinet`, `lift the cup out of the cabinet`, `lift the mug out of the cabinet`
- carry: `carry the bowl to the tray`, `carry the milk to the tray`, `carry the carrot to the tray`, `carry the pitcher to the tray`, `carry the cupcake to the tray`, `carry the fish to the tray next to the sink`, `carry the cucumber to the tray`, `carry the sugar cube to the tray`
- lower / release: `release the kettle`, `release the shaker in the cabinet`, `release the kettle in the sink`, `lower the kettle to the dining table`, `release the bowl in the cabinet`, `release the condiment bottle in the cabinet`, `lower the kettle into the sink`, `release the mug in the cabinet`
- turn: `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press the kettle button`, `press the kettle switch`, `press the kettle switch down`, `press the kettle lever down`, `press down the kettle switch`, `press the button on the kettle handle`, `press the button on the kettle`, `press the kettle lid button`
- retract: `retract the arm from the cabinet`, `retract the arm from the tray`, `retract the arm from the kettle`, `retract the arm from the right cabinet door`, `retract the arm from the left cabinet door`, `retract from the kettle lid`, `retract the arm from the cabinet door`, `retract the arm from the kettle lid`
- navigate: `search for the cabinet`, `go to the tray on the dining counter`, `go to the cabinet`, `search for the tray on the dining counter`, `go back to the cabinet`, `go to the tray on the counter`, `go to the glass cup in the cabinet`, `search for the glass cup in the cabinet`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
