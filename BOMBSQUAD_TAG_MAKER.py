# Released under the MIT License. See LICENSE for details.
# ALL RIGHTS RESERVED TO SHADOWGAMER
# DC ID: 1shadowgamer1

# ╔══════════════════════════════════════════╗
# ║     BOMBSQUAD COMPLETE TAG MAKER         ║
# ║   Font Styler  +  Gradient Generator     ║
# ╚══════════════════════════════════════════╝

import re
import time
import os
import colorsys

# --------------------------
#    WELCOME BANNER
# --------------------------
B    = "\033[94m"
W    = "\033[97m"
G    = "\033[92m"
BOLD = "\033[1m"
RST  = "\033[0m"

banner = f"""
{B}╔════════════════════════════════════════╗
║         {W}{BOLD}MADE BY SHADOWGAMER{RST}{B}            ║
║        {W}{BOLD}DC id : 1shadowgamer1{RST}{B}           ║
║   {G}{BOLD}BombSquad Complete Tag Maker v1.0{RST}{B}    ║
╚════════════════════════════════════════╝{RST}
"""
print(banner)


# ══════════════════════════════════════════
#   PART 1 — FONT STYLER
# ══════════════════════════════════════════

# -----------------------------
# CUSTOM SYMBOLS
# -----------------------------
CUSTOM_SYMBOLS = {
    "bs": "\ue01e",
    "d":  "\ue048",
    "c":  "\ue043",
    "h":  "\ue049",
    "s":  "\ue046",
    "n":  "\ue04b",
    "f":  "\ue04f",
    "g":  "\ue027",
    "i":  "\ue03a",
    "m":  "\ue04d",
    "t":  "\ue01f",
    "j":  "\ue010",
    "e":  "\ue045",
    "l":  "\ue047",
    "a":  "\ue020",
    "b":  "\ue00c"
}

# -----------------------------
# BRACKET SPACING
# -----------------------------
BRACKET_MAP = {
    "[": "[\u2009",
    "]": "\u2009]",
    "{": "{\u2009",
    "}": "\u2009}",
    "(": "(\u2009",
    ")": "\u2009)"
}

# -----------------------------
# STANDARD CHARSET
# -----------------------------
STANDARD = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "

# -----------------------------
# FONTS
# -----------------------------
FONTS = {
    "smallcap":   "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ"
                  "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ"
                  " ",

    "typewriter": "𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣"
                  "𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉"
                  " ",

    "bolditalic":  "𝙖𝙗𝙘𝙙𝙚𝙛𝙜𝙝𝙞𝙟𝙠𝙡𝙢𝙣𝙤𝙥𝙦𝙧𝙨𝙩𝙪𝙫𝙬𝙭𝙮𝙯"
                   "𝘼𝘽𝘾𝘿𝙀𝙁𝙂𝙃𝙄𝙅𝙆𝙇𝙈𝙉𝙊𝙋𝙌𝙍𝙎𝙏𝙐𝙑𝙒𝙓𝙔𝙕"
                   " ",

    "premium":    "𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫"
                  "𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ"
                  " ",

    "italic":     "𝘢𝘣𝘤𝘥𝘦𝘧𝘨𝘩𝘪𝘫𝘬𝘭𝘮𝘯𝘰𝘱𝘲𝘳𝘴𝘵𝘶𝘷𝘸𝘹𝘺𝘻"
                  "𝘈𝘉𝘊𝘋𝘌𝘍𝘎𝘏𝘐𝘑𝘒𝘓𝘔𝘕𝘖𝘗𝘘𝘙𝘚𝘛𝘜𝘝𝘞𝘟𝘠𝘡"
                  " ",

    "dumdum":     "ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ"
                  "ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ"
                  " ",

    "bold":       "𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇"
                  "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭"
                  " ",

    "tnybold":    "𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳"
                  "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙"
                  " "
}

CODE_PATTERN = re.compile(r"\\+(bs|[a-z])")

def text_to_font(text: str, font_name="smallcap"):
    def replace_code(match):
        code = match.group(1)
        return CUSTOM_SYMBOLS.get(code, match.group(0))

    text = CODE_PATTERN.sub(replace_code, text)
    text = text.replace(" ", "\u2009")
    text = "".join(BRACKET_MAP.get(c, c) for c in text)

    font_chars = FONTS.get(font_name, FONTS["smallcap"])
    table = str.maketrans(STANDARD, font_chars)
    styled = text.translate(table)
    unicode_escapes = styled.encode("unicode_escape").decode("ascii")
    return styled, unicode_escapes


# ══════════════════════════════════════════
#   PART 2 — GRADIENT GENERATOR
# ══════════════════════════════════════════

COLOR_MAP = {
    "red":    "#ff0000",
    "orange": "#ff7f00",
    "yellow": "#ffff00",
    "green":  "#00ff00",
    "blue":   "#0000ff",
    "purple": "#8000ff",
    "pink":   "#ff00aa",
    "white":  "#ffffff",
    "cyan":   "#00ffff"
}

def hex_to_rgb(hex_code):
    hex_code = hex_code.lstrip('#')
    return tuple(int(hex_code[i:i+2], 16) / 255 for i in (0, 2, 4))

def parse_color(c):
    c = c.lower()
    if c in COLOR_MAP:
        return hex_to_rgb(COLOR_MAP[c])
    if re.fullmatch(r"#?[0-9a-fA-F]{6}", c):
        return hex_to_rgb(c)
    return None

def interpolate(c1, c2, t):
    t = t * t * (3 - 2 * t)
    return (
        round(c1[0] + (c2[0] - c1[0]) * t, 3),
        round(c1[1] + (c2[1] - c1[1]) * t, 3),
        round(c1[2] + (c2[2] - c1[2]) * t, 3),
    )

