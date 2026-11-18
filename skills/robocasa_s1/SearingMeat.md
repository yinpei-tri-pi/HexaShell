<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 8 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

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
13. `lower the shrimp onto the pan` - S1 (as part of 'lower and release the shrimp onto the pan': few tries seen)
14. `release the shrimp` - S1 (as part of 'lower and release the shrimp onto the pan': few tries seen)
15. `retract the arm from the pan` - S1 (15 of 15)
16. `reach for the stove front-right knob` - S1-ONCE (System1 1 of 1)
17. `grasp the stove front-right knob` - S1-ONCE (System1 3 of 3)
18. `turn on the stove front-right knob counterclockwise` - S1-ONCE (System1 1 of 4)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the pan')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the pan`; failed - `reach to the pan again` (after putting things right); no better after that - do it yourself.

Steps 16, 17, 18 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the pan`, `reach for the pan`, `reach to the pan in the cabinet`, `reach for the pan in the cabinet`, `reach to the stove rear-right knob`, `reach to the stove front-left knob`, `reach to the chicken drumstick`, `reach for the stove rear-left knob`
- grasp: `grasp the pan`, `grasp the fish`, `grasp the chicken drumstick`, `grasp the steak`, `grasp the shrimp`, `grasp the stove front-left knob`, `grasp the stove rear-left knob`, `grasp the stove front-right knob`
- pull: `pull the pan out of the cabinet`, `pull the pan out of the shelf`, `pull the pan out of the cabinet toward the rear right burner`, `pull the pan from the shelf`, `pull the pan from the cabinet shelf`, `pull the pan off the shelf`, `pull the pan back`, `pull the pan backward out of the cabinet`
- lift: `lift the chicken drumstick`, `lift the fish`, `lift the steak`, `lift the fish off the plate`, `lift the shrimp`, `lift the pan`, `lift the steak off the counter`, `lift the shrimp off the plate`
- carry: `carry the chicken drumstick to the pan`, `carry the pan to the rear right burner`, `carry the steak to the pan`, `carry the pan to the rear left burner`, `carry the shrimp to the pan`, `carry the fish to the pan`, `carry the pan to the front left burner`, `carry the pan to the rear right burner on the stove`
- lower / release: `release the pan`, `release the pan onto the burner`, `release the chicken drumstick onto the pan`, `release the fish onto the pan`, `release the steak onto the pan`, `release the shrimp onto the pan`, `release the pan onto the rear left burner`, `release the stove front-right knob`
- turn: `turn on the stove front-left knob counterclockwise`, `turn on the stove rear-right knob counterclockwise`, `turn on the stove rear-left knob counterclockwise`, `turn on the stove front-right knob counterclockwise`, `turn on the knob counterclockwise`, `turn on the stove rear-center knob counterclockwise`, `turn on the rear-right knob counterclockwise`, `turn on the stove front-center knob counterclockwise`
- retract: `retract the arm from the pan`, `retract the arm`, `retract the pan from the cabinet`, `retract the arm with the pan`, `retract the arm from the stove`, `retract the arm from the stove knob`, `retract the arm from the steak`, `retract the arm to pull the pan out of the cabinet`
- navigate: `go to the stove`, `search for the stove`, `go to the rear right burner on the stove`, `search for the rear right burner on the stove`, `search for the fish on the counter`, `search for the front right burner on the stove`, `go to the front right burner on the stove`, `go to the front left burner on the stove`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
