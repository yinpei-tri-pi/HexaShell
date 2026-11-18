<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the carrot` - S1 (few tries seen)
2. `grasp the carrot` - S1 (few tries seen)
3. `lift the carrot` - S1 (few tries seen)
4. `carry the carrot to the bowl` - S1 (few tries seen)
5. `lower the carrot into the bowl and release` - S1 (few tries seen)
6. `reach for the chicken drumstick` - S1 (20 of 22)
7. `grasp the chicken drumstick` - S1 (27 of 29)
8. `lift the chicken drumstick` - S1 (10 of 10)
9. `carry the chicken drumstick to the bowl` - S1 (23 of 25)
10. `lower the chicken drumstick into the bowl and release` - S1 (9 of 9)
11. `reach for the bowl` - S1-CHECK (24 of 29); stopped partway, `continue to reach for the bowl` finished it 5 of 5 times
12. `grasp the bowl` - S1 (29 of 32); failed, `grasp the bowl again` did it 0 of 3 times
13. `lift the bowl` - S1 (30 of 30)
14. `search for the fridge` - S1 (29 of 29)
15. `go to the open fridge` - S1-CHECK (19 of 26); stopped partway, `continue to go to the open fridge` finished it 7 of 10 times
16. `carry the bowl into the fridge` - S1 (26 of 30); stopped partway, `continue to carry the bowl into the fridge` finished it 3 of 4 times
17. `lower the bowl onto the shelf and release` - S1 (25 of 25)
18. `retract the arm from the fridge` - YOU (System1 9 of 26); stopped partway, `continue to retract the arm from the fridge` finished it 2 of 28 times - finish it yourself instead

For example:

```python
for step in ['reach for the carrot',
             'grasp the carrot',
             'lift the carrot',
             'carry the carrot to the bowl',
             'lower the carrot into the bowl and release',
             'reach for the chicken drumstick']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 11 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='retract the arm from the fridge')
```

Other wordings System1 learned on this task: `go to the fridge`, `search for the open fridge`, `retract the arm`, `retract the arm from the bowl`, `lower and release the chicken drumstick into the bowl`, `reach to the chicken drumstick`.
