<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `back up the base` - S1 (23 of 23)
2. `reach and grasp the right fridge door handle` - S1 (22 of 24)
3. `pull the right fridge door open` - S1 (24 of 24)
4. `reach and grasp the left fridge door handle` - S1 (21 of 24)
5. `pull the left fridge door open` - S1 (22 of 24)
6. `move the base forward` - S1 (21 of 21)
7. `reach and grasp the strawberry` - S1 (6 of 6)
8. `lift and retract the strawberry` - S1 (13 of 13)
9. `search for the pancake on the dining counter` - S1 (17 of 18)
10. `go to the pancake on the dining counter` - S1-CHECK (16 of 19)
11. `carry the strawberry to the pancake` - S1-CHECK (18 of 22)
12. `lower the strawberry onto the pancake and release` - S1 (28 of 28)
13. `retract the arm` - S1 (33 of 34)

For example:

```python
for step in ['back up the base',
             'reach and grasp the right fridge door handle',
             'pull the right fridge door open',
             'reach and grasp the left fridge door handle',
             'pull the left fridge door open',
             'move the base forward']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 7 System1 steps the same way, looking between them
```
