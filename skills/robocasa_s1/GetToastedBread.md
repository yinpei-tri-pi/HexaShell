<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 26 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the toaster lever` - S1 (30 of 30)
2. `push the toaster lever down` - S1 (30 of 30)
3. `retract the arm from the toaster lever` - S1 (few tries seen)
4. `move over the toaster and wait for the bread` - S1 (few tries seen)
5. `reach to the bread` - S1 (as part of 'reach and grasp the bread': 27 of 27)
6. `grasp the bread` - S1 (as part of 'reach and grasp the bread': 27 of 27)
7. `lift the bread` - S1 (15 of 15)
8. `search for the plate on the dining counter` - S1 (29 of 30)
9. `go to the plate on the dining counter` - S1 (29 of 30)
10. `carry the bread to the plate` - YOU (System1 16 of 27); stopped partway, `continue to carry the bread to the plate` finished it 11 of 11 times
11. `lower the bread onto the plate and release` - S1 (30 of 30)
12. `retract the arm` - S1 (30 of 30)

For example:

```python
for step in ['reach to the toaster lever',
             'push the toaster lever down',
             'retract the arm from the toaster lever',
             'move over the toaster and wait for the bread',
             'reach to the bread',
             'grasp the bread']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 3 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='carry the bread to the plate')
```

Other wordings System1 learned on this task: `grasp the sandwich bread`, `lift the sandwich bread`, `carry the sandwich bread to the plate`, `press the toaster lever down`, `lower the sandwich bread onto the plate and release`, `wait for the bread to pop up`, `retract the arm from the plate`, `lift the sandwich bread out of the toaster`, `reach to the sandwich bread`, `carry the sandwich bread to the plate on the dining counter`.
