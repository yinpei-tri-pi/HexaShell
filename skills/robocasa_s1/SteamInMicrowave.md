Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach to the eggplant` | System1, check closely | the open hand at the eggplant, not pushing it |
| 2 | `grasp the eggplant` | System1, check closely | closed around the eggplant (`state().holding`) |
| 3 | `lift the eggplant` | System1 | clear of the sink, still held |
| 4 | `carry the eggplant to the bowl` | System1 | held over the middle of the bowl, not beside it |
| 5 | `lower the eggplant into the bowl` | System1 | inside the bowl; if System1 let go already and it lies in the bowl, skip the release |
| 6 | `release the eggplant` | System1 | open, the eggplant in the bowl |
| 7 | `reach to the bowl` | System1 | the open hand at the bowl's near rim |
| 8 | `grasp the bowl` | System1, check closely | pinching the bowl's wall (`state().holding`), not the eggplant |
| 9 | `lift the bowl` | System1 | the bowl up and level, the eggplant in it |
| 10 | `search for the microwave` | System1, check closely | an open door with a round plate behind it in view - not a toaster oven, coffee machine or stove hood |
| 11 | `go to the microwave` | System1, check closely | facing the opening, right of the open door, an arm's length back |
| 12 | `carry the bowl into the microwave` | System1 | the whole bowl past the door frame, over the plate |
| 13 | `lower the bowl` | System1 | the bowl resting on the plate, still held |
| 14 | `release the bowl in the microwave` | System1 | open, the bowl on the plate |
| 15 | `retract the arm from the microwave` | System1 | the hand out, the bowl inside |
| 16 | `reach to the microwave door` | System1 | the hand at the door's outer face near its free edge, the base left of the hinge (drive there yourself first) |
| 17 | `push the microwave door closed` | you | flush: `to_world` near the hinge and near the free edge read the same depth |
| 18 | `retract the arm from the door` | System1 | the hand clear, the door shut |
| 19 | `reach to the microwave start button` | System1 once, then you | the closed fingers just in front of the key labelled Start, not Stop or Cancel |
| 20 | `press the microwave start button` | you | the episode ends; if not, the press stopped short of the key or the door is not fully shut |

If a step goes wrong:

- `carry the eggplant to the bowl` ended beside it: `continue to carry the eggplant to the bowl` (lowered from beside it, it fell on the counter)
- `grasp the bowl` missed twice or closed on the eggplant: `robot.rim_pick` yourself
- `search for the microwave` found another appliance (often): `continue to search for the microwave` once, then drive yourself
- `carry the bowl into the microwave` left it shallow: `continue to carry the bowl into the microwave`; let go half inside, it came out with the hand and fell
- `reach to the microwave start button` went to the wrong key: do it yourself
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach to the eggplant, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach to the eggplant", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the microwave door`, `reach to the microwave door handle`, `reach for the microwave start button`
- grasp / lift / carry: `grasp the sweet potato`, `lift the tomato`, `carry the bowl to the microwave`
- lower / release: `place the bowl in the microwave`, `release the bowl`, `release the carrot into the bowl`
- press: `press the start button`
- retract: `retract the arm`, `retract the arm from the microwave door`
- navigate: `search for the microwave in the kitchen`, `go to the microwave in the kitchen`, `search for the microwave above the stove`
