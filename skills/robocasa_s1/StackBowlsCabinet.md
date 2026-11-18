<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 22 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (10 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the smaller bowl` - S1 (22 of 25)
2. `grasp the smaller bowl` - S1 (30 of 31)
3. `lift and carry the smaller bowl to the larger bowl` - S1 (30 of 30)
4. `lower the smaller bowl into the larger bowl and release` - S1 (23 of 23)
5. `reach for the larger bowl` - S1 (25 of 25)
6. `grasp the larger bowl` - S1 (29 of 31)
7. `lift and carry the stacked bowls to the open cabinet` - S1 (29 of 30)
8. `lower the stacked bowls into the cabinet and release` - S1 (30 of 30)
9. `retract the arm from the cabinet` - S1-CHECK (22 of 30)

For example:

```python
for step in ['reach for the smaller bowl',
             'grasp the smaller bowl',
             'lift and carry the smaller bowl to the larger bowl',
             'lower the smaller bowl into the larger bowl and release',
             'reach for the larger bowl',
             'grasp the larger bowl']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 3 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `retract the arm`, `reach and grasp the larger bowl`, `retract the arm from the open cabinet`, `lift the stacked bowls`, `reach and grasp the smaller bowl`, `lift and carry the smaller bowl to the larger bowl in the cabinet`, `carry the stacked bowls into the open cabinet`, `carry the smaller bowl to the larger bowl`, `lower the smaller bowl onto the larger bowl and release`, `lower and release the smaller bowl into the larger bowl`.
