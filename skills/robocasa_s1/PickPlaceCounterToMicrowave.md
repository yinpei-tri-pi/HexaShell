Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `search for the hot dog on the counter` | System1, check closely | the hot dog (in its dish) is in view; skip this step when the start pictures show it |
| 2 | `go to the hot dog on the counter` | you | the hot dog is ahead of the base in easy reach, and the base and the arm are clear of the open microwave door |
| 3 | `reach for the hot dog` | System1 | the open hand is just at the hot dog, not touching or pushing it |
| 4 | `grasp the hot dog` | System1, check closely | the fingers are closed around the hot dog (`state().holding`, the wrist picture), the arm not pressed against the door |
| 5 | `lift the hot dog` | System1 | the hot dog is clear of its dish, still in the fingers, the hand drawn in over the base |
| 6 | `go to the microwave` | you | the base is back where it started, square in front of the microwave; the hot dog still held, the gap as before |
| 7 | `carry the hot dog to the plate in the microwave` | System1 | the hot dog is held inside the microwave above the plate - not yet down |
| 8 | `lower the hot dog onto the plate in the microwave` | System1 | the hot dog is down on the plate's middle, still in the fingers |
| 9 | `release the hot dog` | System1 | the fingers are open and the hot dog rests on the plate, not beside it |
| 10 | `retract the arm from the microwave` | System1 | the hand is out of the microwave and well away, nothing came with it; the task usually ends here |

If a step goes wrong:

- `search for the hot dog on the counter` shows no hot dog: turn the base yourself the other way and look, no `continue to`
- `go to the hot dog on the counter` stopped against the open door: back out, then go round the door's free edge (the notes)
- `reach for the hot dog` stopped partway: `continue to reach for the hot dog`
- `grasp the hot dog` missed or ran out its budget with the fingers open: if the arm is against the door, move the base first (the notes); else open the fingers and `grasp the hot dog again`
- `lift the hot dog` stopped partway: `continue to lift the hot dog`
- `carry the hot dog to the plate in the microwave` stopped partway: `continue to carry the hot dog to the plate in the microwave`
- `lower the hot dog onto the plate in the microwave` stopped partway: `continue to lower the hot dog onto the plate in the microwave`
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 3):

```json
{"thought": "<what the last step did>; next, reach for the hot dog, by System1: <why System1>", "judge": "subgoal_complete", "subgoal": "reach for the hot dog", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the cheese`, `reach for the squash`, `reach for the carrot`, `reach for the egg`, `reach for the chicken drumstick`
- grasp: `grasp the cheese`, `grasp the mushroom`, `grasp the egg`, `grasp the corn`, `grasp the onion`
- pull: `pull the microwave door open`, `pull the microwave door wider open`
- lift: `lift the carrot`, `lift the cheese`, `lift the corn`, `lift the egg`, `lift the hotdog bun`
- carry: `carry the carrot into the microwave`, `carry the cheese into the microwave`, `carry the sweet potato into the microwave`, `carry the hotdog bun into the microwave`, `carry the bell pepper into the microwave`
- lower / release: `lower the garlic into the microwave`, `release the chicken drumstick`, `lower the onion into the microwave`, `lower the corn into the microwave`, `lower the hotdog bun onto the microwave plate`
- retract: `retract the arm from the microwave`, `retract the arm`, `retract the arm from the plate in the microwave`
- navigate: `go to the microwave`, `search for the microwave`, `go back to the microwave`, `search for the carrot on the counter`, `go to the carrot on the counter`
