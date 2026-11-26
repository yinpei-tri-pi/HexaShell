# CloseMicrowave

## Judging
- Done when the door is pushed fully shut, flat in the front; the episode ends during the push, the
  hand may stay on it. What is inside does not matter; press no buttons.
- It starts wide open, hinged on its LEFT, the door standing out toward the base on the left (2 eps).
  Still running: a crack at the free edge (the right side, by the keypad).

## Flow
1. No drive: System1 reached the open door from the start pose (75-134 steps) and swung it shut with
   the open hand (68-82) (2 eps); worded `reach to the microwave door handle` or `reach to the open
   microwave door`.
2. After the reach: the hand on the door's outside face (away from the oven's middle), near its free
   edge; between the door and the cavity, a push would only open it further.
3. By hand, only if a `continue to` still leaves it open (untested here), as in SteamInMicrowave
   step 6: hinge = `robot.to_world` on the door's hinge edge, a few cm behind the front. Closed
   fingers, pitch 15-20, yaw -90, 3-5 cm off the outer face, 0.50-0.55 m from the hinge;
   `robot.arc(hinge, 35, axis='z')` (+ closes a left-hinged door), then arcs of 15, or a straight
   push near the free edge, until BLOCKED (3 of 4 eps there).

## Common failures and fixes
- System1's reach once left a joint at the end of its travel (1 ep): give System1 the push rather
  than your own move; if your move is refused, `robot.home()` first, away from the door.

## Typical step costs
- Horizon 450; done at 157-202 (2 eps): reach 75-134, push 68-82.
