<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 21 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (10 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the top dishwasher rack` - S1 (30 of 30)
2. `push the rack into the dishwasher` - S1-CHECK (9 of 11); stopped partway, `continue to push the rack into the dishwasher` finished it 1 of 6 times - finish it yourself instead

For example:

```python
for step in ['reach to the top dishwasher rack',
             'push the rack into the dishwasher']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `pull the top dishwasher rack out`, `push the top dishwasher rack in`, `pull the rack out`, `push the rack in`, `hook the top dishwasher rack`, `reach the top dishwasher rack`, `pull the rack backward`, `push the top dishwasher rack forward`, `push the rack forward`, `reach toward the top dishwasher rack`.
