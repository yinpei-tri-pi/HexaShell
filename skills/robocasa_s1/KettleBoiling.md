<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 12 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the kettle` - S1 (24 of 24)
2. `grasp the kettle` - S1-CHECK (27 of 32)
3. `lift and carry the kettle to the front-left stove burner` - S1-CHECK (16 of 19)
4. `lower the kettle onto the front-left stove burner` - S1 (20 of 20)
5. `release the kettle` - S1 (25 of 25)
6. `reach to the stove front-left knob` - S1 (15 of 16)
7. `grasp the stove front-left knob` - S1 (19 of 19)
8. `turn the stove front-left knob counterclockwise` - YOU (System1 7 of 18); when it stops short, finishing it is yours (System1 seldom finishes a step it stopped in)

For example:

```python
for step in ['reach to the kettle',
             'grasp the kettle',
             'lift and carry the kettle to the front-left stove burner',
             'lower the kettle onto the front-left stove burner',
             'release the kettle',
             'reach to the stove front-left knob']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 1 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='turn the stove front-left knob counterclockwise')
```

Other wordings System1 learned on this task: `retract the arm from the kettle`, `turn on the stove front-left knob counterclockwise`, `reach for the kettle`, `turn on the stove front-right knob counterclockwise`, `reach to the stove front-right knob`, `grasp the stove front-right knob`, `lift the kettle`, `reach for the stove front-left knob`, `lift and carry the kettle to the stove front-right burner`, `reach for the stove front-right knob`.
