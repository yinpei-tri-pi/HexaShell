# SweetenCoffee

## Judging
- Done when the sugar cube lies in the coffee mug, the milk stands on a counter right beside the
  mug (let go ~0.2 m from it: counted, 1 ep), the mug still on its counter, and the hand well away
  from the milk and the cube, all at once. The fridge door may stay open. It fired on the retract
  after the milk's release (1 ep).
- One variant. "The coffee" is the mug by the coffee machine; "the saucer" is the small plate
  beside it with the cube.
- Still running at the end: the milk set too far from the mug, or the cube on the rim or outside.

## Flow
1. Priors: the robot faces the mug and the saucer on the counter by the coffee machine (2 eps).
   The fridge's door stands OPEN from the start, 4.5-5 m away, out of the start pictures (2 eps):
   straight down an aisle (1 ep), behind an island (1 ep). The milk carton (~15 cm tall) stood on
   a shelf 1.15-1.4 m high (2 eps).
2. Sugar, all by System1 (294-324 steps, 2 eps): reach for, grasp, lift, carry to the mug, lower
   into it, release, retract. See the cube in the coffee in the wrist picture.
3. Find the fridge before driving: a door standing open, a light interior with shelves and door
   bins. A tall closed unit is a cabinet: System1's `go to the fridge` drove to one, the model
   opened and searched it, and the episode ran out with the milk in the hand (1 ep). Open no door
   here. Move away from the counter before turning (a turn in the corner by the end wall was
   BLOCKED, 1 ep); turn in 90-degree steps, look with both cameras; `robot.to_world` on the open
   door's edge and on the carton.
4. System1's `search for the milk in the fridge`, `go to the milk in the fridge` (trained on this
   task; untested here): one try each, once you know where the fridge is; check it heads there.
   By hand: straight legs along the aisle, `robot.drive(to=(x, y), heading=h)` (3.1 m in 164
   steps, 1 ep); round the open door to its open side; base square to the shelf, the carton
   ~0.5 m ahead (1 ep). Diagonal moves and turns at an island's corner and the fridge's side were
   BLOCKED 6 times (~135 steps, 1 ep): turn in open floor, then drive straight.
5. Milk by System1 (2 eps): reach for, grasp, `lift the milk out of the fridge` (it drew the
   carton 41-50 cm out).
6. Back the way you came, in the same legs (four legs and a turn, 349 steps, 1 ep); end at the
   start pose, `robot.drive(to=(0, 0), heading=0)`: the mug is in reach from there.
7. System1: carry the milk to the counter next to the mug, lower, release, retract (174 steps,
   1 ep); it set the carton down on bare counter beside the mug.

## Verified parameters
- System1's holds (2 eps): sugar cube 1.3-2.4 cm (it shrank up to 0.4 cm on the carry and held),
  milk 5.8-6.0 cm, unchanged over four legs and a turn (1 ep).

## Common failures and fixes
- The wrong fixture (step 3) cost ~430 steps, the search after it ~430 more (1 ep).
- With the milk not yet in hand and under ~400 steps left, it will not fit: the failure lifted
  it at 1910 of 1950 (1 ep).

## Typical step costs
- Horizon 1950. Success 1316 (1 ep): sugar 294, finding the fridge 100, driving there 250, milk
  150, back 350, placing 175. Plan ~1300; looks and measures cost nothing, turns ~45 per 90.
