<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; S1-ONCE: a knob, button, faucet or switch: one System1 try, then check by eye that it was the right one and that it took; if not, do it yourself (no continue / again); YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the lime on the right` - S1 (few tries seen)
2. `grasp the lime` - S1 (few tries seen)
3. `lift the lime` - S1 (few tries seen)
4. `search for the tupperwares on the counter` - S1 (40 of 40)
5. `go to the tupperwares on the counter` - S1 (40 of 41)
6. `carry the lime to the left tupperware` - S1 (few tries seen)
7. `lower the lime into the left tupperware` - S1 (as part of 'lower the lime into the left tupperware and release': few tries seen)
8. `release the lime` - S1 (as part of 'lower the lime into the left tupperware and release': few tries seen)
9. `retract the arm from the left tupperware` - S1 (28 of 28)
10. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
11. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
12. `reach for the chicken drumstick on the left` - S1-CHECK (11 of 13)
13. `grasp the chicken drumstick` - S1 (29 of 32); failed, `grasp the chicken drumstick again` did it 0 of 3 times
14. `retract the arm with the chicken drumstick` - S1 (6 of 6)
15. `search for the tupperwares on the counter` - S1 (40 of 40)
16. `go to the tupperwares on the counter` - S1 (40 of 41)
17. `carry the drumstick to the left tupperware` - S1 (few tries seen)
18. `lower the drumstick into the left tupperware` - S1 (as part of 'lower the drumstick into the left tupperware and release': few tries seen)
19. `release the drumstick` - S1 (as part of 'lower the drumstick into the left tupperware and release': few tries seen)
20. `retract the arm` - S1 (45 of 45)
21. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
22. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
23. `reach for the remaining lime` - S1 (few tries seen)
24. `grasp the lime` - S1 (few tries seen)
25. `lift the lime` - S1 (few tries seen)
26. `search for the tupperwares on the counter` - S1 (40 of 40)
27. `go to the tupperwares on the counter` - S1 (40 of 41)
28. `carry the lime to the right tupperware` - S1 (few tries seen)
29. `lower the lime into the right tupperware` - S1 (as part of 'lower the lime into the right tupperware and release': few tries seen)
30. `release the lime` - S1 (as part of 'lower the lime into the left tupperware and release': few tries seen)
31. `retract the arm from the tupperware` - S1 (19 of 19)
32. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
33. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
34. `reach for the remaining chicken drumstick` - S1 (few tries seen)
35. `grasp the chicken drumstick` - S1 (29 of 32); failed, `grasp the chicken drumstick again` did it 0 of 3 times
36. `retract the arm with the chicken drumstick` - S1 (6 of 6)
37. `search for the tupperwares on the counter` - S1 (40 of 40)
38. `go to the tupperwares on the counter` - S1 (40 of 41)
39. `carry the chicken drumstick to the right tupperware` - S1 (7 of 7)
40. `lower the chicken drumstick into the right tupperware` - S1 (as part of 'lower the chicken drumstick into the right tupperware and release': 13 of 13)
41. `release the chicken drumstick` - S1 (as part of 'lower the chicken drumstick into the right tupperware and release': 13 of 13)
42. `retract the arm from the right tupperware` - S1 (23 of 23)

One System1 step per cell, then look and decide (for example, step 1):

```python
r = robot.s1('reach for the lime on the right')
print(r)
print(robot.state())
robot.look()
```

Next reply: done - step 2; partway - `continue to reach for the lime on the right`; failed - `reach for the lime on the right again` (after putting things right); no better after that - do it yourself.

More of System1's own wordings for this task's things, by motion (most trained first; pick the one that says what you see):

- reach: `reach for the fish on the right`, `reach for the chicken drumstick on the right`, `reach for the fish on the left`, `reach for the chicken drumstick on the left`, `reach to the fish on the right`, `reach to the fish on the left`, `reach for the steak on the right`, `reach for the steak on the left`
- grasp: `grasp the fish`, `grasp the chicken drumstick`, `grasp the tomato`, `grasp the steak`, `grasp the lime`, `grasp the lemon`, `grasp the carrot`, `grasp the bell pepper`
- pull: `pull the chicken drumstick out of the fridge`, `pull the tomato out of the fridge`, `pull the squash out of the fridge`, `pull the fish out`, `pull the carrot out`, `pull the steak out of the fridge`
- push: `push the right fridge door open`, `push the right fridge door`
- lift: `lift the fish`, `lift the chicken drumstick`, `lift the steak`, `lift the onion out of the fridge`, `lift the chicken drumstick out of the fridge`, `lift the broccoli`, `lift the mushroom`, `lift the first fish`
- carry: `carry the fish to the left tupperware`, `carry the fish to the right tupperware`, `carry the chicken drumstick to the right tupperware`, `carry the chicken drumstick to the left tupperware`, `carry the steak to the tupperware on the left`, `carry the steak to the tupperware on the right`, `carry the chicken drumstick to the tupperware on the left`, `carry the tomato to the right tupperware`
- lower / release: `release the fish`, `release the chicken drumstick`, `release the fish into the left tupperware`, `release the fish into the right tupperware`, `release the chicken drumstick into the tupperware on the left`, `release the chicken drumstick into the tupperware on the right`, `lower the chicken drumstick into the right tupperware`, `lower the chicken drumstick into the left tupperware`
- turn: `turn to face the fridge`
- retract: `retract the arm`, `retract the arm from the tupperware`, `retract the arm from the left tupperware`, `retract the arm from the right tupperware`, `retract the arm with the fish`, `retract the arm with the steak`, `retract the arm with the chicken drumstick`, `retract the arm with the bell pepper`
- navigate: `go to the tupperware on the counter`, `search for the fridge`, `go to the fridge`, `search for the tupperware on the counter`, `search for a tupperware on the counter`, `search for the tupperwares on the counter`, `go to the tupperwares on the counter`, `go back to the fridge`
- a retry: `continue to <step>` (it stopped partway), `<step> again` (it failed; mostly grasps)
