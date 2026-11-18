<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 1 of 30 of our episodes.
System1 was not trained on this task: its steps here are ones it learned on other tasks.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the dark bottle` - S1 (few tries seen)
2. `grasp the dark bottle` - S1 (few tries seen)
3. `carry the dark bottle to the plastics group` - S1 (few tries seen)
4. `lower the dark bottle` - S1 (as part of 'lower and release the dark bottle': few tries seen)
5. `release the dark bottle` - S1 (as part of 'lower and release the dark bottle': few tries seen)
6. `reach for the tall bottle on the right` - S1 (few tries seen)
7. `grasp the tall bottle` - S1 (few tries seen)
8. `lift the tall bottle` - S1 (as part of 'lift and carry the tall bottle to the glass group': few tries seen)
9. `carry the tall bottle to the glass group` - S1 (as part of 'lift and carry the tall bottle to the glass group': few tries seen)
10. `lower the tall bottle` - S1 (few tries seen)
11. `release the tall bottle` - S1 (few tries seen)
12. `retract the arm` - S1 (39 of 45); stopped partway, `continue to retract the arm` finished it 5 of 5 times
13. `reach for the leftmost bottle` - S1 (few tries seen)
14. `grasp the leftmost bottle` - S1 (few tries seen)
15. `lift the leftmost bottle` - S1 (as part of 'lift and carry the leftmost bottle to the glass group': few tries seen)
16. `carry the leftmost bottle to the glass group` - S1 (as part of 'lift and carry the leftmost bottle to the glass group': few tries seen)
17. `lower the leftmost bottle to the glass group` - S1 (few tries seen)
18. `release the leftmost bottle` - S1 (few tries seen)
19. `retract the arm` - S1 (39 of 45); stopped partway, `continue to retract the arm` finished it 5 of 5 times

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the dark bottle')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the dark bottle`; failed - `reach for the dark bottle again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach to the right cabinet door handle`, `reach to the right cabinet door`, `reach to the right fridge door handle`, `reach to the bowl on the right`, `reach to the right fridge door`, `reach for the right cabinet door`, `reach to the right drawer handle`, `reach for the right cabinet door handle`
- grasp: `grasp the right cabinet door handle`, `grasp the bowl on the right`, `grasp the right fridge door handle`, `grasp the right drawer handle`, `grasp the pan on the right`, `grasp the right bowl`, `grasp the right tupperware`, `grasp the right sugar cube`
- pull: `pull the right cabinet door open`, `pull the right fridge door open`, `pull the right drawer open`, `pull the right drawer further open`, `pull the sink spout to the right`, `pull the right door open`, `pull the right cabinet door closed`, `pull the right microwave door open`
- push: `push the right cabinet door closed`, `push the right fridge door closed`, `push the right cabinet door the rest of the way open`, `push the sink spout to the right`, `push the right drawer closed`, `push the right fridge door the rest of the way open`, `push the right door closed`, `push the faucet handle to the right`
- lift: `lift the right tupperware`, `lift the egg on the right`, `lift the right bowl`, `lift the bowl on the right`, `lift the wine glass on the right`, `lift the right tupperware container`, `lift the right bottled water`, `lift the right can`
- carry: `carry the wine glass to the plate on the right`, `carry the spoon to the right side of the plate`, `carry the bowl to the plate on the right`, `carry the pan to the right burner`, `carry the hot dog to the right tupperware container`, `move to the right cabinet door`, `carry the dumpling to the right tupperware`, `carry the right tupperware into the fridge`
- lower / release: `release the hot dog into the right tupperware container`, `release the dumpling into the right tupperware`, `release the right bowl`, `place the dumpling into the right tupperware`, `release the right tupperware in the fridge`, `release the spoon on the right side of the plate`, `release the mug in the right basin`, `release the hot dog into the right tupperware`
- turn: `turn the sink faucet handle to the right`, `turn the sink spout to the right`, `turn the faucet handle to the right`, `rotate the pan to the right`, `turn off the right sink faucet handle`, `rotate the right pan`
- press: `press the kiwi against the right reamer`
- retract: `retract the arm from the right cabinet door`, `retract the arm from the right door`, `retract the arm from the right plate`, `retract the arm from the right tupperware`, `retract the arm from the right cabinet`, `retract the arm from the bowl on the right`, `retract the arm from the plate on the right`, `retract the arm from the right basin`
- navigate: `reposition the base to the right`, `go to the right cabinet`, `search for the right cabinet`, `go to the right plate on the counter`, `go to the plate on the right`, `search for the right plate on the counter`, `go to the bowl on the right`, `reposition the base to face the right cabinet`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
