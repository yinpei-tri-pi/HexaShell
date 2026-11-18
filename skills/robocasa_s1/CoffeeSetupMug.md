<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 18 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (11 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the mug` - YOU (System1 11 of 19); stopped partway, `continue to reach for the mug` finished it 8 of 8 times
2. `grasp the mug` - YOU (System1 5 of 19)
3. `lift the mug` - S1 (as part of 'lift and carry the mug to the coffee machine dispenser': 17 of 17)
4. `carry the mug to the coffee machine dispenser` - S1 (as part of 'lift and carry the mug to the coffee machine dispenser': 17 of 17)
5. `lower the mug under the coffee machine dispenser` - S1 (17 of 17)
6. `release the mug` - S1 (18 of 18)
7. `retract the arm` - S1-CHECK (22 of 28); stopped partway, `continue to retract the arm` finished it 2 of 20 times - finish it yourself instead

For example:

```python
robot.goto(..., subgoal='reach for the mug')  # by hand, as the notes above say
robot.goto(..., subgoal='grasp the mug')  # by hand, as the notes above say
for step in ['lift the mug',
             'carry the mug to the coffee machine dispenser',
             'lower the mug under the coffee machine dispenser',
             'release the mug',
             'retract the arm']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `grasp the red mug`, `grasp the green mug`, `reach toward the mug`, `retract the arm from the coffee machine`, `carry and place the mug under the coffee machine dispenser`, `grasp the red mug again`, `grasp the green mug again`, `reach to the mug`, `grasp the yellow mug`, `release the mug under the coffee machine dispenser`.
