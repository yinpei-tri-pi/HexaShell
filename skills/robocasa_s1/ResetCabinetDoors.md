Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `go to the open cabinet doors above the toaster` | System1 | the base stands square in front of that open cabinet, an arm's length back, both its leaves in view - name the cabinet by what is under it |
| 2 | `reach to the right cabinet door` | System1 | the hand is at the right leaf's outer face near its free edge (the handle side) - not between two leaves, not at a closed neighbour |
| 3 | `push the right cabinet door closed` | System1, often needs one `continue to` | the right leaf is flush with the closed fronts beside it: no strip of shelf at its free edge, its face at their depth (`robot.to_world`) |
| 4 | `retract the arm from the right cabinet door` | System1 | the hand is clear of the doors and the right leaf stayed shut |
| 5 | `reach to the left cabinet door` | System1 | the hand is at the left leaf's outer face near its free edge - not at the leaf just shut |
| 6 | `push the left cabinet door closed` | System1, often needs one `continue to` | the left leaf is flush with the fronts beside it and meets the right one at an even seam |
| 7 | `retract the arm from the left cabinet door` | System1 | the hand is clear of the doors, both leaves still shut |
| 8 | `search for the open cabinet doors above the coffee machine` | System1 | another open leaf stands out ahead of the base, in view - not one you already shut |
| 9 | `go to the open cabinet doors above the coffee machine` | System1 | the base stands square in front of that cabinet, an arm's length back, its open leaves in view |
| 10 | `reach to the right cabinet door` | System1 | the hand is at the right leaf's outer face near its free edge |
| 11 | `push the right cabinet door closed` | System1, often needs one `continue to` | the right leaf is flush with the closed fronts beside it, no gap at its free edge |
| 12 | `retract the arm from the right cabinet door` | System1 | the hand is clear of the doors and the right leaf stayed shut |
| 13 | `reach to the left cabinet door` | System1 | the hand is at the left leaf's outer face near its free edge |
| 14 | `push the left cabinet door closed` | System1, often needs one `continue to` | the left leaf is flush with the fronts beside it, an even seam |
| 15 | `retract the arm from the left cabinet door` | System1 | the hand is clear of the doors, both leaves still shut |
| 16 | `search for the open cabinet door above the stove` | System1 | the last open leaf is in view - look along every wall and behind you, the upper row too |
| 17 | `go to the open cabinet door above the stove` | System1 | the base stands square in front of that cabinet, an arm's length back |
| 18 | `reach to the cabinet door` | System1 | the hand is at the open leaf's outer face near its free edge |
| 19 | `push the cabinet door closed` | System1, often needs one `continue to` | the leaf is flush with the fronts beside it, no gap at its free edge |
| 20 | `retract the arm from the cabinet door` | System1 | the hand is clear and the leaf stayed shut; still running: a leaf somewhere is not quite in |

If a step goes wrong:

- `go to the open cabinet doors above the toaster` stopped partway or at a slant: drive the rest yourself, base square to the front, an arm's length back
- `reach to the right cabinet door` stopped partway: `continue to reach to the right cabinet door`; went between two leaves or to the wrong one: a short `robot.goto` to that leaf's face yourself
- `push the right cabinet door closed` left it open or a little proud: `continue to push the right cabinet door closed` once, then press it yourself (closed fingers on the face beside the handle, straight in until short of target)
- a push moved two leaves together (they meet in a corner): close the leaf in front first, from a base square to its own cabinet (the task notes)
- the fingers closed on a handle: open them and push the face instead; a held leaf bound or went the wrong way
- `search for the open cabinet doors above the coffee machine` came back to a cabinet you shut: look and drive yourself, no retry with System1
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, go to the open cabinet doors above the toaster, by System1: <why System1>", "judge": "task_begin", "subgoal": "go to the open cabinet doors above the toaster", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach to the left cabinet door`, `reach to the right cabinet door`, `reach to the cabinet door`, `reach for the right cabinet door`, `reach for the left cabinet door`
- push: `push the left cabinet door closed`, `push the right cabinet door closed`, `push the cabinet door closed`, `push the right door closed`, `push the left door closed`
- press: `press against both cabinet doors`
- retract: `retract the arm`, `retract the arm from the left cabinet door`, `retract the arm from the right cabinet door`, `retract the arm from the right door`, `retract the arm from the cabinet door`
- navigate: `go to the open cabinet doors above the coffee machine`, `go to the cabinet door above the coffee machine`, `go to the open cabinet doors above the microwave`, `go to the cabinet above the coffee machine`, `go to the open cabinet doors above the toaster`
