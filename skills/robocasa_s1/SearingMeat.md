<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 8 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the pan` - S1-CHECK (as part of 'reach and grasp the pan': 27 of 37)
2. `grasp the pan` - S1-CHECK (as part of 'reach and grasp the pan': 27 of 37)
3. `pull the pan out of the cabinet` - S1 (24 of 28); stopped partway, `continue to pull the pan out of the cabinet` finished it 4 of 4 times
4. `search for the stove` - S1 (26 of 26)
5. `go to the stove` - S1-CHECK (19 of 26); stopped partway, `continue to go to the stove` finished it 7 of 8 times
6. `carry the pan to the front right burner` - S1 (few tries seen)
7. `lower the pan onto the burner` - S1 (as part of 'lower the pan onto the burner and release': 12 of 12)
8. `release the pan` - S1 (7 of 7)
9. `reach to the shrimp on the plate` - S1 (few tries seen)
10. `grasp the shrimp` - S1 (7 of 7)
11. `lift the shrimp` - S1 (7 of 7)
12. `carry the shrimp to the pan` - S1-CHECK (5 of 7)
13. `lower and release the shrimp onto the pan` - S1 (few tries seen)
14. `retract the arm from the pan` - S1 (15 of 15)
15. `reach for the stove front-right knob` - S1 (few tries seen)
16. `grasp the stove front-right knob` - YOU (precise contact)
17. `turn on the stove front-right knob counterclockwise` - YOU (precise contact); stopped partway, `continue to turn on the stove front-right knob counterclockwise` finished it 0 of 13 times - finish it yourself instead

For example:

```python
for step in ['reach to the pan',
             'grasp the pan',
             'pull the pan out of the cabinet',
             'search for the stove',
             'go to the stove',
             'carry the pan to the front right burner']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 9 System1 steps the same way, looking between them
# then by hand, as the notes above say: robot.goto(..., subgoal='grasp the stove front-right knob')
```

Other wordings System1 learned on this task: `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`, `reach for the pan`, `turn on the stove front-left knob counterclockwise`, `retract the arm`, `carry the chicken drumstick to the pan`, `turn on the stove rear-right knob counterclockwise`, `reach to the pan in the cabinet`, `reach for the pan in the cabinet`.
