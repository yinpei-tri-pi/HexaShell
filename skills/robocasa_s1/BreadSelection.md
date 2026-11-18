<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 14 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (2 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the croissant` - S1 (6 of 6)
2. `grasp the croissant` - S1 (15 of 15)
3. `lift the croissant` - S1 (as part of 'lift and carry the croissant to the cutting board': 14 of 14)
4. `carry the croissant to the cutting board` - S1 (14 of 14)
5. `lower the croissant onto the cutting board` - S1 (as part of 'lower the croissant onto the cutting board and release': 15 of 15)
6. `release the croissant` - S1 (as part of 'lower the croissant onto the cutting board and release': 15 of 15)
7. `reach for the jar of jam in the cabinet` - S1-CHECK (12 of 15); stopped partway, `continue to reach for the jar of jam in the cabinet` finished it 2 of 3 times
8. `grasp the jar of jam` - S1 (31 of 32)
9. `carry the jar of jam to the cutting board` - S1 (26 of 27)
10. `release the jar of jam on the cutting board` - S1 (15 of 15)
11. `retract the arm` - S1 (23 of 26); stopped partway, `continue to retract the arm` finished it 4 of 4 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the croissant')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the croissant`; failed - `reach to the croissant again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the cabinet door handle`, `reach to the cabinet door`, `reach to the croissant`, `reach for the croissant`, `reach to the bowl in the cabinet`, `reach for the cutting board`, `reach for the cabinet door handle`, `reach to the pan in the cabinet`
- grasp: `grasp the croissant`, `grasp the cabinet door handle`, `grasp the cutting board`, `grasp the croissant on the right`, `grasp the cabinet right door handle`, `grasp the croissant on the left`, `grasp the cabinet left door handle`, `hook the cutting board outside`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`, `pull the condiment bottle out of the cabinet`, `pull the spray out of the cabinet`, `pull the mug out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`, `push the right door of the cabinet closed`, `push the cutting board under the water`, `push the left door of the cabinet closed`
- lift: `lift the cutting board`, `lift the bowl out of the cabinet`, `lift the croissant`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`, `lift the liquor out of the cabinet`, `lift the cup out of the cabinet`, `lift the mug out of the cabinet`
- carry: `carry the bread to the cutting board`, `carry the cheese to the cutting board`, `carry the knife to the cutting board`, `carry the potato to the cutting board`, `carry the croissant to the plate`, `carry the onion to the cutting board`, `carry the bell pepper to the cutting board`, `carry the sponge to the cutting board`
- lower / release: `release the cutting board`, `release the bread on the cutting board`, `lower the cutting board into the sink`, `release the condiment bottle next to the cutting board`, `release the shaker in the cabinet`, `release the cheese on the cutting board`, `release the bowl in the cabinet`, `release the knife on the cutting board`
- turn: `turn to the cutting board on the counter`, `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press the sponge against the cutting board`, `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the cutting board`, `retract the arm from the cabinet door`, `retract the cinnamon bottle from the cabinet`, `retract the arm away from the cutting board`, `retract the arm from the cabinet on the right`, `retract the cheese grater from the cabinet`, `retract the tupperware from the cabinet`
- navigate: `search for the cabinet`, `go to the cabinet`, `go to the cutting board on the counter`, `search for the cutting board on the counter`, `go back to the cabinet`, `go to the glass cup in the cabinet`, `search for the glass cup in the cabinet`, `go to the spray in the cabinet`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
