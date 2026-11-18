<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 6 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `back the base up slightly` - S1 (29 of 29)
2. `reach to the fridge door handle` - S1-CHECK (as part of 'reach and grasp the fridge door handle': 8 of 11)
3. `grasp the fridge door handle` - S1-CHECK (as part of 'reach and grasp the fridge door handle': 8 of 11); failed, `grasp the fridge door handle again` did it 3 of 3 times
4. `pull the fridge door open` - S1-CHECK (8 of 11); stopped partway, `continue to pull the fridge door open` finished it 3 of 3 times
5. `move the base forward` - S1 (21 of 21)
6. `reach to the lemon wedge` - S1 (10 of 11)
7. `grasp the lemon wedge` - S1 (15 of 17)
8. `lift the lemon wedge` - S1 (as part of 'lift and retract the lemon wedge': 18 of 18)
9. `retract the lemon wedge` - S1 (as part of 'lift and retract the lemon wedge': 18 of 18)
10. `search for the glass of lemonade on the counter` - S1 (8 of 8)
11. `go to the glass of lemonade on the counter` - S1-CHECK (8 of 10)
12. `carry the lemon wedge to the glass of lemonade` - YOU (System1 14 of 29); stopped partway, `continue to carry the lemon wedge to the glass of lemonade` finished it 14 of 15 times
13. `lower the lemon wedge into the glass` - S1 (as part of 'lower and release the lemon wedge into the glass': 21 of 21)
14. `release the lemon wedge` - S1 (as part of 'lower and release the lemon wedge into the glass': 21 of 21)
15. `retract the arm from the glass` - S1 (15 of 15)
16. `reposition the base to the ice bowl` - S1 (few tries seen)
17. `reach to an ice cube` - S1 (7 of 8)
18. `grasp the ice cube` - S1 (28 of 30)
19. `lift the ice cube` - S1 (29 of 29)
20. `carry the ice cube to the glass of lemonade` - S1-CHECK (17 of 28); stopped partway, `continue to carry the ice cube to the glass of lemonade` finished it 10 of 11 times
21. `lower the ice cube into the glass` - S1 (as part of 'lower and release the ice cube into the glass': 16 of 16)
22. `release the ice cube` - S1 (as part of 'lower and release the ice cube into the glass': 16 of 16)
23. `retract the arm` - S1 (35 of 41); stopped partway, `continue to retract the arm` finished it 5 of 6 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('back the base up slightly')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to back the base up slightly`; failed - `back the base up slightly again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the fridge door handle`, `reach to the lemon wedge`, `reach to the fridge door`, `reach for the lemon wedge`, `reach for the glass cup`, `reach to the ice cube tray`, `reach to the sponge on the counter`, `reach to the glass cup`
- grasp: `grasp the lemon wedge`, `grasp the glass cup`, `grasp the ice cube tray`, `grasp the ice cube`, `grasp the fridge door handle`, `grasp the ice cube on the left`, `grasp the ice cube on the right`, `grasp the ice bowl`
- pull: `pull the fridge door open`, `pull the ice cube tray out of the freezer`, `pull the lemon wedge out of the fridge`, `pull the glass cup out of the cabinet`, `pull the lemon wedge out of the freezer`, `pull the mayonnaise back from the counter`, `pull the pitcher off the counter`, `pull the old canned food out of the cabinet toward the counter`
- push: `push the fridge door closed`, `push the fridge door the rest of the way open`, `press the fridge door firmly closed`, `press the fridge door firmly shut`, `close the fridge door`, `push the freezer door wider open with the base`, `push the fridge door`, `push the fridge door wider open`
- lift: `lift the ice cube tray`, `lift the glass cup`, `lift the lemon wedge`, `lift the bowl off the counter`, `lift the tupperware off the counter`, `lift the mug off the counter`, `lift the ice cube`, `lift the pitcher off the counter`
- carry: `carry the bowl to the counter`, `carry the jam to the counter`, `carry the yogurt to the counter`, `carry the honey bottle to the counter next to the mug`, `carry the bowl to the counter next to the milk`, `carry the soap dispenser to the counter next to the sink`, `carry the old canned food to the counter`, `carry the tupperware to the counter`
- lower / release: `release the bowl on the counter`, `release the ice cube tray`, `lower the bowl to the counter`, `release the jam on the counter`, `lower the cup to the counter next to the sink`, `release the ice cube into the glass of coffee`, `lower the bowl to the counter next to the sink`, `release the spray on the counter`
- turn: `turn to the counter`, `turn to the tupperware on the counter`, `turn to the bowl on the counter`, `turn back to the bowl on the counter`, `turn back to the counter`, `turn to the cutting board on the counter`, `turn to the bowl on the counter for the last time`, `turn to the colander on the counter`
- retract: `back the base up slightly`, `back the base up`, `retract the arm from the counter`, `retract the arm from the glass cup`, `retract the arm with the lemon wedge`, `retract the arm from the plate on the counter`, `retract the arm from the fridge door`, `retract the arm from the bowl on the counter`
- navigate: `go to the bowl on the counter`, `search for the bowl on the counter`, `go to the counter`, `go to the cutting board on the counter`, `go to the plate on the counter`, `search for the cutting board on the counter`, `search for the counter`, `go to the tupperware on the counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
