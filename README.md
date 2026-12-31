# Pen Fight

The last-bench game, in 3D. Make your student, choose a pen from the box, and flick your classmates' pens off the desk before Sharma Sir turns around.

## Play

```bash
python3 -m http.server 8780
```

Then open http://localhost:8780 from this folder.

## How it works

- **Your turn:** press your pen, pull back, let go. Pressing near an end makes it spin. Arrow keys and Enter work too.
- **Win a round** by knocking the other pen off the desk while yours stays on. First to two rounds wins.
- **Each pen has one special move**, usable once a round.
- **Sharma Sir** sometimes stops writing and turns around. Aim while he is looking and you lose the turn.

## Things to try between flicks

- **Throw** a paper ball at a classmate, the fan, the bell, the board or the blue dustbin. Some classmates throw back. Hit Sir and you are caught.
- **Bribe** your rival with a samosa, once a match. Oily fingers shake more for the next two flicks.
- **Hi-five** your rival.
- Hold and drag a cheek, a nose or a plait. Drag beside your own student to turn them round.
- Pull down the ruler on the next desk and let go.
- Draw on the blackboard with chalk. Tap the duster to wipe it.
- Tap the fan, globe, bell, tiffin, bottle, sparrow and paper plane, and wake the sleeper.

| Pen | Kind | Special move |
|---|---|---|
| Old Faithful | Ballpoint | Flick twice in one turn |
| Slick Rani | Glitter gel | Leaves a slippery ink trail |
| The Principal | Fountain pen | Cannot be budged until your next turn |
| Tik-Tok Raja | Four-colour clicker | First hit lands with extra force |
| Neon Bhai | Highlighter | Clip catches the edge once |
| HB Hero | Pencil | Harder flick, shorter pencil |

## Inside

Three.js, no build step. The students are sculpted in code (`blender/face.py`, `body.py`, `hair.py`), with face muscles stored as shape changes; `js/kid.js` adds the bones, reaching arms and skin. `js/fun.js` holds the extra things to play with. Models and classroom light come from the scripts in `blender/` (`blender/build.sh` rebuilds them). All sound is generated in `js/audio.js`. Run the rule checks with `node --test test/`.
