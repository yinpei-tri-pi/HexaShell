<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 30 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (14 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the right drawer handle` - S1 (14 of 14)
2. `grasp the right drawer handle` - S1-CHECK (14 of 23); failed, `grasp the right drawer handle again` did it 9 of 9 times
3. `pull the right drawer open` - S1 (14 of 14)

For example:

```python
for step in ['reach to the right drawer handle',
             'grasp the right drawer handle',
             'pull the right drawer open']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `grasp the left drawer handle`, `grasp the left drawer handle again`, `pull the left drawer open`, `pull the drawer open`, `grasp the handle`, `reach to the left drawer handle`, `reach for the right drawer handle`, `grasp the drawer handle`, `pull the left drawer open again`, `pull the drawer open again`.
