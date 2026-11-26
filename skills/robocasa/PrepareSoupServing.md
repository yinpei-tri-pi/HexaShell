# PrepareSoupServing

## Judging
- Done when the ladle lies in the pot - its scoop down inside, most of it over the pot, not
  hanging off one side - and every door of that cabinet is fully shut, at once. It fired on the
  last door push (1 ep) and as the hand touched a door left a crack open (1 ep).
- One wording. The cabinet near the stove may have one door or two (two in 2 eps): open what
  hides the ladle, shut them all at the end.
- Still running: a door stands a few cm proud of its neighbour, or the scoop rests on the rim.

## Flow
1. Priors: you start square to a closed upper cabinet; the ladle lies across its shelf, behind
   both doors (2 eps). The pot stood on a burner 0.86 m to the right, in the start pictures (1
   ep), or on an island cooktop ~2.3 m behind you (1 ep).
2. Doors, System1: `reach to the left cabinet door handle` already closed on the handle (4 of
   4; one 5.5 cm hold was tightened with `grasp the right cabinet door handle`), then `pull the
   left cabinet door open`: wide open at once (4 of 4, 170-390 steps each). Then the other door.
3. Ladle, System1: `reach to the ladle inside the cabinet`, `grasp the ladle` (on its handle at
   1.2 cm or its scoop at 2.3 cm, both held), `lift the ladle`: it came out of the cabinet (2 of 2).
4. Pot: `robot.measure('pot on stove')` from the start pictures if it shows. Before any turn,
   drive back 0.27-0.32 m clear of the open doors (2 eps); turns near the counters were BLOCKED
   twice (1 ep). Then `search for the pot on the stove`, `go to the pot on the stove`, or your
   own turns (a look after each) and straight legs (2 eps), till the base is square to the pot,
   0.6-0.7 m from its centre (2 eps).
5. Into the pot, System1: `carry the ladle to the pot on the stove`, `lower the ladle into the
   pot on the stove` (one `continue to` both times, 2 eps). Look: the scoop must be over the
   inside. At the rim: `robot.goto(by=...)` ~10 cm toward the pot's middle (1 ep). Then `release
   the ladle into the pot` (2 of 2 settled in), `retract the arm from the pot`.
6. Back: `go back to the cabinet`, or your own `robot.drive(to=..., heading=...)` to where the
   base stood for the doors (100-170 steps, 2 eps). System1: `reach to the left cabinet door`,
   `push the left cabinet door closed`, the same for the right: each door swung shut (4 of 4).
7. Check the seam: `robot.to_world` along one row of pixels across both doors: the faces must
   lie in one plane. One door 3 cm proud was still open: a closed-hand `goto` onto its face
   beside the handle shut it (1 ep).

## Verified parameters
- Ladle grips 0.8-2.3 cm held from the shelf to the pot (2 eps), on the handle or the scoop.
- Base for the pot: square to it, its centre 0.6-0.7 m ahead (2 eps).

## Common failures and fixes
- The first door, flush after its push, stood ~3 cm open at the seam after the second door's
  push (1 ep): step 7 caught it.
- Search turns in place beside the cabinet and an island were BLOCKED; the search took ~220
  steps (1 ep): back off into the open floor first, then turn.

## Typical step costs
- Horizon 3450; successes used 1797 and 1881 (2 eps): doors 590-850, ladle out ~200, finding the
  pot and driving 110-280, into the pot 220-260, back 100-170, closing 330-380. Aim for ~1800.
