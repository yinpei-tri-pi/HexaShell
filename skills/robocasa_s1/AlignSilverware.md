Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the fork` | System1 | the open hand is just at the fork, not touching or pushing it |
| 2 | `grasp the fork` | System1 | the fingers are closed around the fork (`state().holding`, the wrist picture) |
| 3 | `lift the fork` | System1 | the fork is clear of the counter, still in the fingers |
| 4 | `search for the plate on the island` | you | the plate on the dining counter (by a stool) is in a picture and measured, and you know the way round the island to its stool side |
| 5 | `go to the plate on the island` | System1, check closely | the base stands on the stool side, square to the counter, the plate a little ahead within reach; the fork still held |
| 6 | `carry the fork to the left side of the plate` | System1 | the fork is held over bare counter on the diner's left of the plate (your left, standing on the stool side), not over the plate |
| 7 | `lower the fork directly next to the left side of the plate` | System1 | the fork is down on the counter beside the plate's middle, off the rim, still in the fingers |
| 8 | `release the fork` | System1 | the fingers are open and the fork lies where it was set |
| 9 | `retract the arm` | System1 | the hand is up and back, clear of the plate and the fork |
| 10 | `go to the spoon on the counter` | System1, check closely | the base is back at the start counter, the spoon within reach ahead |
| 11 | `reach to the spoon` | System1 | the open hand is just at the spoon, not touching or pushing it |
| 12 | `grasp the spoon` | System1, check closely | holding, with a width near the spoon's thickness - `closed fully` is a miss |
| 13 | `lift the spoon` | System1 | the spoon is clear of the counter, still in the fingers |
| 14 | `go to the plate on the island` | System1, check closely | the base stands on the stool side, the plate's right side within reach ahead; the spoon still held |
| 15 | `carry the spoon to the right side of the plate` | System1 | the spoon is held over bare counter on the diner's right of the plate, not over the plate |
| 16 | `lower the spoon directly next to the right side of the plate` | System1 | the spoon is down on the counter beside the plate's middle, off the rim, still in the fingers |
| 17 | `release the spoon` | System1 | the fingers are open and the spoon lies where it was set |
| 18 | `retract the arm from the plate` | System1 | the hand is well away from the plate, both utensils still in place |

If a step goes wrong:

- `reach to the fork` stopped partway: `continue to reach to the fork`
- `grasp the fork` missed or slipped: open the fingers, then `grasp the fork again`
- `lift the fork` stopped partway: `continue to lift the fork`
- `search for the plate on the island`: yours from the start - System1 drove along the wall counter and back without finding it; drive into the open aisle, turn the base and look for the plate by a stool
- `go to the plate on the island` went elsewhere, or stopped on the island's near side or against a stool: drive yourself round the island's end in short legs to the stool side
- `go to the spoon on the counter` went elsewhere: drive yourself back along the legs you came by
- `grasp the spoon` closed fully: open the fingers, then `grasp the spoon again`; missed again: grasp it yourself, pointing down across its bowl, just above the counter
- `lower the spoon directly next to the right side of the plate` left its middle far out from the plate (held by the bowl, the handle sticks out): a short move of the held spoon toward the plate, as `continue to lower the spoon directly next to the right side of the plate`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the fork, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the fork", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the fork`, `reach for the spoon`, `reach to the fork`, `reach to the spoon`, `reach toward the fork`
- grasp: `grasp the fork`, `grasp the spoon`, `close the gripper on the fork`, `close the gripper on the spoon`
- lift: `lift the fork`, `lift the spoon`
- carry: `carry the spoon to the right side of the plate`, `carry the fork to the left side of the plate`, `carry the spoon to the left side of the plate`, `carry the fork to the right side of the plate`
- lower / release: `release the spoon on the right side of the plate`, `release the fork on the left side of the plate`, `release the fork`, `release the spoon`, `place the fork on the left side of the plate`
- retract: `retract the arm`, `retract the arm from the plate`, `retract the arm from the fork`, `retract the arm from the spoon`
- navigate: `go to the spoon on the counter`, `search for the spoon on the counter`, `go to the plate on the island`, `search for the plate on the island`, `go to the plate on the island counter`
