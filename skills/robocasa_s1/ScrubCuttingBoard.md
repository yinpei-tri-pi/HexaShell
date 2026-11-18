<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 16 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (3 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the sponge` - YOU (System1 5 of 17); stopped partway, `continue to reach for the sponge` finished it 12 of 12 times
2. `grasp the sponge` - S1 (17 of 17)
3. `carry the sponge to the cutting board` - S1 (27 of 29)
4. `scrub the cutting board` - S1 (30 of 30)
5. `move the sponge on the counter` - S1 (as part of 'move and release the sponge on the counter': 12 of 12)
6. `release the sponge on the counter` - S1 (as part of 'move and release the sponge on the counter': 12 of 12)
7. `retract the arm` - S1 (30 of 30)

One System1 step per cell, then look and decide (for example, step 2):

```python
r = robot.s1('grasp the sponge')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 3; partway - `continue to grasp the sponge`; failed - `grasp the sponge again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the sponge`, `reach toward the sponge`, `reach to the sponge`, `reach for the sponge on the counter`, `reach down to the sponge`, `reach to the sponge on the left`, `reach towards the sponge`
- grasp: `grasp the sponge`, `close the gripper on the sponge`
- lift: `lift the sponge`, `lift the sponge off the cutting board`
- carry: `carry the sponge to the cutting board`, `carry the sponge to the counter`, `move the sponge to the cutting board`, `carry the sponge to the coffee machine lid`, `carry the sponge away from the cutting board`, `carry the sponge to the left cutting board`, `move the arm backward`
- lower / release: `release the sponge`, `lower the sponge to the cutting board`, `release the sponge on the cutting board`, `release the sponge on the counter`, `lower the sponge onto the cutting board`, `release the sponge over the cutting board`, `place the sponge on the counter`, `release the sponge on the coffee machine lid`
- press: `press the sponge against the cutting board`
- retract: `retract the arm`, `retract the arm from the sponge`, `retract the arm from the cutting board`, `retract the arm away from the cutting board`, `retract the arm from the sponge on the counter`
- navigate: `go to the cutting board on the counter`, `go to the cutting board`, `reposition the base`, `reposition the base to face the cutting board`, `search for the cutting board on the counter`, `go to the sponge on the counter`, `navigate to the cutting board on the counter`, `search for a cutting board on the counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
