<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `back up the base` - S1 (23 of 23)
2. `reach to the right fridge door handle` - S1 (as part of 'reach and grasp the right fridge door handle': 22 of 24)
3. `grasp the right fridge door handle` - S1 (as part of 'reach and grasp the right fridge door handle': 22 of 24)
4. `pull the right fridge door open` - S1 (24 of 24)
5. `reach to the left fridge door handle` - S1 (as part of 'reach and grasp the left fridge door handle': 21 of 24)
6. `grasp the left fridge door handle` - S1 (as part of 'reach and grasp the left fridge door handle': 21 of 24); failed, `grasp the left fridge door handle again` did it 3 of 3 times
7. `pull the left fridge door open` - S1 (22 of 24)
8. `move the base forward` - S1 (21 of 21)
9. `reach to the strawberry` - S1 (15 of 17)
10. `grasp the strawberry` - S1-CHECK (23 of 31); failed, `grasp the strawberry again` did it 6 of 7 times
11. `lift and retract the strawberry` - S1 (13 of 13)
12. `search for the pancake on the dining counter` - S1 (17 of 18)
13. `go to the pancake on the dining counter` - S1-CHECK (16 of 19); stopped partway, `continue to go to the pancake on the dining counter` finished it 3 of 4 times
14. `carry the strawberry to the pancake` - S1-CHECK (18 of 22); stopped partway, `continue to carry the strawberry to the pancake` finished it 2 of 4 times
15. `lower the strawberry onto the pancake and release` - S1 (28 of 28)
16. `retract the arm` - S1 (33 of 34); stopped partway, `continue to retract the arm` finished it 6 of 9 times

For example:

```python
for step in ['back up the base',
             'reach to the right fridge door handle',
             'grasp the right fridge door handle',
             'pull the right fridge door open',
             'reach to the left fridge door handle',
             'grasp the left fridge door handle']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 10 System1 steps the same way, looking between them
```
