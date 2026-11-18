<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 0 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the steps our runs tried most often (no run of this task succeeded). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the first sausage` - S1 (few tries seen)
2. `grasp the first sausage` - S1-CHECK (7 of 9)
3. `lift the first sausage` - S1 (as part of 'lift and carry the first sausage to the left plate': few tries seen)
4. `carry the first sausage to the left plate` - S1 (as part of 'lift and carry the first sausage to the left plate': few tries seen)
5. `lower and release the first sausage onto the left plate` - S1 (few tries seen)
6. `reach to the first bun` - S1-CHECK (as part of 'reach and grasp the first bun': 11 of 14)
7. `grasp the first bun` - S1-CHECK (6 of 8)
8. `carry the first bun to the left plate` - S1 (few tries seen)
9. `lower the first bun onto the left plate and release` - S1 (few tries seen)
10. `reach for the second sausage` - S1-CHECK (6 of 9); stopped partway, `continue to reach for the second sausage` finished it 1 of 3 times
11. `grasp the second sausage` - S1-CHECK (11 of 15); failed, `grasp the second sausage again` did it 0 of 4 times
12. `lift the second sausage` - S1 (9 of 10)
13. `carry the second sausage to the right plate` - S1 (as part of 'lift and carry the second sausage to the right plate': few tries seen)
14. `lower the second sausage onto the right plate and release` - S1 (few tries seen)
15. `reach to the second bun` - S1 (few tries seen)
16. `grasp the second bun` - S1 (11 of 12)
17. `carry the second bun to the right plate` - S1 (few tries seen)
18. `lower the second bun onto the right plate and release` - S1 (few tries seen)
19. `retract the arm` - S1-CHECK (10 of 14); stopped partway, `continue to retract the arm` finished it 6 of 10 times

For example:

```python
for step in ['reach for the first sausage',
             'grasp the first sausage',
             'lift the first sausage',
             'carry the first sausage to the left plate',
             'lower and release the first sausage onto the left plate',
             'reach to the first bun']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 13 System1 steps the same way, looking between them
```
