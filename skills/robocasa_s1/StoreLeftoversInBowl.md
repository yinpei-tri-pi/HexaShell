<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the carrot` - S1 (few tries seen)
2. `grasp the carrot` - S1 (few tries seen)
3. `lift the carrot` - S1 (few tries seen)
4. `carry the carrot to the bowl` - S1 (few tries seen)
5. `lower the carrot into the bowl` - S1 (as part of 'lower the carrot into the bowl and release': few tries seen)
6. `release the carrot` - S1 (as part of 'lower the carrot into the bowl and release': few tries seen)
7. `reach for the chicken drumstick` - S1 (20 of 22)
8. `grasp the chicken drumstick` - S1 (27 of 29)
9. `lift the chicken drumstick` - S1 (10 of 10)
10. `carry the chicken drumstick to the bowl` - S1 (23 of 25)
11. `lower the chicken drumstick into the bowl` - S1 (as part of 'lower the chicken drumstick into the bowl and release': 9 of 9)
12. `release the chicken drumstick` - S1 (as part of 'lower the chicken drumstick into the bowl and release': 9 of 9)
13. `reach for the bowl` - S1-CHECK (24 of 29); stopped partway, `continue to reach for the bowl` finished it 5 of 5 times
14. `grasp the bowl` - S1 (29 of 32); failed, `grasp the bowl again` did it 0 of 3 times
15. `lift the bowl` - S1 (30 of 30)
16. `search for the fridge` - S1 (29 of 29)
17. `go to the open fridge` - S1-CHECK (19 of 26); stopped partway, `continue to go to the open fridge` finished it 7 of 10 times
18. `carry the bowl into the fridge` - S1 (26 of 30); stopped partway, `continue to carry the bowl into the fridge` finished it 3 of 4 times
19. `lower the bowl onto the shelf` - S1 (as part of 'lower the bowl onto the shelf and release': 25 of 25)
20. `release the bowl` - S1 (as part of 'lower the bowl onto the shelf and release': 25 of 25)
21. `retract the arm from the fridge` - YOU (System1 9 of 26); stopped partway, `continue to retract the arm from the fridge` finished it 2 of 28 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the carrot')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the carrot`; failed - `reach for the carrot again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the chicken drumstick`, `reach for the bowl`, `reach to the chicken drumstick`, `reach to the bowl`, `reach toward the chicken drumstick`, `reach toward the bowl`, `reach for the bell pepper`, `reach for the carrot`
- grasp: `grasp the chicken drumstick`, `grasp the bowl`, `grasp the bell pepper`, `grasp the lime`, `grasp the lemon wedge`, `grasp the onion`, `grasp the carrot`, `grasp the corn`
- lift: `lift the bowl`, `lift the chicken drumstick`, `lift the bowl off the counter`, `lift the tomato`, `lift the bowl off the table`, `lift the lime`, `lift the onion`, `lift the corn`
- carry: `carry the bowl into the fridge`, `carry the chicken drumstick to the bowl`, `carry the bowl into the open fridge`, `carry the corn to the bowl`, `carry the lime to the bowl`, `carry the potato to the bowl`, `carry the bell pepper to the bowl`, `carry the garlic to the bowl`
- lower / release: `release the bowl in the fridge`, `release the chicken drumstick into the bowl`, `release the bowl on the fridge shelf`, `release the bowl`, `place the bowl on the fridge shelf`, `release the bowl in the open fridge`, `place the bowl onto the shelf in the fridge`, `release the cucumber into the bowl`
- retract: `retract the arm from the fridge`, `retract the arm`, `retract the arm from the bowl`, `retract the arm from the open fridge`, `retract the arm from the drumstick`
- navigate: `search for the fridge`, `go to the fridge`, `search for the open fridge`, `go to the open fridge`, `go to the chicken drumstick on the counter`, `reposition the base to the right`, `reposition the base to the bowl`, `reposition the base`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
