<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 5 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the blender lid` - S1 (24 of 24)
2. `grasp the blender lid` - S1 (25 of 28); failed, `grasp the blender lid again` did it 3 of 3 times
3. `lift the blender lid` - S1 (8 of 8)
4. `carry the lid to the blender pitcher` - S1 (7 of 8)
5. `lower the lid onto the blender pitcher` - S1 (9 of 9)
6. `release the lid` - S1 (14 of 14)
7. `retract the arm` - S1 (28 of 29)

For example:

```python
for step in ['reach for the blender lid',
             'grasp the blender lid',
             'lift the blender lid',
             'carry the lid to the blender pitcher',
             'lower the lid onto the blender pitcher',
             'release the lid']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 1 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `release the blender lid`, `reach to the blender lid`, `retract the arm from the blender`, `grasp the lid`, `reach toward the blender lid`, `carry the blender lid to the blender pitcher`, `lower the blender lid onto the blender pitcher`, `lower the lid onto the pitcher`, `retract the arm from the blender pitcher`, `carry the lid to the top of the blender pitcher`.