def interpolate_colors(color_list, steps):
    result = []
    segments = len(color_list) - 1
    for i in range(steps):
        t = i / (steps - 1)
        seg = int(t * segments)
        seg_t = (t * segments) - seg
        c1 = color_list[seg]
        c2 = color_list[min(seg + 1, segments)]
        result.append(interpolate(c1, c2, seg_t))
    return result

def smooth_gradient(colors, steps):
    return interpolate_colors(colors, steps)

def shiny_gradient(base_color, steps):
    r0, g0, b0 = base_color
    h, l, s = colorsys.rgb_to_hls(r0, g0, b0)
    highlight = min(l + (1.0 - l) * 0.9, 1.0)
    light     = min(l + (1.0 - l) * 0.5, 1.0)
    base      = l
    deep      = max(l - l * 0.3, 0.0)
    stops = [highlight, light, base, deep, base, light, highlight]
    result = []
    n = len(stops) - 1
    for i in range(steps):
        t = i / (steps - 1) * n
        idx = int(t)
        frac = t - idx
        start_l = stops[idx]
        end_l = stops[min(idx + 1, n)]
        new_l = start_l + (end_l - start_l) * frac
        r, g, b = colorsys.hls_to_rgb(h, new_l, s)
        result.append((round(r, 3), round(g, 3), round(b, 3)))
    return result

def preview_gradient(colors):
    print("\nGradient Preview:")
    for c in colors:
        r = int(c[0] * 255)
        g = int(c[1] * 255)
        b = int(c[2] * 255)
        print(f"\033[38;2;{r};{g};{b}m██\033[0m", end="")
    print("\n")

    print("Animation Preview (Ctrl+C to stop):")
    try:
        while True:
            for shift in range(len(colors)):
                os.system('clear')
                for i in range(len(colors)):
                    c = colors[(i + shift) % len(colors)]
                    r = int(c[0] * 255)
                    g = int(c[1] * 255)
                    b = int(c[2] * 255)
                    print(f"\033[38;2;{r};{g};{b}m██\033[0m", end="")
                print()
                time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopped preview.\n")


# ══════════════════════════════════════════
#   INPUT HELPERS
# ══════════════════════════════════════════

def get_steps():
    while True:
        try:
            steps = int(input("Enter steps (8–32) [recommended 16]: "))
            if 8 <= steps <= 32:
                return steps
        except:
            pass
        print("Invalid. Try again.")

def get_gradient_mode():
    while True:
        print("\n1 = Smooth Gradient")
        print("2 = Shiny Wave Gradient")
        choice = input("Choose mode: ")
        if choice in ("1", "2"):
            return choice
        print("Invalid choice.")

def get_single_color():
    while True:
        c = input("Enter base color (name or #hex): ")
        parsed = parse_color(c)
        if parsed:
            return parsed
        print("Invalid color. Try: red, blue, #ff00aa, etc.")

def get_multiple_colors():
    colors = []
    while True:
        c = input("Enter color (name or #hex), or 'done': ")
        if c.lower() == "done":
            if len(colors) >= 2:
                return colors
            print("Enter at least 2 colors.")
            continue
        parsed = parse_color(c)
        if parsed:
            colors.append(parsed)
            print(f"  Added. ({len(colors)} so far)")
        else:
            print("Invalid color.")

def get_key():
    while True:
        key = input("Enter variable key name (e.g. MY_TAG): ")
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            return key
        print("Invalid key. Use letters, numbers, underscores only.")


# ══════════════════════════════════════════
#   MAIN
# ══════════════════════════════════════════

def main():

    # ── STEP 1: Font Styling ──────────────────
    print(f"\n{W}{BOLD}━━━  STEP 1: Style Your Tag Text  ━━━{RST}\n")

    user_input = input("Enter your tag text: ")

    font_list = list(FONTS.keys())
    print("\nChoose a font:\n")
    for i, f in enumerate(font_list, 1):
        sample, _ = text_to_font("(Example)", f)
        print(f"  {i} : {f:<12}  {sample}")

    while True:
        try:
            choice = int(input("\nEnter font number: "))
            if 1 <= choice <= len(font_list):
                break
            print("Out of range. Try again.")
        except ValueError:
            print("Please enter a number.")

    font_choice = font_list[choice - 1]
    styled_text, unicode_text = text_to_font(user_input, font_choice)

    print(f"\n  Original : {user_input}")
    print(f"  Styled   : {styled_text}")
    print(f"  Unicode  : {unicode_text}")

    # ── STEP 2: Gradient Generation ───────────
    print(f"\n{W}{BOLD}━━━  STEP 2: Generate Tag Gradient  ━━━{RST}\n")

    steps = get_steps()
    mode  = get_gradient_mode()

    if mode == "1":
        base_colors = get_multiple_colors()
        colors = smooth_gradient(base_colors, steps)
    else:
        base_color = get_single_color()
        colors = shiny_gradient(base_color, steps)

    key = get_key()

    # ── STEP 3: Final Output ───────────────────
    print(f"\n{G}{BOLD}━━━  YOUR COMPLETE BOMBSQUAD TAG  ━━━{RST}\n")

    print(f"Tag text (styled)  : {styled_text}")
    print(f"Tag text (unicode) : {unicode_text}")
    print(f"\n{key} = [")
    for c in colors:
        print(f"    {c},")
    print("]\n")

    # ── Optional: Gradient Preview ────────────
    if input("(clears screen) Preview gradient animation? (y/n): ").lower() == "y":
        preview_gradient(colors)


if __name__ == "__main__":
    main()
