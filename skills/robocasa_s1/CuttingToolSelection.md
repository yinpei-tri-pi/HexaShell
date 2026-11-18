<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 4 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the peeler in the drawer` - S1 (few tries seen)
2. `grasp the peeler` - S1-CHECK (15 of 20); failed, `grasp the peeler again` did it 3 of 5 times
3. `lift the peeler` - S1 (as part of 'lift and carry the peeler to the cutting board': 11 of 11)
4. `carry the peeler to the cutting board` - S1 (as part of 'lift and carry the peeler to the cutting board': 11 of 11)
5. `lower the peeler onto the cutting board` - S1 (as part of 'lower the peeler onto the cutting board and release': 12 of 12)
6. `release the peeler` - S1 (as part of 'lower the peeler onto the cutting board and release': 12 of 12)
7. `retract the arm` - S1 (39 of 42)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the peeler in the drawer')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the peeler in the drawer`; failed - `reach for the peeler in the drawer again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the drawer handle`, `reach to the knife in the drawer`, `reach to the drawer front`, `reach for the drawer handle`, `reach to the drawer`, `reach for the cutting board`, `reach to the cutting board`, `reach to the straw in the drawer`
- grasp: `grasp the drawer handle`, `grasp the peeler`, `grasp the cutting board`, `hook the cutting board outside`, `hook the drawer handle`, `grasp the drawer edge`, `grasp the bar in the drawer`, `grasp the knife`
- pull: `pull the drawer open`, `pull the drawer further open`, `pull the drawer wider`, `pull the drawer wider open`, `pull the drawer fully open`, `pull the drawer partially open`, `open the drawer`, `pull the drawer handle`
- push: `push the drawer closed`, `push the drawer wider open`, `press the drawer firmly closed`, `push the drawer`, `push the cutting board under the water`, `push the drawer wider`, `push the drawer further open`, `push the cutting board forward`
- lift: `lift the straw out of the drawer`, `lift the cutting board`, `lift the tongs out of the drawer`, `lift the knife out of the drawer`, `lift the pizza cutter out of the drawer`, `lift the bar out of the drawer`, `lift the measuring cup out of the drawer`, `lift the peeler`
- carry: `carry the bread to the cutting board`, `carry the cheese to the cutting board`, `carry the knife to the cutting board`, `carry the potato to the cutting board`, `carry the onion to the cutting board`, `carry the bell pepper to the cutting board`, `carry the sponge to the cutting board`, `carry the avocado to the cutting board`
- lower / release: `release the cutting board`, `release the drawer handle`, `release the bread on the cutting board`, `lower the cutting board into the sink`, `release the condiment bottle next to the cutting board`, `release the cheese on the cutting board`, `release the knife on the cutting board`, `release the spray bottle next to the cutting board`
- turn: `turn to the cutting board on the counter`, `rotate to face the drawer`, `turn to face the open drawer`
- press: `press the sponge against the cutting board`
- retract: `retract the arm from the cutting board`, `retract the arm from the drawer`, `retract the arm from the drawer handle`, `retract from the drawer handle`, `retract the arm away from the cutting board`, `retract the arm from the peeler`, `retract the arm from the cutting board on the right`, `retract from the drawer`
- navigate: `go to the cutting board on the counter`, `search for the cutting board on the counter`, `go to the drawer`, `search for the drawer`, `reposition the base to face the drawer`, `go to the cutting board with the fish on the counter`, `search for the cutting board with the fish on the counter`, `reposition the base to align with the drawer`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
