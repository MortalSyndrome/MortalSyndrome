<div align="center">

<img src="assets/void.svg" width="100%" alt="MortalSyndrome. Developer and designer, at home on Void Linux">

<br>

cd ~/MortalSyndrome && git pull --rebase
cat > /tmp/icons.py <<'EOF'
import re, urllib.request
from pathlib import Path

ICONS = [("Python", "python", "4B8BBE"), ("Rust", "rust", "DEA584"),
         ("TypeScript", "typescript", "3178C6"), ("JavaScript", "javascript", "F7DF1E"),
         ("Bash", "gnubash", "4EAA25"), ("React", "react", "61DAFB"),
         ("Tauri", "tauri", "FFC131"), ("Godot", "godotengine", "478CBF"),
         ("Figma", "figma", "F24E1E")]

folder = Path("assets/icons")
folder.mkdir(parents=True, exist_ok=True)
tags = []
for name, slug, color in ICONS:
    req = urllib.request.Request(f"https://cdn.simpleicons.org/{slug}/{color}",
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as r:
        d = re.search(r'<path d="([^"]+)"', r.read().decode()).group(1)
    (folder / f"{slug}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'
        f'<rect x="1" y="1" width="62" height="62" rx="16" fill="#000" stroke="#1f4d35" stroke-width="2"/>'
        f'<path transform="translate(16 16) scale(1.333)" fill="#{color}" d="{d}"/></svg>')
    tags.append(f'<img src="assets/icons/{slug}.svg" width="48" alt="{name}" title="{name}">')

block = "<!--icons-->\n<p>\n" + "&nbsp;\n".join(tags) + "\n</p>\n<!--/icons-->"
readme = Path("README.md")
text = readme.read_text(encoding="utf-8")
pattern = r"<!--icons-->.*?<!--/icons-->|<sub>Python.*?</sub>"
text, count = re.subn(pattern, lambda m: block, text, flags=re.S)
if not count:
    head, tag, tail = text.rpartition("</div>")
    text = head + block + "\n\n" + tag + tail
readme.write_text(text, encoding="utf-8")
print(len(tags), "icons added")
EOF
python3 /tmp/icons.py && git add -A && git commit -m "feat: tech icons" && git push

<!--repos-->
<br>

<a href="https://github.com/MortalSyndrome/void-linux-handbook"><img src="assets/repos/void-linux-handbook.svg" width="32%" alt="void-linux-handbook"></a>
<a href="https://github.com/MortalSyndrome/void-arsenal"><img src="assets/repos/void-arsenal.svg" width="32%" alt="void-arsenal"></a>
<a href="https://github.com/MortalSyndrome/void-packages"><img src="assets/repos/void-packages.svg" width="32%" alt="void-packages"></a>
<a href="https://github.com/MortalSyndrome/kit-vcs"><img src="assets/repos/kit-vcs.svg" width="32%" alt="kit-vcs"></a>
<a href="https://github.com/MortalSyndrome/discord-js-encyclopedia-fa.md"><img src="assets/repos/discord-js-encyclopedia-fa.md.svg" width="32%" alt="discord-js-encyclopedia-fa.md"></a>
<a href="https://github.com/MortalSyndrome/Black-Void-Packages"><img src="assets/repos/Black-Void-Packages.svg" width="32%" alt="Black-Void-Packages"></a>
<a href="https://github.com/MortalSyndrome/sawari-vis"><img src="assets/repos/sawari-vis.svg" width="32%" alt="sawari-vis"></a>
<a href="https://github.com/MortalSyndrome/voidforge"><img src="assets/repos/voidforge.svg" width="32%" alt="voidforge"></a>
<a href="https://github.com/MortalSyndrome/rust-persian-book"><img src="assets/repos/rust-persian-book.svg" width="32%" alt="rust-persian-book"></a>
<a href="https://github.com/MortalSyndrome/bunbungo-browser"><img src="assets/repos/bunbungo-browser.svg" width="32%" alt="bunbungo-browser"></a>
<a href="https://github.com/MortalSyndrome/x-cleaner"><img src="assets/repos/x-cleaner.svg" width="32%" alt="x-cleaner"></a>
<a href="https://github.com/MortalSyndrome/brave-github-extensions"><img src="assets/repos/brave-github-extensions.svg" width="32%" alt="brave-github-extensions"></a>
<a href="https://github.com/MortalSyndrome/discordpy-encyclopedia"><img src="assets/repos/discordpy-encyclopedia.svg" width="32%" alt="discordpy-encyclopedia"></a>
<a href="https://github.com/MortalSyndrome/x-bookmarks-pro"><img src="assets/repos/x-bookmarks-pro.svg" width="32%" alt="x-bookmarks-pro"></a>
<a href="https://github.com/MortalSyndrome/playbox"><img src="assets/repos/playbox.svg" width="32%" alt="playbox"></a>
<a href="https://github.com/MortalSyndrome/persian-translator-for-reddit"><img src="assets/repos/persian-translator-for-reddit.svg" width="32%" alt="persian-translator-for-reddit"></a>
<a href="https://github.com/MortalSyndrome/heatmap-desktop"><img src="assets/repos/heatmap-desktop.svg" width="32%" alt="heatmap-desktop"></a>
<a href="https://github.com/MortalSyndrome/cordium-ide"><img src="assets/repos/cordium-ide.svg" width="32%" alt="cordium-ide"></a>
<a href="https://github.com/MortalSyndrome/git-course-fa"><img src="assets/repos/git-course-fa.svg" width="32%" alt="git-course-fa"></a>
<a href="https://github.com/MortalSyndrome/linux-terminal-mastery"><img src="assets/repos/linux-terminal-mastery.svg" width="32%" alt="linux-terminal-mastery"></a>
<a href="https://github.com/MortalSyndrome/vim-nvim-mastery"><img src="assets/repos/vim-nvim-mastery.svg" width="32%" alt="vim-nvim-mastery"></a>
<a href="https://github.com/MortalSyndrome/git-cheat-sheet"><img src="assets/repos/git-cheat-sheet.svg" width="32%" alt="git-cheat-sheet"></a>
<a href="https://github.com/MortalSyndrome/linux-command-cheat-sheet"><img src="assets/repos/linux-command-cheat-sheet.svg" width="32%" alt="linux-command-cheat-sheet"></a>

<!--/repos-->
</div>
