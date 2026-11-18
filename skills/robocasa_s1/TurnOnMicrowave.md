<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 23 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (23 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the microwave start button` - S1 (30 of 30)
2. `press the start button` - S1 (30 of 30)
3. `retract the arm` - S1 (27 of 30); stopped partway, `continue to retract the arm` finished it 0 of 6 times - finish it yourself instead

For example:

```python
for step in ['reach to the microwave start button',
             'press the start button',
             'retract the arm']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `press the microwave start button`, `press the microwave start button again`, `retract the arm from the microwave`, `reach toward the microwave start button`, `close the gripper`, `reach and align with the microwave start button`, `reach the microwave start button`, `press the start button on the microwave`, `reach to the start button`, `close the gripper and position the arm`.
