<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 25 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the eggplant in the sink` - S1 (few tries seen)
2. `grasp the eggplant` - S1 (few tries seen)
3. `lift the eggplant out of the sink` - S1 (few tries seen)
4. `carry the eggplant to the plate on the counter` - S1 (few tries seen)
5. `lower the eggplant onto the plate and release` - S1 (few tries seen)
6. `retract the arm from the plate` - S1 (14 of 14)

For example:

```python
for step in ['reach for the eggplant in the sink',
             'grasp the eggplant',
             'lift the eggplant out of the sink',
             'carry the eggplant to the plate on the counter',
             'lower the eggplant onto the plate and release',
             'retract the arm from the plate']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `retract the arm`, `grasp the lime`, `grasp the lemon wedge`, `retract the arm from the plate on the counter`, `grasp the bell pepper`, `grasp the avocado`, `grasp the lime again`, `grasp the carrot again`, `grasp the cheese`, `reach and grasp the lemon`.
