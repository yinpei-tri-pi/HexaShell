<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 2 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the vegetable container` - S1-CHECK (as part of 'reach and grasp the vegetable container': 18 of 26)
2. `grasp the vegetable container` - S1 (8 of 8)
3. `lift the vegetable container` - S1 (26 of 26)
4. `search for the freezer` - S1 (56 of 57); failed, `search for the freezer again` did it 27 of 27 times
5. `go to the freezer` - S1 (52 of 54); failed, `go to the freezer again` did it 24 of 25 times
6. `carry the vegetable container to the highest rack of the freezer` - S1 (22 of 24)
7. `lower the vegetable container onto the highest rack` - S1 (as part of 'lower the vegetable container onto the highest rack and release': 23 of 23)
8. `release the vegetable container` - S1 (as part of 'lower the vegetable container onto the highest rack and release': 23 of 23)
9. `retract the arm from the freezer` - YOU (System1 35 of 60); stopped partway, `continue to retract the arm from the freezer` finished it 4 of 49 times - finish it yourself instead
10. `search for the counter` - S1 (28 of 28)
11. `go to the counter` - S1 (28 of 28)
12. `reach to the meat container` - S1-CHECK (as part of 'reach and grasp the meat container': 23 of 30)
13. `grasp the meat container` - S1-CHECK (as part of 'reach and grasp the meat container': 23 of 30)
14. `lift the meat container` - S1 (25 of 25)
15. `search for the freezer` - S1 (56 of 57); failed, `search for the freezer again` did it 27 of 27 times
16. `go back to the freezer` - S1 (6 of 6)
17. `carry the meat container to the second highest rack of the freezer` - S1-CHECK (12 of 16); stopped partway, `continue to carry the meat container to the second highest rack of the freezer` finished it 3 of 4 times
18. `lower the meat container onto the second highest rack` - S1 (as part of 'lower the meat container onto the second highest rack and release': 24 of 25)
19. `release the meat container` - S1 (as part of 'lower the meat container onto the second highest rack and release': 24 of 25)
20. `retract the arm from the freezer` - YOU (System1 35 of 60); stopped partway, `continue to retract the arm from the freezer` finished it 4 of 49 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the vegetable container')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the vegetable container`; failed - `reach to the vegetable container again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the freezer door handle`, `reach to the freezer door`, `reach for the freezer door handle`, `reach to the sponge on the counter`, `reach for the freezer door`, `reach for the mug on the counter`, `reach for the bowl on the counter`, `reach for the cup on the counter`
- grasp: `grasp the freezer door handle`, `grasp the bowl on the counter`, `grasp the mug on the counter`, `grasp the can on the counter`, `grasp the steak in the freezer`, `grasp the mug on the right side of the counter`, `grasp the squash on the counter`, `grasp the pitcher on the counter`
- pull: `pull the freezer door open`, `pull the ice cube tray out of the freezer`, `pull the bell pepper out of the freezer`, `pull the corn out of the freezer`, `pull the fish out of the freezer`, `pull the mushroom out of the freezer`, `pull the lime out of the freezer`, `pull the eggplant out of the freezer`
- push: `push the freezer door closed`, `push the freezer door the rest of the way open`, `push the freezer door wider open`, `push the freezer door fully closed`, `close the freezer door`, `push the freezer drawer`, `push the freezer door wider`, `push the freezer door wider open with the base`
- lift: `lift the bowl off the counter`, `lift the tupperware off the counter`, `lift the mug off the counter`, `lift the pitcher off the counter`, `lift the pot off the counter`, `lift the sponge off the counter`, `lift the lemon out of the freezer`, `lift the bottled water off the counter`
- carry: `carry the bowl to the counter`, `carry the jam to the counter`, `carry the yogurt to the counter`, `carry the honey bottle to the counter next to the mug`, `carry the bowl to the counter next to the milk`, `carry the soap dispenser to the counter next to the sink`, `carry the old canned food to the counter`, `carry the tupperware to the counter`
- lower / release: `release the bowl on the counter`, `lower the bowl to the counter`, `release the jam on the counter`, `lower the cup to the counter next to the sink`, `lower the bowl to the counter next to the sink`, `release the spray on the counter`, `release the tupperware in the freezer`, `release the sponge on the counter`
- turn: `turn to the counter`, `turn back to the freezer`, `turn to the tupperware on the counter`, `turn to the bowl on the counter`, `turn back to the bowl on the counter`, `turn back to the counter`, `turn to the cutting board on the counter`, `turn to the bowl on the counter for the last time`
- press: `press against the freezer drawer`
- retract: `retract the arm from the freezer`, `retract the arm from the counter`, `retract the arm from the freezer drawer`, `retract the arm from the plate on the counter`, `retract the arm from the bowl on the counter`, `retract the arm from the freezer door`, `retract the arm from the tupperware on the counter`, `retract the arm from the highest rack`
- navigate: `go to the bowl on the counter`, `search for the bowl on the counter`, `go to the counter`, `go to the cutting board on the counter`, `go to the plate on the counter`, `search for the cutting board on the counter`, `search for the counter`, `search for the freezer`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
