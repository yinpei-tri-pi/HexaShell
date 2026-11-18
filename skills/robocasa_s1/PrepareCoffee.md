<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 3 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the mug in the cabinet` - S1 (13 of 13)
2. `grasp the mug` - S1-CHECK (17 of 21); failed, `grasp the mug again` did it 4 of 4 times
3. `pull the mug out of the cabinet` - S1 (6 of 6)
4. `carry the mug to the coffee machine dispenser` - S1 (14 of 15)
5. `release the mug under the dispenser` - S1 (10 of 10)
6. `reach to the coffee machine start button` - S1-ONCE (System1 27 of 30)
7. `press the start button` - S1-ONCE (System1 12 of 12)
8. `retract the arm` - S1-CHECK (14 of 19); stopped partway, `continue to retract the arm` finished it 4 of 18 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the mug in the cabinet')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the mug in the cabinet`; failed - `reach to the mug in the cabinet again` (after putting things right); no better after that - do it yourself.

Steps 6, 7 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the coffee machine start button`, `reach to the mug in the cabinet`, `reach for the coffee machine start button`, `reach for the mug in the cabinet`, `reach to the mug`, `reach to the mug on the shelf`, `reach for the mug`, `reach for the mug on the shelf`
- grasp: `grasp the mug`, `grasp the red mug`, `grasp the green mug`
- pull: `pull the mug out of the cabinet`, `pull the mug off the shelf`, `pull the mug back from the shelf`, `pull the red mug out of the cabinet`
- push: `push the start button`
- lift: `lift the mug out of the cabinet`, `lift the mug off the shelf`, `lift the mug clear of the cabinet`, `lift the red mug off the shelf`, `lift the mug`, `lift the red mug off the cabinet shelf`
- carry: `carry the mug to the coffee machine dispenser`, `carry the mug under the coffee machine dispenser`, `carry the mug to the coffee machine`, `carry the red mug to the coffee machine dispenser`, `move the mug under the coffee machine dispenser`, `carry the mug down toward the coffee machine dispenser`, `carry the mug down to the coffee machine`, `carry the mug out of the cabinet toward the coffee machine dispenser`
- lower / release: `release the mug under the coffee machine dispenser`, `release the mug`, `release the mug under the dispenser`, `lower the mug under the coffee machine dispenser`, `release the red mug under the dispenser`, `release the red mug under the coffee machine dispenser`, `release the red mug`, `lower the green mug under the coffee machine dispenser`
- press: `press the coffee machine start button`, `press the start button`, `press the start button on the coffee machine`
- retract: `retract the arm`, `retract the arm from the coffee machine`, `retract the arm from the mug`, `retract the arm from the coffee machine start button`, `retract the arm from the green mug under the coffee machine dispenser`, `retract the arm from the yellow mug under the coffee machine dispenser`, `retract the arm from the red mug`
- navigate: `search for the coffee machine on the counter`, `go to the coffee machine on the counter`, `go to the coffee machine`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
