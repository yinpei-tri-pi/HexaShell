<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 27 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (8 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the toast in the toaster` - S1 (20 of 21)
2. `grasp the toast` - YOU (System1 27 of 50); failed, `grasp the toast again` did it 25 of 25 times
3. `lift the toast` - S1 (as part of 'lift and carry the toast to the plate on the left': 8 of 8)
4. `carry the toast to the plate on the left` - S1 (as part of 'lift and carry the toast to the plate on the left': 8 of 8)
5. `lower the toast to the plate` - S1 (21 of 21)
6. `release the toast on the plate` - S1 (20 of 20)
7. `retract the arm from the plate` - S1 (21 of 22)

For example:

```python
for step in ['reach to the toast in the toaster']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then by hand, as the notes above say: robot.goto(..., subgoal='grasp the toast')
```

Other wordings System1 learned on this task: `retract the arm`, `lift the toast out of the toaster`, `carry the toast to the plate`, `lower the toast onto the plate and release`, `grasp the toasted item`, `carry the toasted item to the plate`, `release the toast onto the plate`, `lift the toasted item out of the toaster`, `lower the toasted item onto the plate and release`, `grasp the toasted item again`.
