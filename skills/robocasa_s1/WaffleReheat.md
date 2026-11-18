<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 13 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the microwave door handle` - S1 (39 of 40)
2. `grasp the microwave door handle` - S1 (22 of 22)
3. `pull the microwave door open` - S1 (30 of 30)
4. `reach to the bowl with the waffle` - S1 (27 of 28)
5. `grasp the bowl` - S1 (23 of 23)
6. `lift the bowl` - S1 (as part of 'lift and carry the bowl to the microwave': 23 of 23)
7. `carry the bowl to the microwave` - S1 (as part of 'lift and carry the bowl to the microwave': 23 of 23)
8. `lower the bowl into the microwave` - S1 (as part of 'lower the bowl into the microwave and release': 14 of 14)
9. `release the bowl` - S1 (as part of 'lower the bowl into the microwave and release': 14 of 14)
10. `retract the arm from the microwave` - S1 (28 of 28)
11. `reach to the microwave door` - S1 (13 of 14)
12. `push the microwave door closed` - S1 (29 of 30)
13. `retract the arm from the microwave door` - S1 (15 of 15)
14. `reach to the microwave start button` - S1-ONCE (System1 27 of 30)
15. `press the microwave start button` - YOU (System1 11 of 117)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the microwave door handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the microwave door handle`; failed - `reach to the microwave door handle again` (after putting things right); no better after that - do it yourself.

Step 14 is on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach for the bowl`, `reach to the microwave door`, `reach to the bowl`, `reach to the microwave door handle`, `reach for the microwave start button`, `reach for the microwave door`, `reach to the bowl on the left`
- grasp: `grasp the bowl`, `grasp the bowl on the left`, `grasp the bowl on the right`, `grasp the microwave door handle`, `grasp the bowl with cake`, `grasp the bowl with donut`, `grasp the bowl with the donut`, `pick up the bowl`
- pull: `pull the microwave door open`, `pull the bowl out of the cabinet`, `pull the bowl out of the microwave`, `pull the cup of tea out of the microwave`, `pull the potato out of the microwave`, `pull the garlic out of the microwave`, `pull the microwave door wider open`, `pull the onion out of the microwave`
- push: `push the microwave door closed`, `push the microwave door the rest of the way open`, `press the microwave door firmly closed`, `press the microwave door firmly shut`, `push the microwave door fully closed`, `push the microwave door`, `close the microwave door`, `press against the microwave door`
- lift: `lift the bowl`, `lift the bowl off the counter`, `lift the bowl out of the cabinet`, `lift the cup of tea out of the microwave`, `lift the potato out of the microwave`, `lift the ice cube out of the bowl`, `lift the bowl with the fish`, `lift the bowl with the steaks`
- carry: `carry the bowl to the counter`, `carry the bowl into the fridge`, `carry the bowl into the microwave`, `carry the bowl to the sink`, `carry the tupperware into the microwave`, `carry the egg to the bowl`, `carry the mug into the microwave`, `carry the bowl into the open cabinet`
- lower / release: `release the bowl`, `release the bowl in the sink`, `release the bowl on the counter`, `lower the bowl into the sink`, `release the bowl in the open cabinet`, `release the bowl in the microwave`, `lower the bowl to the counter`, `release the mug inside the microwave`
- turn: `turn to the bowl on the counter`, `turn back to the bowl on the counter`, `turn to face the microwave`, `turn to the bowl on the counter for the last time`, `rotate the bowl upright`, `turn to the microwave`
- press: `press the microwave start button`, `press the microwave stop button`, `press the start button on the microwave`, `press the stop button on the microwave`, `press the sponge against the bowl`
- retract: `retract the arm from the bowl`, `retract the arm from the microwave`, `retract the arm from the microwave door`, `retract the arm from the bowl on the right`, `retract the arm from the bowl on the left`, `retract the arm from the bowl on the counter`, `retract the arm with the bowl`, `retract from the bowl`
- navigate: `go to the microwave`, `go to the bowl on the counter`, `search for the microwave`, `search for the bowl on the counter`, `go to the bowl on the dining counter`, `search for the bowl on the dining counter`, `go to the bowl on the dining table`, `search for the bowl on the dining table`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
