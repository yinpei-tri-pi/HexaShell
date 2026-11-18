<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the eggplant` - S1 (as part of 'reach and grasp the eggplant': few tries seen)
2. `grasp the eggplant` - S1 (as part of 'reach and grasp the eggplant': few tries seen)
3. `lift the eggplant` - S1 (few tries seen)
4. `carry the eggplant to the bowl` - S1 (few tries seen)
5. `lower the eggplant into the bowl` - S1 (as part of 'lower the eggplant into the bowl and release': few tries seen)
6. `release the eggplant` - S1 (as part of 'lower the eggplant into the bowl and release': few tries seen)
7. `reach to the bowl` - S1 (as part of 'reach and grasp the bowl': 28 of 29)
8. `grasp the bowl` - S1 (as part of 'reach and grasp the bowl': 28 of 29)
9. `lift the bowl` - S1 (30 of 30)
10. `search for the microwave` - S1 (30 of 30)
11. `go to the microwave` - S1 (30 of 30)
12. `carry the bowl into the microwave` - S1 (28 of 30)
13. `lower the bowl` - S1 (as part of 'lower the bowl and release it': 8 of 8)
14. `release the bowl` - S1 (as part of 'lower the bowl and release it': 8 of 8)
15. `retract the arm from the microwave` - S1 (29 of 29)
16. `reach to the microwave door` - S1 (15 of 16)
17. `push the microwave door closed` - S1 (29 of 30)
18. `retract the arm from the door` - S1 (few tries seen)
19. `reach to the microwave start button` - S1-ONCE (System1 16 of 23)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the eggplant')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the eggplant`; failed - `reach to the eggplant again` (after putting things right); no better after that - do it yourself.

Step 19 is on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the microwave start button`, `reach to the microwave door`, `reach for the microwave start button`, `reach for the microwave door`, `reach to the microwave door handle`, `reach to the bowl`, `reach for the microwave door handle`, `reach for the bowl`
- grasp: `grasp the bowl`, `grasp the corn`, `grasp the bell pepper`, `grasp the lime`, `grasp the avocado`, `grasp the eggplant`, `grasp the mushroom`, `grasp the onion`
- push: `push the microwave door closed`
- lift: `lift the bowl`, `lift the tomato`, `lift the cucumber`, `lift the sweet potato`, `lift the avocado`, `lift the bell pepper`, `lift the corn`, `lift the carrot`
- carry: `carry the bowl into the microwave`, `carry the carrot to the bowl`, `carry the tomato to the bowl`, `carry the sweet potato to the bowl`, `carry the bowl to the microwave`, `carry the squash to the bowl`, `carry the broccoli to the bowl`, `carry the corn to the bowl`
- lower / release: `release the bowl in the microwave`, `place the bowl in the microwave`, `place the bowl into the microwave`, `release the bowl`, `release the carrot into the bowl`, `drop the corn into the bowl`, `place the lemon wedge in the bowl`, `drop the avocado into the bowl`
- press: `press the microwave start button`, `press the start button`
- retract: `retract the arm from the microwave`, `retract the arm`, `retract the arm from the bowl`, `retract the arm from the microwave door`, `retract the arm from the door`, `retract from the microwave door`
- navigate: `go to the microwave`, `search for the microwave`, `search for the microwave in the kitchen`, `go to the microwave in the kitchen`, `search for the microwave above the stove`, `go to the microwave above the stove`, `search for a microwave`, `search for the open microwave`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
