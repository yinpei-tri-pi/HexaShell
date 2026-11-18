<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 23 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the mushroom on the plate` - S1 (few tries seen)
2. `grasp the mushroom` - S1 (few tries seen)
3. `lift the mushroom` - S1 (as part of 'lift and carry the mushroom to the pan': few tries seen)
4. `carry the mushroom to the pan` - S1 (as part of 'lift and carry the mushroom to the pan': few tries seen)
5. `lower the mushroom into the pan and release` - S1 (few tries seen)
6. `retract the arm from the pan` - S1 (12 of 13)

For example:

```python
for step in ['reach for the mushroom on the plate',
             'grasp the mushroom',
             'lift the mushroom',
             'carry the mushroom to the pan',
             'lower the mushroom into the pan and release',
             'retract the arm from the pan']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `retract the arm`, `grasp the broccoli`, `grasp the broccoli again`, `grasp the hotdog bun`, `grasp the squash`, `grasp the kebab skewer`, `grasp the carrot`, `grasp the fish`, `lower the fish into the pan and release`, `grasp the egg`.
