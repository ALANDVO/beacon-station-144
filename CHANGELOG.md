# Changelog

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

- Enhanced `generate` command to parse and display DESIGN.md sections:
  - Color Palette, Typography, Components, Spacing System, Design Principles
  - New `_parse_design_sections()` helper function in `beacon_station/cli.py`
- Added structured section parsing for all 5 DESIGN.md files (airbnb, clockwise, github, figma, ant-design)
- Verify: `python3 -c "from beacon_station.cli import generate; generate('airbnb')"` displays parsed sections

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
