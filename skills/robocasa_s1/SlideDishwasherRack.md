<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 21 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (10 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach to the top dishwasher rack` - S1 (30 of 30)
2. `push the rack into the dishwasher` - S1-CHECK (9 of 11); stopped partway, `continue to push the rack into the dishwasher` finished it 1 of 6 times - finish it yourself instead

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach to the top dishwasher rack')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach to the top dishwasher rack`; failed - `reach to the top dishwasher rack again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the dishwasher door handle`, `reach to the top dishwasher rack`, `reach for the dishwasher door handle`, `reach to the dishwasher door`, `reach toward the dishwasher door handle`, `reach to the dishwasher top rack`, `reach for the dishwasher door`, `reach to the top rack inside the dishwasher`
- grasp: `grasp the dishwasher door handle`, `hook the top dishwasher rack`, `grasp the rack`, `hook the dishwasher door handle`, `grasp the top dishwasher rack`, `grasp the bread on the rack`, `grasp the baguette on the rack`, `hook the front edge of the rack`
- pull: `pull the dishwasher door open`, `pull the rack out`, `pull the top dishwasher rack out`, `pull the rack outwards`, `pull the rack backward`, `pull the rack outward`, `pull the garlic clear of the rack`, `pull the steak clear of the rack`
- push: `push the dishwasher door closed`, `push the rack into the toaster oven`, `push the rack in`, `push the top dishwasher rack in`, `push the rack into the dishwasher`, `push the rack into the oven`, `push the rack inwards`, `push the dishwasher door the rest of the way open`
- lift: `lift the cake off the rack`, `lift the fish off the rack`
- carry: `carry the cup to the dishwasher`, `carry the bowl to the dishwasher`, `carry the bowl to the cup in the dishwasher`, `carry the cup to the dishwasher rack`, `carry the bowl to the dishwasher rack`, `move to the dishwasher door handle`, `move to the dishwasher door`, `carry the potato to the rack of the oven`
- lower / release: `release the cup in the dishwasher`, `release the rack`, `release the bagel onto the rack`, `release the baguette onto the rack`, `release the cup in the dishwasher rack`, `lower the cup into the dishwasher`, `lower the steak onto the rack of the oven`, `release the fish onto the rack`
- turn: `rotate to face the dishwasher`, `rotate left to face the dishwasher`, `turn to face the dishwasher`
- retract: `retract the arm from the rack`, `retract the arm from the dishwasher`, `retract the arm from the dishwasher rack`, `retract from the rack`, `retract the arm from the rack of the oven`, `retract from the dishwasher`, `retract the arm from the dishwasher door`, `retract the arm from the rack in the fridge`
- navigate: `go to the dishwasher`, `search for the dishwasher`, `reposition the base to face the dishwasher`, `go to the dishwasher under the counter`, `search for the dishwasher under the counter`, `rotate the base to face the dishwasher`, `reposition the base to align with the dishwasher`, `search for the rack of the oven`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
