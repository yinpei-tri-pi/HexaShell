<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 22 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (10 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the smaller bowl` - S1 (22 of 25); stopped partway, `continue to reach for the smaller bowl` finished it 3 of 3 times
2. `grasp the smaller bowl` - S1 (30 of 31)
3. `lift the smaller bowl` - S1 (as part of 'lift and carry the smaller bowl to the larger bowl': 30 of 30)
4. `carry the smaller bowl to the larger bowl` - S1 (as part of 'lift and carry the smaller bowl to the larger bowl': 30 of 30)
5. `lower the smaller bowl into the larger bowl` - S1 (as part of 'lower the smaller bowl into the larger bowl and release': 23 of 23)
6. `release the smaller bowl` - S1 (as part of 'lower the smaller bowl into the larger bowl and release': 23 of 23)
7. `reach for the larger bowl` - S1 (25 of 25)
8. `grasp the larger bowl` - S1 (29 of 31)
9. `lift the stacked bowls` - S1 (as part of 'lift and carry the stacked bowls to the open cabinet': 29 of 30)
10. `carry the stacked bowls to the open cabinet` - S1 (as part of 'lift and carry the stacked bowls to the open cabinet': 29 of 30)
11. `lower the stacked bowls into the cabinet and release` - S1 (30 of 30)
12. `retract the arm from the cabinet` - S1-CHECK (22 of 30); stopped partway, `continue to retract the arm from the cabinet` finished it 5 of 15 times

For example:

```python
for step in ['reach for the smaller bowl',
             'grasp the smaller bowl',
             'lift the smaller bowl',
             'carry the smaller bowl to the larger bowl',
             'lower the smaller bowl into the larger bowl',
             'release the smaller bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 6 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `retract the arm`, `retract the arm from the open cabinet`, `carry the stacked bowls into the open cabinet`, `lower the smaller bowl onto the larger bowl and release`, `lower the stacked bowls into the open cabinet and release`, `retract the arm from the bowls`, `reach to the smaller bowl`, `go to the open cabinet`, `lower the stacked bowls onto the cabinet shelf and release`.
