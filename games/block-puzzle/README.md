# AI plays a block puzzle on a real Android phone

One message to Claude, and it labeled the screens, trained the model and wrote the script. This is the result, free to use:

- the **script** that picks the moves ([`block_puzzle.py`](block_puzzle.py))
- the **trained Vision AI model** (`block_puzzle/models/v2`)
- **38 labeled screens**, so you can train your own version (`block_puzzle/images` and `block_puzzle/labels`)

Our best run went past 860,000 points on a real phone.

## What you need

- Windows 10 or 11
- [AppsMobs](https://www.appsmobs.com), which runs the script and moves the finger
- An Android phone or an emulator with USB debugging on
- A block puzzle game with an 8 x 8 board and 3 pieces at the bottom, played in portrait

## Run it

1. Download [the AppsMobs repository as a ZIP](https://github.com/AppsMobs/AppsMobs/archive/refs/heads/main.zip), unzip it and open `games/block-puzzle`.
2. Copy the `block_puzzle` folder into `Documents\AppsMobs\VisionProjects`.
3. Copy `block_puzzle.py` into `Documents\AppsMobs\Scripts`.
4. Connect your phone to AppsMobs, open the game and start a round.
5. In AppsMobs, open `block_puzzle.py` and run it on your phone.

The log shows each piece as it is placed. Stop the script whenever you want; it also stops by itself after one hour, or when the board is no longer visible.

## How it works

1. **See.** Vision AI finds the `board`, each filled `block` and each small `piece` square. The script turns them into an 8 x 8 grid and 3 pieces.
2. **Decide.** It tries every order of the 3 pieces and keeps the moves that clear lines, keep the combo going and leave room for the big pieces.
3. **Play.** It swipes the piece to its place, then checks on the next screen that the board is as expected.

## Train it yourself

1. In AppsMobs, open **Vision AI**, then the **Block Puzzle** project. The 38 labeled screens are already there.
2. If your game looks different, add screenshots of it and label the same 3 classes: `board`, `block`, `piece`.
3. Start a training. The new model is saved next to this one, so you can go back.

The model in this folder was trained on 378 screens. The 38 published here are the ones used for the first version, with the score and the bottom of the screen painted over.

| Class | Average precision (mAP50) |
|---|---|
| board | 1.000 |
| block | 0.999 |
| piece | 0.935 |

Measured on 76 screens that were not used for training.

## Good to know

- With a game that looks very different, detection can fail until you train the model on your own screens.
- The distance between the finger and the piece varies from one game to another. If the pieces land next to their place, change `1.5` and `2.25` in the `place` function.
- Check the rules of the game you use it with.

## License

In this folder, the script, the model and the labels are under the [Apache 2.0 license](LICENSE). The model starts from [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) weights, also Apache 2.0. The game graphics visible in the screens belong to their owner and are only there as training examples.

AppsMobs itself is a separate product with its own license.
