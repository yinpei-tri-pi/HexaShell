<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 8 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach and grasp the pan` - S1-CHECK (27 of 37)
2. `pull the pan out of the cabinet` - S1 (24 of 28)
3. `search for the stove` - S1 (26 of 26)
4. `go to the stove` - S1-CHECK (19 of 26)
5. `carry the pan to the front right burner` - S1 (few tries seen)
6. `lower the pan onto the burner and release` - S1 (12 of 12)
7. `reach to the shrimp on the plate` - S1 (few tries seen)
8. `grasp the shrimp` - S1 (7 of 7)
9. `lift the shrimp` - S1 (7 of 7)
10. `carry the shrimp to the pan` - S1-CHECK (5 of 7)
11. `lower and release the shrimp onto the pan` - S1 (few tries seen)
12. `retract the arm from the pan` - S1 (15 of 15)
13. `reach for the stove front-right knob` - S1 (few tries seen)
14. `grasp the stove front-right knob` - YOU (precise contact)
15. `turn on the stove front-right knob counterclockwise` - YOU (precise contact); when it stops short, finishing it is yours (System1 seldom finishes a step it stopped in)

For example:

```python
for step in ['reach and grasp the pan',
             'pull the pan out of the cabinet',
             'search for the stove',
             'go to the stove',
             'carry the pan to the front right burner',
             'lower the pan onto the burner and release']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 7 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='grasp the stove front-right knob')
```

Other wordings System1 learned on this task: `grasp the pan`, `reach to the pan`, `grasp the fish`, `grasp the chicken drumstick`, `release the pan`, `grasp the steak`, `reach for the pan`, `turn on the stove front-left knob counterclockwise`, `retract the arm`, `carry the chicken drumstick to the pan`.
