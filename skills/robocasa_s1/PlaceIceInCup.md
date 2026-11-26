Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the first ice cube` | System1 | the open hand is over one cube, centred between the fingers - not between two cubes |
| 2 | `grasp the first ice cube` | System1, check closely | the fingers are closed on the cube at about its size (`state().holding`, the width), not a thin pinch on an edge |
| 3 | `lift the first ice cube` | System1 | the cube is up out of the bowl, still in the fingers |
| 4 | `carry the first ice cube to the glass cup` | System1 | the cube is still held, above the glass cup - not yet in place: the next step puts it there |
| 5 | `lower the first ice cube into the glass cup` | System1 | the cube is just over the glass's mouth, centred on it, still in the fingers |
| 6 | `release the first ice cube` | System1 | the fingers are open and the cube is inside the glass |
| 7 | `reach to the second ice cube` | System1 | the open hand is over the last cube in the bowl, centred between the fingers |
| 8 | `grasp the second ice cube` | System1, check closely | the fingers are closed on the cube at about its size, not a thin pinch |
| 9 | `lift the second ice cube` | System1 | the cube is up out of the bowl, still in the fingers |
| 10 | `carry the second ice cube to the glass cup` | System1 | the cube is still held, above the glass cup - not yet in place: the next step puts it there |
| 11 | `lower the second ice cube into the glass cup` | System1 | the cube is just over the glass's mouth, centred on it, still in the fingers |
| 12 | `release the second ice cube` | System1 | the fingers are open and both cubes are in the glass |
| 13 | `retract the arm` | System1 | the hand has risen well clear of the glass and the cubes |

If a step goes wrong:

- `reach to the first ice cube` stopped partway: `continue to reach to the first ice cube`
- `grasp the first ice cube` closed on nothing: open the fingers, then `grasp the first ice cube again`
- `grasp the first ice cube` closed thin (a pinch on an edge) or the cube slipped out on the lift: grasp it yourself from straight above (the notes), then give System1 the lift
- `lift the first ice cube` stopped partway: `continue to lift the first ice cube`
- `carry the first ice cube to the glass cup` stopped partway: `continue to carry the first ice cube to the glass cup`
- `lower the first ice cube into the glass cup` stopped off the mouth: `continue to lower the first ice cube into the glass cup`
- a cube dropped outside the glass: find it, grasp it yourself, and put it in
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the first ice cube, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the first ice cube", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the first ice cube`, `reach for the second ice cube`, `reach for the first ice cube`, `reach to the second ice cube`, `reach toward the first ice cube`
- grasp: `grasp the second ice cube`, `grasp the first ice cube`, `grasp the left ice cube`, `grasp the right ice cube`, `grasp the ice cube on the left`
- lift: `lift the first ice cube`, `lift the second ice cube`, `lift the ice cube on the right`, `lift the ice cube`
- carry: `carry the first ice cube to the glass cup`, `carry the second ice cube to the glass cup`, `carry the right ice cube to the glass cup`, `carry the left ice cube to the glass cup`, `carry the first ice cube to the empty glass cup`
- lower / release: `release the second ice cube into the glass cup`, `release the first ice cube into the glass cup`, `release the ice cube into the glass cup`, `drop the first ice cube into the glass cup`, `drop the second ice cube into the glass cup`
- retract: `retract the arm`, `retract the arm from the glass cup`, `retract the arm away from the glass cup`
- navigate: `reposition the base`, `reposition the base to align with the glass cup`, `reposition the base to face the ice bowl`, `reposition the base to the ice bowl`, `search for the glass cup on the dining table`
