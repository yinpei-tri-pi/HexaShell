<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 16 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the sponge` - YOU (System1 5 of 17); stopped partway, `continue to reach for the sponge` finished it 12 of 12 times
2. `grasp the sponge` - S1 (17 of 17)
3. `carry the sponge to the cutting board` - S1 (27 of 29)
4. `scrub the cutting board` - S1 (30 of 30)
5. `move and release the sponge on the counter` - S1 (12 of 12)
6. `retract the arm` - S1 (30 of 30)

For example:

```python
robot.goto(..., subgoal='reach for the sponge')  # by hand, as the notes above say
for step in ['grasp the sponge',
             'carry the sponge to the cutting board',
             'scrub the cutting board',
             'move and release the sponge on the counter',
             'retract the arm']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
```

Other wordings System1 learned on this task: `lift the sponge`, `release the sponge`, `lower the sponge to the cutting board`, `release the sponge on the cutting board`, `go to the cutting board on the counter`, `carry the sponge to the counter`, `release the sponge on the counter`, `press the sponge against the cutting board`, `lower the sponge onto the cutting board`, `reach toward the sponge`.
