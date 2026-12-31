# Doomtoll: Breaker of the Long Night

A short dark fantasy action game that runs in the browser. King Hush stole the tongue out of every bell in the world, and without bells there is no morning. He missed one. A giant called Dagra uses it as a mace, with a talkative candle called Wick riding on her shoulder.

**Play it:** https://doomtoll-game.vercel.app (no install, no account)

![Dagra crossing a bridge of light](docs/road.jpg)

## How it plays

Every hit rings, and every ring sends a wave of light through the scenery. That one idea does all the work: it lights the dark, stuns enemies, wakes sleeping bells and builds bridges out of light. Consecutive hits climb a scale, so a good fight sounds like a peal.

| | Keyboard and mouse | Gamepad | Touch |
|---|---|---|---|
| Move | WASD or arrows | Left stick | Left side of the screen |
| Strike | J or left click | X | Strike |
| Toll | Hold strike | Hold X | Hold Strike |
| Guard | K or right click | RB | Guard |
| Charge past | Space | A | Charge |

Guard at the last moment to turn a blow into a peal. Wick's height is your health. Five scenes, two bosses, in English and Spanish.

## How it was made

The look comes from early nineties games that placed live characters over pre-rendered backgrounds.

- **Painted once, lit forever.** Each background is a scene written as signed distance fields in GLSL and baked to three small images: colour, surface direction and depth. At runtime a single full-screen pass lights them again with Wick's flame, the ring waves and the characters' shadows. Characters walk behind and in front of things because the depth is real.
- **Sculpted in code.** Every character and prop is modelled in Python with numpy and scikit-image, then simplified for the web.
- **Animated by goals.** Feet are pinned to the ground while they carry weight, and hands follow the weapon with two-bone inverse kinematics.
- **Synthesised sound.** Bells, effects and music are generated with the Web Audio API. There are no audio files.
- **Without 3D.** If WebGL is not available, the game opens as a picture book with the same story and a one-button timing game.

![King Hush on the belfry](docs/hush.jpg)

## Run it

```bash
npm install
npm run dev
```

Backgrounds and models are already in `public/`. To make them again you need Chrome, and Python with numpy, scipy and scikit-image:

```bash
node tools/bake.mjs road 2400 4 fin
python tools/sculpt.py && node tools/slim.mjs
```

## Status

Played from start to end by an automated player and checked on desktop and emulated phone sizes. It has not been tested with players or on a physical phone yet.

Designed and built by [Juan José Holguín](https://holguin.vercel.app). World, characters, name and music are original. Made with the help of AI tools. Typeface: Grenze, by Omnibus-Type (SIL Open Font License).

Case study: https://www.behance.net/gallery/260730263/Doomtoll-Dark-Fantasy-Action-Game
