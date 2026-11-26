Steps, in System1's words. Do them in this order, adapting the words to what you see (which
door, which side); "you" means with your own calls.

| # | step | who | check after it |
|---|---|---|---|
| 1 | `reach for the wine bottle` | System1, check closely | the open hand is at the body of the drink you named - not a neighbour, not above its cap |
| 2 | `grasp the wine bottle` | System1, check closely | holding around the body, the width near the drink's (not a pinch far narrower, not the fingers left at full opening), not only the neck or cap |
| 3 | `lift the wine bottle` | System1 | the drink is clear of the counter, still in the fingers, `state()` shows the hold as wide as when it closed; its neighbours still standing |
| 4 | `search for the dining counter` | you | you backed straight out, then turned in moderate legs until the dining counter (stools or chairs along it) is in view; after every leg the drink still held, the gap unchanged |
| 5 | `go to the dining counter` | System1, check closely | the base faces the dining counter near its edge; the gap unchanged |
| 6 | `carry the wine bottle over the dining counter` | System1 | the drink is held over bare counter top, inside the edge, clear of the drinks already there |
| 7 | `lower the wine bottle to the dining counter` | System1, often needs one `continue to` | the drink's bottom is on the counter, not above it, still in the fingers |
| 8 | `release the wine bottle` | System1 | the fingers are open and the drink rests on the dining counter |
| 9 | `retract the arm from the wine bottle` | System1 | the hand is clear of the drink, nothing came with it |
| 10 | `go to the kitchen counter` | you | your legs reversed have the base back in front of the drinks left on the start counter |
| 11 | `reach for the bottled water` | System1, check closely | the open hand is at the body of the drink you named - not a neighbour, not above its cap |
| 12 | `grasp the bottled water` | System1, check closely | holding around the body, the width near the drink's |
| 13 | `lift the bottled water` | System1 | the drink is clear of the counter, still in the fingers, the hold as wide as when it closed; its neighbours still standing |
| 14 | `search for the dining counter` | you | backed out, then turned in moderate legs: the dining counter is in view; the gap unchanged after every leg |
| 15 | `go to the dining counter` | System1, check closely | the base faces the dining counter near its edge; the gap unchanged |
| 16 | `carry the bottled water over the dining counter` | System1 | the drink is held over bare top beside the wine bottle, inside the edge |
| 17 | `lower the bottled water next to the wine bottle` | System1, often needs one `continue to` | the drink's bottom is on the counter beside the wine bottle, still in the fingers |
| 18 | `release the bottled water` | System1 | the fingers are open and the drink rests on the dining counter |
| 19 | `retract the arm from the bottled water` | System1 | the hand is clear of the drinks; any drink still on the start counter: back to the kitchen counter and the same steps for it |

If a step goes wrong:

- `reach for the wine bottle` went to a neighbour or stopped above the cap: move the open hand yourself to the named drink's body, then give System1 the grasp
- `grasp the wine bottle` missed or slipped: open the fingers, then `grasp the wine bottle again`
- `grasp the wine bottle` closed on the neck or cap only: open the fingers, then `grasp the wine bottle again`, lower on the body
- the hold is far narrower than the drink, at full opening, or shrank in the lift: set the drink back on the start counter, open, and grasp it yourself around the body (the notes say how), then `lift the wine bottle`; never drive with such a hold
- `lift the wine bottle` knocked a neighbour over: go on; pick that one later from above, across its middle
- the gap between the fingers changed on a leg: set the drink down on the nearest counter and grasp it again around the body before driving on
- `go to the dining counter` left the base where it was or went elsewhere: drive the rest yourself in legs, the hold checked after every leg
- `lower the wine bottle to the dining counter` stopped above the counter: `continue to lower the wine bottle to the dining counter`
- a drink fell to the floor: it is out of reach; do not give System1 the recovery
- a step still wrong after one retry: do it yourself, then give System1 the next step

A System1 turn (step 1):

```json
{"thought": "next, reach for the wine bottle, by System1: <why System1>", "judge": "task_begin", "subgoal": "reach for the wine bottle", "code": "print(robot.s1())\nprint(robot.state())\nrobot.look()"}
```

Other wordings System1 knows for this task's things (pick the one that says what you see):

- reach: `reach for the bottled water`, `reach for the bottled drink`, `reach for the boxed drink`, `reach for the wine bottle`, `reach for the juice`
- grasp: `grasp the bottled drink`, `grasp the bottled water`, `grasp the boxed drink`, `grasp the water bottle`, `grasp the wine bottle`
- lift: `lift the bottled drink`, `lift the bottled water`, `lift the water bottle`, `lift the can`, `lift the wine bottle`
- carry: `carry the bottled water over the dining counter`, `carry the bottled drink over the dining counter`, `carry the bottled water to the dining counter`, `carry the wine bottle to the dining counter`, `carry the wine over the dining counter`
- lower / release: `release the boxed drink`, `release the wine bottle`, `release the bottled drink`, `release the bottled water`, `release the water bottle`
- retract: `retract the arm`, `retract the arm from the bottled drink`, `retract the arm from the bottled water`, `retract the arm from the milk carton`, `retract the arm from the wine bottle`
- navigate: `search for the dining counter`, `go to the dining counter`, `search for the kitchen counter`, `go to the kitchen counter`, `go back to the dining counter`
