<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 29 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (15 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the cabinet door handle` - S1 (16 of 16)
2. `grasp the cabinet door handle` - S1-CHECK (16 of 23); failed, `grasp the cabinet door handle again` did it 7 of 7 times
3. `pull the cabinet door open` - S1 (15 of 16)

For example:

```python
for step in ['reach to the cabinet door handle',
             'grasp the cabinet door handle',
             'pull the cabinet door open']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `pull the right cabinet door open`, `pull the left cabinet door open`, `grasp the right cabinet door handle`, `grasp the left cabinet door handle`, `grasp the left cabinet door handle again`, `reach to the left cabinet door handle`, `reach to the right cabinet door handle`, `grasp the right cabinet door handle again`, `reach for the cabinet door handle`, `reposition the gripper inside the right cabinet door and push it wider open`.
