# BOMBSQUAD_COMPLETE_TAG_MAKER

Made by **ShadowGamer**  
Discord ID: `1shadowgamer1`

A Python tool to create complete styled tags for BombSquad servers. Combines a font styler with a gradient generator — style your tag text with Unicode fonts and generate smooth or shiny color gradients, all in one tool.

---

## Features

- 8 Unicode font styles to choose from
- Custom BombSquad in-game symbol shortcodes (e.g. `\bs`, `\h`, `\s`)
- Smooth gradient generation between multiple colors
- Shiny wave gradient with highlights and depth
- Animation preview in terminal
- Custom key naming for generated gradient tags

---

## Knowledge Required

- Basic understanding of Python
- Familiarity with terminal/command line usage
- (Optional) Knowledge of color codes (HEX)

---

## Installation

1. Download the repository using the **Download** button on GitHub
2. Run `BOMBSQUAD_TAG_MAKER.py` using any Python runner or coding application such as:
   - Pydroid
   - Visual Studio Code
   - Termux

Make sure you have **Python 3.x** installed.

---

## Usage

1. Run the script:
```bash
python BOMBSQUAD_TAG_MAKER.py
```
2. Follow the prompts to:
   - Enter your tag text (supports symbol shortcodes)
   - Choose a font style from the list
   - Select number of gradient steps (8–32)
   - Choose mode: Smooth Gradient or Shiny Wave Gradient
   - Enter your base or multiple colors
   - Set a key name for the gradient output

3. Preview the generated colors in your terminal

---

## Symbol Shortcodes

Use these inside your tag text to insert BombSquad in-game icons:

| Code  | Icon       |
|-------|------------|
| `\bs` | BombSquad  |
| `\h`  | Heart      |
| `\s`  | Star       |
| `\d`  | Diamond    |
| `\c`  | Crown      |
| `\n`  | Ninja      |
| `\f`  | Flag       |
| `\g`  | Gem        |
| `\i`  | Ice        |
| `\m`  | Medal      |
| `\t`  | Trophy     |
| `\j`  | Joystick   |
| `\e`  | Eagle      |
| `\l`  | Lightning  |
| `\a`  | Arrow      |
| `\b`  | Bomb       |

---

## Example

```
Enter your tag text: \h ShadowGamer \h
Choose a font: 3

  Styled  : ♥ 𝙎𝙝𝙖𝙙𝙤𝙬𝙂𝙖𝙢𝙚𝙧 ♥

Enter steps (8–32) [recommended 16]: 16
Choose mode: 1
Enter color (or 'done'): red
Enter color (or 'done'): purple
Enter color (or 'done'): done
Enter key (e.g. MY_TAG): MY_TAG

Generated:

MY_TAG = [
    (1.0, 0.0, 0.0),
    (0.878, 0.0, 0.247),
    ...
]
```
Preview available in Terminal Animation

---

## License

This project is licensed under the MIT License.
