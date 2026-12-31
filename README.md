# Doomtoll: Breaker of the Long Night

A first-person dark fantasy action game that runs in the browser. King Hush stole the tongue out of every bell in the world, and without bells there is no morning. He missed one. A giant called Dagra uses it as a mace, with a talkative candle called Wick standing in her other hand.

**Play it:** https://doomtoll-game.vercel.app (no install, no account)

![Key art: Dagra on a moonlit shore, with hanged bells and plants that look back](docs/shore.jpg)

## How it plays

Every hit rings, and every ring sends a wave of light through the scenery. Consecutive hits climb a scale, so a good fight sounds like a peal. Wick's flame is your lamp and your health at the same time.

| | Keyboard and mouse | Gamepad | Touch | What it does |
|---|---|---|---|---|
| Move / Look | WASD / Mouse | Sticks | Left thumb / drag right | |
| Strike | Left click | RT or X | Mace button | Three-hit combo, the third slams |
| Toll | Hold left click | Hold RT | Hold the mace | Shockwave that stuns a crowd |
| Guard | Right click | LT | Shield | Just in time, it stuns the attacker |
| Kick | F | B | Boot | Into walls, off bridges, through shields |
| Dash | Shift | RB | Arrows | Slips through any attack |
| Jump | Space | A | Up | Clears ground waves |
| Wick's fire | E | LB | Flame | Spark, Hot wax or Halo |
| Dawn | R | Y | Sun | Burns everything when the sun is full |

Gold flashes can be blocked, red ones cannot. The same list is inside the game, with an icon for each button.

- Five places, each under its own sick sky: an ultramarine shore, a wood of candle mushrooms, a crypt with a red horizon, a kitchen and a belfry under a galaxy
- A moon with a sewn mouth, hanged bells, doors with teeth, and plants that look back
- Six kinds of enemy and four bosses, each beaten with a different idea
- Three spells, eight blessings, fifteen hidden bell tongues, three difficulty levels and an endless mode
- English and Spanish

![Candlecap Wood](docs/wood.jpg)

## How it was made

The look comes from the fantasy films and toy-box cartoons of the eighties: brushed night skies in ultramarine and violet, one fire at a time, bones the size of bridges, smoke, and creatures that look like someone is inside them.

- **three.js with its own renderer.** Custom GLSL for materials, volumetric smoke, bloom and film grain.
- **Baked light, live flame.** Lamps, windows and mushrooms are baked into a 3D texture when a place loads. Wick, the ring waves and every spark are lit live on top.
- **Sculpted in code.** Characters and props are modelled in Python as signed distance fields, then simplified for the web. Places are built by JavaScript, and stone, wood and moss are painted by shaders.
- **Animated by goals.** Feet stay pinned while they carry weight, and hands follow the weapon with two-bone inverse kinematics.
- **Synthesised sound.** Bells, effects and music are generated with the Web Audio API. There are no audio files.
- **It adapts.** If a device cannot keep up, the picture gets softer before the motion gets slower.
- **Without 3D.** If WebGL is not available, the game opens as a picture book with the same tale and a one-button timing game.

![King Hush on the belfry](docs/hush.jpg)

## Run it

```bash
npm install
npm run dev
```

Models are already in `public/m`. To make them again you need Python with numpy, scipy and scikit-image:

```bash
python tools/sculpt.py && node tools/slim.mjs
```

## Status

Every place and boss has been finished by an automated player, and mouse and touch controls were checked on desktop and emulated phone sizes. It has not been tested with players, with a physical gamepad or on a physical phone yet.

Designed and built by [Juan José Holguín](https://holguin.vercel.app). World, characters, name and music are original. Made with the help of AI tools. Typeface: Grenze, by Omnibus-Type (SIL Open Font License).

Case study: https://www.behance.net/gallery/260730263/Doomtoll-Dark-Fantasy-Action-Game
