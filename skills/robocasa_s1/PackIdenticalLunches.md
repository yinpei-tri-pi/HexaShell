<!-- draft from scripts/s1_skills.py: review before use -->
With a small planner choosing System1's steps, this task succeeded in 10 of 30 of our episodes.

Steps in System1's words, in the order that worked most often in our runs (1 episodes). S1: give it to System1; S1-CHECK: System1 mostly does it: look closely after, finish or redo it yourself if needed; YOU: do it yourself with the other calls (still name it with subgoal=).

1. `reach for the lime on the right` - S1 (few tries seen)
2. `grasp the lime` - S1 (few tries seen)
3. `lift the lime` - S1 (few tries seen)
4. `search for the tupperwares on the counter` - S1 (40 of 40)
5. `go to the tupperwares on the counter` - S1 (40 of 41)
6. `carry the lime to the left tupperware` - S1 (few tries seen)
7. `lower the lime into the left tupperware and release` - S1 (few tries seen)
8. `retract the arm from the left tupperware` - S1 (28 of 28)
9. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
10. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
11. `reach for the chicken drumstick on the left` - S1-CHECK (11 of 13)
12. `grasp the chicken drumstick` - S1 (29 of 32); failed, `grasp the chicken drumstick again` did it 0 of 3 times
13. `retract the arm with the chicken drumstick` - S1 (6 of 6)
14. `search for the tupperwares on the counter` - S1 (40 of 40)
15. `go to the tupperwares on the counter` - S1 (40 of 41)
16. `carry the drumstick to the left tupperware` - S1 (few tries seen)
17. `lower the drumstick into the left tupperware and release` - S1 (few tries seen)
18. `retract the arm` - S1 (45 of 45)
19. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
20. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
21. `reach for the remaining lime` - S1 (few tries seen)
22. `grasp the lime` - S1 (few tries seen)
23. `lift the lime` - S1 (few tries seen)
24. `search for the tupperwares on the counter` - S1 (40 of 40)
25. `go to the tupperwares on the counter` - S1 (40 of 41)
26. `carry the lime to the right tupperware` - S1 (few tries seen)
27. `lower the lime into the right tupperware and release` - S1 (few tries seen)
28. `retract the arm from the tupperware` - S1 (19 of 19)
29. `search for the fridge` - S1 (76 of 76); failed, `search for the fridge again` did it 3 of 3 times
30. `go to the fridge` - S1 (73 of 75); failed, `go to the fridge again` did it 3 of 3 times
31. `reach for the remaining chicken drumstick` - S1 (few tries seen)
32. `grasp the chicken drumstick` - S1 (29 of 32); failed, `grasp the chicken drumstick again` did it 0 of 3 times
33. `retract the arm with the chicken drumstick` - S1 (6 of 6)
34. `search for the tupperwares on the counter` - S1 (40 of 40)
35. `go to the tupperwares on the counter` - S1 (40 of 41)
36. `carry the chicken drumstick to the right tupperware` - S1 (7 of 7)
37. `lower the chicken drumstick into the right tupperware and release` - S1 (13 of 13)
38. `retract the arm from the right tupperware` - S1 (23 of 23)

For example:

```python
for step in ['reach for the lime on the right',
             'grasp the lime',
             'lift the lime',
             'search for the tupperwares on the counter',
             'go to the tupperwares on the counter',
             'carry the lime to the left tupperware']:
    r = robot.s1(step)
    print(r)
    if not r.done:
        break
robot.look()
# then the next 32 System1 steps the same way, looking between them
```

Other wordings System1 learned on this task: `go to the tupperware on the counter`, `search for the tupperware on the counter`, `go to the tupperware on the counter again`, `search for a tupperware on the counter`, `grasp the fish`, `go back to the fridge`, `retract the arm with the fish`, `search for the tupperware on the counter again`, `retract the arm with the steak`, `lower the fish into the left tupperware and release`.
