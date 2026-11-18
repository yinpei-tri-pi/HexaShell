<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 19 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the stove rear-right knob` - S1-CHECK (4 of 6)
2. `grasp the stove rear-right knob` - YOU (precise contact)
3. `turn the stove rear-right knob clockwise` - YOU (System1 3 of 6); stopped partway, `continue to turn the stove rear-right knob clockwise` finished it 2 of 11 times - finish it yourself instead

For example:

```python
for step in ['reach to the stove rear-right knob']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then by hand, as the notes above say: robot.goto(..., subgoal='grasp the stove rear-right knob')
```

Other wordings System1 learned on this task: `reach to the stove front-left knob`, `grasp the stove front-left knob`, `turn off the stove front-left knob clockwise`, `turn off the knob clockwise`, `turn off the stove rear-right knob clockwise`, `reach to the stove front-right knob`, `grasp the stove front-right knob`, `reach to the stove rear-left knob`, `turn off the stove rear-left knob clockwise`, `reach for the stove rear-right knob`.
