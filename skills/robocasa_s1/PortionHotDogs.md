<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 0 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the steps our runs tried most often (no run of this task succeeded). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the first sausage` - S1 (few tries seen)
2. `grasp the first sausage` - S1-CHECK (7 of 9)
3. `lift and carry the first sausage to the left plate` - S1 (few tries seen)
4. `lower and release the first sausage onto the left plate` - S1 (few tries seen)
5. `reach and grasp the first bun` - S1-CHECK (11 of 14)
6. `carry the first bun to the left plate` - S1 (few tries seen)
7. `lower the first bun onto the left plate and release` - S1 (few tries seen)
8. `reach for the second sausage` - S1-CHECK (6 of 9)
9. `grasp the second sausage` - S1-CHECK (11 of 15)
10. `lift and carry the second sausage to the right plate` - S1 (few tries seen)
11. `lower the second sausage onto the right plate and release` - S1 (few tries seen)
12. `reach to the second bun` - S1 (few tries seen)
13. `grasp the second bun` - S1 (11 of 12)
14. `carry the second bun to the right plate` - S1 (few tries seen)
15. `lower the second bun onto the right plate and release` - S1 (few tries seen)
16. `retract the arm` - S1-CHECK (10 of 14)

For example:

```python
for step in ['reach for the first sausage',
             'grasp the first sausage',
             'lift and carry the first sausage to the left plate',
             'lower and release the first sausage onto the left plate',
             'reach and grasp the first bun',
             'carry the first bun to the left plate']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 10 System1 steps the same way, looking between them
```
