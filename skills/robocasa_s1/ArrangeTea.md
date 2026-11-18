<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle` - S1 (21 of 21)
2. `grasp the kettle` - S1 (23 of 24)
3. `lift the kettle` - S1 (6 of 6)
4. `carry the kettle to the tray` - S1 (16 of 18)
5. `lower the kettle onto the tray and release` - S1 (29 of 29)
6. `reach to the mug in the cabinet` - S1 (27 of 27)
7. `grasp the mug` - S1 (29 of 29)
8. `pull the mug out of the cabinet` - S1 (few tries seen)
9. `carry the mug to the tray` - S1 (29 of 30)
10. `lower the mug onto the tray and release` - S1 (20 of 20)
11. `reach to the left cabinet door` - S1 (30 of 30)
12. `push the left cabinet door closed` - S1 (28 of 30); stopped partway, `continue to push the left cabinet door closed` finished it 3 of 3 times
13. `retract the arm from the left cabinet door` - S1 (23 of 23)
14. `reach to the right cabinet door` - S1 (29 of 29)
15. `push the right cabinet door closed` - YOU (System1 17 of 33); stopped partway, `continue to push the right cabinet door closed` finished it 7 of 55 times - finish it yourself instead

For example:

```python
for step in ['reach to the kettle',
             'grasp the kettle',
             'lift the kettle',
             'carry the kettle to the tray',
             'lower the kettle onto the tray and release',
             'reach to the mug in the cabinet']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 8 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='push the right cabinet door closed')
```
