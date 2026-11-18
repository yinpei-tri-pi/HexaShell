<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 3 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the mug in the cabinet` - S1 (13 of 13)
2. `grasp the mug` - S1-CHECK (17 of 21); failed, `grasp the mug again` did it 4 of 4 times
3. `pull the mug out of the cabinet` - S1 (6 of 6)
4. `carry the mug to the coffee machine dispenser` - S1 (14 of 15)
5. `release the mug under the dispenser` - S1 (10 of 10)
6. `reach to the coffee machine start button` - S1 (27 of 30); stopped partway, `continue to reach to the coffee machine start button` finished it 3 of 3 times
7. `press the start button` - S1 (12 of 12)
8. `retract the arm` - S1-CHECK (14 of 19); stopped partway, `continue to retract the arm` finished it 4 of 18 times - finish it yourself instead

For example:

```python
for step in ['reach to the mug in the cabinet',
             'grasp the mug',
             'pull the mug out of the cabinet',
             'carry the mug to the coffee machine dispenser',
             'release the mug under the dispenser',
             'reach to the coffee machine start button']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 2 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `press the coffee machine start button`, `retract the arm from the coffee machine`, `retract the arm from the mug`, `reach for the coffee machine start button`, `release the mug under the coffee machine dispenser`, `release the mug`, `reach for the mug in the cabinet`, `carry the mug under the coffee machine dispenser`, `align the mug under the coffee machine dispenser`, `grasp the red mug`.
