<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 22 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the milk` - S1 (few tries seen)
2. `grasp the milk` - S1 (few tries seen)
3. `lift the milk` - S1 (as part of 'lift and carry the milk to the cabinet': few tries seen)
4. `carry the milk to the cabinet` - S1 (as part of 'lift and carry the milk to the cabinet': few tries seen)
5. `lower the milk into the cabinet and release` - S1 (few tries seen)
6. `retract the arm from the cabinet` - S1-CHECK (12 of 18); stopped partway, `continue to retract the arm from the cabinet` finished it 0 of 12 times - finish it yourself instead

For example:

```python
for step in ['reach for the milk',
             'grasp the milk',
             'lift the milk',
             'carry the milk to the cabinet',
             'lower the milk into the cabinet and release',
             'retract the arm from the cabinet']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `retract the arm`, `grasp the cream cheese stick`, `grasp the cookie dough ball`, `grasp the pear again`, `grasp the condiment bottle`, `grasp the cookie dough ball again`, `grasp the garlic`, `grasp the tongs`, `grasp the liquor`, `lower the cookie dough ball into the cabinet and release`.
