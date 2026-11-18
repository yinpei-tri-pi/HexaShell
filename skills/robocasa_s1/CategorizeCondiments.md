<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 2 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the shaker` - S1 (7 of 7)
2. `grasp the shaker` - S1 (14 of 15)
3. `lift the shaker` - S1 (as part of 'lift and carry the shaker to the white shaker in the cabinet': few tries seen)
4. `carry the shaker to the white shaker in the cabinet` - S1 (as part of 'lift and carry the shaker to the white shaker in the cabinet': few tries seen)
5. `release the shaker next to the white shaker` - S1 (few tries seen)
6. `reach for the condiment bottle` - S1 (13 of 13)
7. `grasp the condiment bottle` - S1 (25 of 26)
8. `lift the condiment bottle` - S1 (as part of 'lift and carry the condiment bottle to the red condiment bottle in the cabinet': few tries seen)
9. `carry the condiment bottle to the red condiment bottle in the cabinet` - S1 (as part of 'lift and carry the condiment bottle to the red condiment bottle in the cabinet': few tries seen)
10. `release the condiment bottle next to the red condiment bottle` - S1 (few tries seen)
11. `retract the arm` - S1-CHECK (14 of 19); stopped partway, `continue to retract the arm` finished it 11 of 13 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the shaker')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the shaker`; failed - `reach for the shaker again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the cabinet door handle`, `reach to the cabinet door`, `reach to the shaker`, `reach for the condiment bottle`, `reach for the shaker`, `reach to the condiment bottle`, `reach to the bowl in the cabinet`, `reach for the cabinet door handle`
- grasp: `grasp the shaker`, `grasp the condiment bottle`, `grasp the cabinet door handle`, `grasp the shaker on the right`, `grasp the shaker on the left`, `grasp the cabinet right door handle`, `grasp the cabinet left door handle`, `grasp the condiment bottle on the right`
- pull: `pull the cabinet door open`, `pull the pan out of the cabinet`, `pull the shaker out of the cabinet`, `pull the bowl out of the cabinet`, `pull the kettle out of the cabinet`, `pull the condiment bottle out of the cabinet`, `pull the spray out of the cabinet`, `pull the mug out of the cabinet`
- push: `push the cabinet door closed`, `push the cabinet right door closed`, `push the cabinet left door closed`, `push the cabinet door the rest of the way open`, `close the cabinet door`, `push the right door of the cabinet closed`, `push the left door of the cabinet closed`, `push the cabinet door above the stove closed`
- lift: `lift the condiment bottle`, `lift the bowl out of the cabinet`, `lift the shaker`, `lift the shaker out of the cabinet`, `lift the kettle out of the cabinet`, `lift the liquor out of the cabinet`, `lift the cup out of the cabinet`, `lift the mug out of the cabinet`
- carry: `carry the shaker to the counter next to the stove`, `carry the condiment bottle next to the cutting board`, `carry the bar soap into the cabinet`, `carry the condiment bottle to the counter next to the cutting board`, `carry the shaker to the counter next to the mixing bowl`, `carry the sponge into the cabinet`, `carry the condiment bottle to the top shelf of the fridge`, `carry the shaker to the mixing bowl`
- lower / release: `release the shaker`, `release the condiment bottle`, `release the condiment bottle next to the cutting board`, `release the shaker in the cabinet`, `release the bowl in the cabinet`, `release the condiment bottle in the cabinet`, `release the mug in the cabinet`, `release the wooden spoon in the cabinet`
- turn: `rotate the mug in the cabinet so the handle faces right`, `turn to face the cabinet`
- press: `press against the cabinet doors`
- retract: `retract the arm from the cabinet`, `retract the arm from the shaker`, `retract the arm from the condiment bottle`, `retract the arm from the cabinet door`, `retract the arm with the shaker`, `retract the cinnamon bottle from the cabinet`, `retract the arm from the cabinet on the right`, `retract the cheese grater from the cabinet`
- navigate: `search for the cabinet`, `go to the cabinet`, `go back to the cabinet`, `go to the glass cup in the cabinet`, `search for the glass cup in the cabinet`, `go to the spray in the cabinet`, `go to the liquor in the cabinet`, `search for the spray in the cabinet`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
