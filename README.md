# beacon-station-144 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


A collection of DESIGN.md files analysis by popular brand design systems. Drop one into your project and let coding agents generate a matching UI.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# List available DESIGN.md files
python -m beacon_station list

# Generate UI from a DESIGN.md
python -m beacon_station generate --design airbnb
```

## Available DESIGN.md Files

- [airbnb](./design-md/airbnb/DESIGN.md) - Airbnb design system
- [clockwise](./design-md/clockwise/DESIGN.md) - Clockwise design system
- [github](./design-md/github/DESIGN.md) - GitHub design system
- [figma](./design-md/figma/DESIGN.md) - Figma design system
- [ant-design](./design-md/ant-design/DESIGN.md) - Ant Design v5

## Fix: Broken getdesign.md Links

**Issue #377**: The README.md files linked to `https://getdesign.md/{brand}/design-md` which returns `ERR_SSL_PROTOCOL_ERROR`. 

This has been fixed by pointing to GitHub raw content instead:
- `raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/{brand}/DESIGN.md`

## Contact

- **Website**: https://alanvo.net
- **X**: https://x.com/alanvoasi

## References

- Original source: https://github.com/VoltAgent/awesome-design-md
- Design system requests: https://github.com/VoltAgent/awesome-design-md/issues

Maintainer: Alan Vo <alanvo@gmail.com>
