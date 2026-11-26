# CloseOven

## Judging
- Done when the door is lifted right up and shut, flush with the oven front; the episode ends by
  itself then, the hand may stay on it. Racks and what is inside do not matter.
- It starts open, lying nearly flat low in front, hinged at its bottom edge. The base starts beside
  it: the free edge 0.1-0.25 m ahead, the door's middle 0.45-0.6 m to one side (left in all 5 A/B
  kitchens; pilot: right 1, left 1). Still running: the door up but a gap at its top.

## Flow
1. Where the base stands decides the episode:
   - Keep the start pose: System1 reached the edge from there and the task was done by step 223 and
     255 (pilot 1, A/B 1).
   - Or stand square to the door with the free edge 0.35-0.40 m ahead: `robot.to_world` on the
     solid frame or bar of the free edge (the glass gives depth from behind it) for edge x and middle
     y_m, then `robot.drive(to=(edge_x - 0.38, y_m), heading=0)` (~40 steps). The first reach then
     landed (A/B 2 of 2).
   - Not 0.46 m back: from there every first reach stopped short (pilot 1, A/B 5), and at the end
     a press of your own was out of reach, the elbow stretched straight (A/B 1).
2. `reach to the oven door handle` by System1 (86-108 steps).
3. `grasp the oven door handle` by System1 (27-41): it also makes the last few cm of the approach.
   A hold on the edge or bar, or fingers closed just under the edge, both let the push lift the door
   (pilot 2, A/B 3). Closed on nothing away from the edge: open, `grasp the oven door handle again`.
4. `push the oven door closed` by System1 (28-72): it lifts the door nearly or fully shut.
5. A gap left at the top: one `continue to push the oven door closed` (it finished in 5-14 steps 4
   of 6 times; the other two passed over the door, which fell back open, or moved 2 cm). Still a
   gap: press it yourself: closed fingertips just in front of the handle bar, near the door's top,
   then `robot.goto` 5-6 cm straight in with `speed=0.09` (A/B 1, 31 steps); with the arm already
   far out, `robot.drive(forward=0.2)` with the hand on the door's face (A/B 1).

## Common failures and fixes
- A push from a reach that stopped short sent the hand up past the edge without lifting it; a
  second reach then cost 140 steps (A/B 1). After a short reach give the grasp, not the push.
- `robot.home()` with the arm stretched against the door used up the last 189 steps (A/B 1): with
  few steps left, drive the base instead.

## Typical step costs
- Horizon 450. Successes 194-433 (pilot 2, A/B 8). The quickest: drive 0-42, reach 86-94, grasp
  27-86, push 29-59, done at 223-228 (A/B 2). Plan ~250; both A/B failures ran out of steps after a
  short reach and retries.
