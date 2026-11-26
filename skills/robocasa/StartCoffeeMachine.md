# StartCoffeeMachine

## Judging
- Done when a start button has been pressed AND the hand has then moved well away from the buttons.
  Nothing on the machine showed that a press took (2 eps): back off to find out. Both pilot eps
  spent 100+ steps re-pressing a few cm off the panel; it ended only when the hand left (a 0.155 m
  drive back, 1 ep; a move away, 1 ep), at 201 and 272 of 300 steps.
- The mug already stands under the outlet: leave it.

## Flow
1. Priors: the buttons are close, 0.32-0.38 m ahead of the base and 1.12-1.20 m up: a few buttons
   on the machine's face (one with a cup icon), or a touch screen of drink icons (2 eps).
2. Pick a start or cup-icon button (on a screen, a drink icon); `b = robot.to_world(...)` on its
   middle in a zoomed picture (`robot.find` found nothing, 1 ep).
3. `reach to the coffee machine start button` (System1 once): open-handed, it stopped short and to
   the side in 1 of 2 (2 eps). Your pre-press: closed hand, pitch 25-35, yaw 0, 2.5-5 cm in front
   of b, `dry_run=True` first (pitch 18-22 refused, 26-35 reachable, 1 ep). Level, the elbow bent
   fully (1 ep): for pitch 0-15 first `robot.drive(forward=-0.15)`.
4. Press yourself, straight in to 1.5-2 cm past b. "Short of target" 2-2.5 cm before it, the base
   pushed a little, is a touch (2 eps). Square, not slanted: at pitch 58, yaw 50 the hand rode up
   onto the housing (1 ep).
5. At once straight back: `robot.goto(by=(-0.20, 0, 0))` (refused: `robot.drive(forward=-0.15)`).
   Ended: done. Still running: that touch missed or was not a start button: the next button, steps
   3-5 (PrepareCoffee: a press not ended on the way out, the next button; 2 eps).

## Verified parameters
- PrepareCoffee (13 eps): closed gripper, pitch 10-30, ~11 cm in front of a round button, straight
  in till short of target, then out.

## Common failures and fixes
- Pressing again and again near the panel (2 eps: 2 and 5 presses before the hand left): follow
  every press with the 20 cm back-off.

## Typical step costs
- Horizon 300. Plan from the pilot's own moves (2 eps): look and measure 0, pre-press 10-31, press
  13-34, back-off ~20; ~70 more for each further button.
