# Squishy Bakery menu

A menu for my squishies, styled like a bakery menu. Every picture is a washi-tape collage,
following the `make-tape-collage` style rules (github.com/sherlyryn/make-tape-collage).

- `output/menu_cover.png` – sticker-sheet cover
- `output/menu_page1.png` – cakes & sweets (No.01–08)
- `output/menu_page2.png` – bakes & bites (No.09–15)
- `output/cards/<name>.png` – one 3:4 card per squishy; `<name>_motif.png` is the transparent tape motif

Rebuild: `pip install pillow numpy && python3 build_menu.py`

- `tape.py` – tape renderer (translucent fibrous tape, torn edges, contact shadows, washi patterns, paper)
- `motifs.py` – one tape motif per squishy, plus the menu text (`MENU`)
- `stickers.py` – decorative tape stickers (gingham heart, lace labels, teddy, cats, jam jar, ...)
- `fonts/` – Fredoka, Gochi Hand, Caveat, Patrick Hand, Special Elite (SIL Open Font License, see `OFL-*.txt`)
