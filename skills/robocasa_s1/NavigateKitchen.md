Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls. `the microwave` stands for the fixture the
instruction names.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `search for the microwave` | System1 | the named fixture is in the pictures, told apart by its look (notes); skip this step when the start pictures show it |
| 2 | `go to the microwave` | System1, check closely | the episode ends as the base stops in front of it, facing it; far across an island, drive yourself (notes) |

If a step goes wrong:

- `search for the microwave` did not bring it into view: no `continue to`; turn the base yourself the ways not seen yet, behind included (notes, Flow 3)
- `go to the microwave` turned away or back: drive yourself (notes, Flow 2 and 4)
- `go to the microwave` stopped near it and the episode still runs: `continue to go to the microwave` once, then the pose by hand (notes, Flow 4)

A System1 turn (step 1):

```json
{"thought": "next, search for the microwave, by System1: <why System1>", "judge": "task_begin", "subgoal": "search for the microwave", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- navigate: `go to the stove`, `search for the stove`, `go to the fridge`, `search for the fridge`, `search for the sink`
