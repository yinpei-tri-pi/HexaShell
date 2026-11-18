<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 18 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (11 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the mug` - YOU (System1 11 of 19); stopped partway, `continue to reach for the mug` finished it 8 of 8 times
2. `grasp the mug` - YOU (System1 5 of 19)
3. `lift the mug` - S1 (as part of 'lift and carry the mug to the coffee machine dispenser': 17 of 17)
4. `carry the mug to the coffee machine dispenser` - S1 (as part of 'lift and carry the mug to the coffee machine dispenser': 17 of 17)
5. `lower the mug under the coffee machine dispenser` - S1 (17 of 17)
6. `release the mug` - S1 (18 of 18)
7. `retract the arm` - S1-CHECK (22 of 28); stopped partway, `continue to retract the arm` finished it 2 of 20 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 3):

```python
r = robot.s1('lift the mug')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 4; partway - `continue to lift the mug`; failed - `lift the mug again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the mug`, `reach toward the mug`, `reach to the mug`, `reach for the red mug`, `reach toward the red mug`, `reach down to the mug`, `reach toward the green mug`, `reach towards the green mug`
- grasp: `grasp the mug`, `grasp the red mug`, `grasp the green mug`, `grasp the yellow mug`, `close the gripper on the mug`, `grasp the coffee machine lever`, `grasp the lid`
- pull: `pull the coffee machine lever up`
- push: `push the coffee machine lever up`, `push the coffee machine lever`
- lift: `lift the mug`, `lift the red mug`, `lift the yellow mug`
- carry: `carry the mug to the coffee machine dispenser`, `carry the yellow mug to the coffee machine dispenser`, `carry the red mug to the coffee machine dispenser`, `carry the mug under the coffee machine dispenser`, `carry the green mug to the coffee machine dispenser`
- lower / release: `release the mug under the coffee machine dispenser`, `release the red mug under the coffee machine dispenser`, `release the yellow mug under the coffee machine dispenser`, `release the coffee machine lever`, `release the mug under the dispenser`, `lower the mug under the coffee machine dispenser`, `release the mug`, `place the mug under the coffee machine dispenser`
- press: `press the coffee machine button`
- retract: `retract the arm`, `retract the arm from the coffee machine`, `retract the arm from the coffee machine dispenser`, `retract the arm from the mug`, `retract the arm away from the coffee machine dispenser`, `retract the arm from the red mug`, `retract the arm from the green mug`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
