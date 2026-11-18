<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 14 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the croissant` - S1 (6 of 6)
2. `grasp the croissant` - S1 (15 of 15)
3. `lift the croissant` - S1 (as part of 'lift and carry the croissant to the cutting board': 14 of 14)
4. `carry the croissant to the cutting board` - S1 (14 of 14)
5. `lower the croissant onto the cutting board and release` - S1 (15 of 15)
6. `reach for the jar of jam in the cabinet` - S1-CHECK (12 of 15); stopped partway, `continue to reach for the jar of jam in the cabinet` finished it 2 of 3 times
7. `grasp the jar of jam` - S1 (31 of 32)
8. `carry the jar of jam to the cutting board` - S1 (26 of 27)
9. `release the jar of jam on the cutting board` - S1 (15 of 15)
10. `retract the arm` - S1 (23 of 26); stopped partway, `continue to retract the arm` finished it 4 of 4 times

For example:

```python
for step in ['reach to the croissant',
             'grasp the croissant',
             'lift the croissant',
             'carry the croissant to the cutting board',
             'lower the croissant onto the cutting board and release',
             'reach for the jar of jam in the cabinet']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 4 System1 steps the same way, looking between them
```
