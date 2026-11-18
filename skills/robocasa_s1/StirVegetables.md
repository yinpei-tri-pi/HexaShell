<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 11 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the corn` - S1 (few tries seen)
2. `grasp the corn` - S1 (few tries seen)
3. `carry the corn to the pot` - S1 (few tries seen)
4. `lower the corn into the pot and release` - S1 (few tries seen)
5. `reach for the tomato` - S1 (few tries seen)
6. `grasp the tomato` - S1 (few tries seen)
7. `carry the tomato to the pot` - S1 (few tries seen)
8. `lower and release the tomato into the pot` - S1 (few tries seen)
9. `reach for the spatula` - S1 (28 of 30)
10. `grasp the spatula` - S1 (30 of 32)
11. `carry the spatula to the pot` - S1 (30 of 30)
12. `lower the spatula into the pot` - S1 (30 of 30)
13. `stir the vegetables in the pot` - YOU (System1 4 of 22); stopped partway, `continue to stir the vegetables in the pot` finished it 6 of 130 times - finish it yourself instead

For example:

```python
for step in ['reach for the corn',
             'grasp the corn',
             'carry the corn to the pot',
             'lower the corn into the pot and release',
             'reach for the tomato',
             'grasp the tomato']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 6 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='stir the vegetables in the pot')
```

Other wordings System1 learned on this task: `retract the arm from the pot`, `lift the spatula`, `stir the vegetables`, `grasp the broccoli`, `grasp the cucumber`, `grasp the sweet potato`, `retract the arm`, `reach to the spatula`, `reach for the broccoli`, `grasp the lime`.
