<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the cabinet door handle` - S1-CHECK (9 of 11)
2. `grasp the cabinet door handle` - S1 (9 of 10)
3. `pull the cabinet door open` - S1-CHECK (11 of 16); stopped partway, `continue to pull the cabinet door open` finished it 5 of 8 times
4. `reach to the bread in the cabinet` - S1 (22 of 24)
5. `grasp the bread` - S1 (24 of 27); stopped partway, `continue to grasp the bread` finished it 0 of 4 times - finish it yourself instead
6. `lift the bread out of the cabinet` - S1 (18 of 18)
7. `carry the bread to the basket` - S1 (few tries seen)
8. `lower the bread into the basket` - S1 (as part of 'lower the bread into the basket and release': few tries seen)
9. `release the bread` - S1 (as part of 'lower the bread into the basket and release': few tries seen)
10. `reach to the basket` - S1 (as part of 'reach and grasp the basket': few tries seen)
11. `grasp the basket` - S1 (as part of 'reach and grasp the basket': few tries seen)
12. `lift the basket` - S1 (few tries seen)
13. `search for the dining counter` - S1 (30 of 30)
14. `go to the dining counter` - S1 (29 of 30)
15. `lower the basket to the dining counter` - S1 (few tries seen)
16. `release the dining counter` - S1 (few tries seen)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the cabinet door handle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the cabinet door handle`; failed - `reach to the cabinet door handle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the bread`, `reach to the bread`, `reach to the cabinet door handle`, `reach to the cabinet door`, `reach toward the bread`, `reach to the bowl in the cabinet`, `reach for the cabinet door handle`, `reach to the pan in the cabinet`
- grasp: `grasp the bread`, `grasp the cabinet door handle`, `grasp the bread on the right`, `grasp the bread on the left`, `grasp the bread flat`, `grasp the bread on the left plate`, `grasp the bread on the right plate`, `grasp the cabinet right door handle`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`, `pull the condiment bottle out of the cabinet`, `pull the spray out of the cabinet`, `pull the mug out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`, `push the right door of the cabinet closed`, `push the left door of the cabinet closed`, `push the cabinet door above the stove closed`
- lift: `lift the bowl out of the cabinet`, `lift the bread`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`, `lift the liquor out of the cabinet`, `lift the cup out of the cabinet`, `lift the mug out of the cabinet`, `lift the cinnamon bottle out of the cabinet`
- carry: `carry the bread to the cutting board`, `carry the bread to the plate`, `carry the bread to the bowl`, `carry the bar soap into the cabinet`, `carry the bread to the plate on the counter`, `carry the pizza cutter to the dining counter`, `carry the candle to the dining counter`, `carry the ice cube tray to the dining counter`
- lower / release: `release the bread on the cutting board`, `release the shaker in the cabinet`, `release the bowl in the cabinet`, `release the condiment bottle in the cabinet`, `release the mug in the cabinet`, `release the wooden spoon in the cabinet`, `lower the candle to the dining counter`, `release the pizza cutter on the dining counter`
- turn: `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the bread`, `retract the arm from the cabinet door`, `retract the arm from the dining counter`, `retract the cinnamon bottle from the cabinet`, `retract the arm from the plate on the dining counter`, `retract the arm from the cabinet on the right`, `retract the cheese grater from the cabinet`
- navigate: `search for the dining counter`, `go to the dining counter`, `search for the cabinet`, `go to the tray on the dining counter`, `go to the cabinet`, `go to the plate on the dining counter`, `search for the plate on the dining counter`, `search for a tray on the dining counter`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
