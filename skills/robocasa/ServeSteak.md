# ServeSteak

## Judging
- Done when the pan stands on the dining table (the counter with the stools) beside the plate,
  the steak lies on the plate near its middle, and the hand is well away from the steak, at once.
  It fired as System1 retracted from the plate (1 ep).
- Only the end state counts: a steak that slid onto a counter or the table can still be put on
  the plate. One on the floor is out of reach: that episode failed (1 ep).
- Still running: the pan held or off that table, the steak in the pan or on the plate's rim.

## Flow
1. Priors: you start in front of the stove, the steak in a pan on a burner, the handle toward
   you. The plate (a mug or cup beside it) sits on the dining table near its stools' side (2
   eps): across the cooktop island, ~1 m ahead (1 ep), or ~3 m away round a counter's end (1 ep).
2. Before lifting the pan, find the plate (start pictures, `robot.measure('plate')`, else turns
   and looks) and plan one base pose that reaches both the plate and a bare spot beside it:
   `robot.goto(plate.center, pitch=60, dry_run=True)`. From the stove side of an island the plate
   was 0.97 m from the shoulder, out of reach at every pitch (1 ep).
3. Pan, System1: `reach to the pan handle`, `grasp the pan handle`, `lift the pan` (2 of 2). Then
   read the Grip width and look at the pan in 'left'/'right': level, the steak inside.
4. Table across the island: from where you stand, set the pan on its near part (below), then
   drive round to the stools' side with the hand empty for the steak (555 steps, 1 ep).
   Table elsewhere: take the pan to its stools' side, beside the plate (`go to the plate on the
   dining table`, or your own straight legs, the arm as the lift left it), looking after each
   leg. A gap note or a tilting pan: set it down on the nearest counter, re-grasp nearer the pan.
5. Set the pan down: hand 8-14 cm above the table top to pass its lip (2 eps), `robot.goto` till
   the pan is over bare table beside the plate, then System1 `lower the pan onto the dining
   table`, `release the pan`, `retract the arm from the pan` (at once, 1 ep).
6. Steak, System1, base square to the table with the steak ~0.6 m ahead: `reach to the steak in
   the pan`, `grasp the steak`, `carry the steak to the plate`, `lower the steak onto the plate`,
   `release the steak on the plate`, `retract the arm from the plate` (all at once, 1 ep).

## Verified parameters
- Held all the way: a wide wooden handle gripped at 2.8 cm (1 ep); the steak at 4.0 cm (1 ep).
- A thin metal handle gripped at its far end, 1.7 cm: 1.4 after the lift, 1.1 after the carry,
  0.5 after a sideways drive leg; the pan then hung turned nearly on edge (1 ep).

## Common failures and fixes
- System1's `carry the pan with the steak to the dining table` drove ~2 m to the sink counter,
  not the dining table (1 ep): if a System1 drive heads elsewhere, drive yourself.
- The steak slid out of the turned pan as it was carried over the table and fell to the floor
  (1 ep). Never carry a tilting pan on: set it down first.
- System1's carry stopped with the pan in front of the table's raised lip, then went lower (1
  ep): lift by hand, over the top, then lower.

## Typical step costs
- Horizon 2100. The success used 1419 (1 ep): pan grasp and lift ~200, carry and set down ~280,
  the drive round ~555, steak ~390. The failure spent ~460 steps carrying the pan (1 ep).
