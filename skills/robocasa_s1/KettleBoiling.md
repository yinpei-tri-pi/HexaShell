<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle` - S1 (24 of 24)
2. `grasp the kettle` - S1-CHECK (27 of 32); failed, `grasp the kettle again` did it 4 of 5 times
3. `lift the kettle` - S1-CHECK (as part of 'lift and carry the kettle to the front-left stove burner': 16 of 19)
4. `carry the kettle to the front-left stove burner` - S1-CHECK (as part of 'lift and carry the kettle to the front-left stove burner': 16 of 19)
5. `lower the kettle onto the front-left stove burner` - S1 (20 of 20)
6. `release the kettle` - S1 (25 of 25)
7. `reach to the stove front-left knob` - S1 (15 of 16)
8. `grasp the stove front-left knob` - S1 (19 of 19)
9. `turn the stove front-left knob counterclockwise` - YOU (System1 7 of 18); stopped partway, `continue to turn the stove front-left knob counterclockwise` finished it 1 of 47 times - finish it yourself instead

For example:

```python
for step in ['reach to the kettle',
             'grasp the kettle',
             'lift the kettle',
             'carry the kettle to the front-left stove burner',
             'lower the kettle onto the front-left stove burner',
             'release the kettle']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 2 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='turn the stove front-left knob counterclockwise')
```

Other wordings System1 learned on this task: `retract the arm from the kettle`, `turn on the stove front-left knob counterclockwise`, `reach for the kettle`, `turn on the stove front-right knob counterclockwise`, `reach to the stove front-right knob`, `grasp the stove front-right knob`, `reach for the stove front-left knob`, `reach for the stove front-right knob`, `retract the arm`, `carry the kettle to the stove burner`.
