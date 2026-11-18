<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 21 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the colander` - S1 (18 of 18)
2. `grasp the colander` - S1 (30 of 31)
3. `carry the colander to the sink` - S1 (29 of 30)
4. `lower the colander in the sink` - S1 (as part of 'lower and release the colander in the sink': 17 of 17)
5. `release the colander` - S1 (as part of 'lower and release the colander in the sink': 17 of 17)
6. `reach to the apple` - S1 (6 of 6)
7. `grasp the apple` - S1 (8 of 8)
8. `lift the apple` - S1 (as part of 'lift and carry the apple to the colander': few tries seen)
9. `carry the apple to the colander` - S1 (as part of 'lift and carry the apple to the colander': few tries seen)
10. `lower the apple into the colander` - S1 (as part of 'lower the apple into the colander and release': few tries seen)
11. `release the apple` - S1 (as part of 'lower the apple into the colander and release': few tries seen)
12. `retract the arm from the colander` - S1 (few tries seen)
13. `reach to the sink faucet handle` - S1-ONCE (System1 16 of 17)
14. `grasp the sink faucet handle` - S1-ONCE (System1 29 of 32)
15. `turn on the sink faucet handle` - S1-ONCE (System1 18 of 30)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the colander')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the colander`; failed - `reach for the colander again` (after putting things right); no better after that - do it yourself.

Steps 13, 14, 15 are on a control: no continue or again there - after System1's one try, check it chose the one the task names and that it took, else do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the sink faucet handle`, `reach for the sink faucet handle`, `reach to the sink spout`, `reach for the apple`, `reach to the colander`, `reach to the apple`, `reach toward the apple`, `reach toward the sink faucet handle`
- grasp: `grasp the apple`, `grasp the sink faucet handle`, `grasp the colander`, `grasp the sink spout`, `grasp the cucumber in the sink`, `grasp the tangerine in the sink`, `grasp the apple on the left`, `grasp the apple on the right`
- pull: `pull the apple out of the fridge`, `pull the sink faucet handle to turn on the water`, `pull the sink spout to the right`, `pull the sink faucet handle to turn it on`, `pull the sink faucet handle to turn it off`, `pull the sink faucet handle backward`, `pull the sink spout to the left`, `pull the apple out of the cabinet`
- push: `push the sink spout to the left`, `push the sink faucet handle to turn it off`, `push the sink spout to the right`, `push the sink faucet handle`, `push the sink faucet handle to turn off the water`, `push the sink faucet handle backward`, `push the sink spout left`, `push the sink faucet handle to the right`
- lift: `lift the apple`, `lift the colander`, `lift the fish out of the sink`, `lift the potato out of the sink`, `lift the pear out of the sink`, `lift the onion out of the sink`, `lift the garlic out of the sink`, `lift the tangerine out of the sink`
- carry: `carry the bowl to the sink`, `carry the pan to the sink`, `carry the mug to the sink`, `carry the sponge to the sink`, `carry the soap dispenser to the counter next to the sink`, `carry the bowl over the sink`, `carry the sponge to the counter next to the sink`, `carry the fish to the tray next to the sink`
- lower / release: `release the bowl in the sink`, `lower the bowl into the sink`, `release the sink faucet handle`, `release the mug in the sink`, `lower the cutting board into the sink`, `release the sponge into the sink`, `lower the knife into the sink`, `release the kettle in the sink`
- turn: `turn on the sink faucet handle`, `turn off the sink faucet handle`, `turn the sink faucet handle`, `turn the sink faucet handle off`, `turn the sink faucet handle to turn on the water`, `turn off the sink faucet`, `turn the sink faucet handle on`, `turn the sink faucet handle to turn off the water`
- press: `press against the sink faucet handle`, `press the sink faucet handle down`
- retract: `retract the arm from the sink`, `retract from the sink faucet handle`, `retract the arm with the apple`, `retract the arm from the colander`, `retract the arm from the sink faucet`, `retract the arm from the sink faucet handle`, `retract the arm from the tray next to the sink`, `retract the arm from the apple`
- navigate: `go to the sink`, `search for the sink`, `search for the counter next to the sink`, `go to the counter next to the sink`, `go to the small bottle inside the sink`, `go to the large bottle outside the sink`, `go back to the sink`, `search for the small bottle inside the sink`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
