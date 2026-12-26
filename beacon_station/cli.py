"""CLI entry point for beacon-station-144."""

import sys
import re
from . import DESIGN_MDS


def list_designs():
    """List available DESIGN.md files."""
    print("Available DESIGN.md files:")
    for name, info in DESIGN_MDS.items():
        print(f"  - {name}: {info['path']}")


def _parse_design_sections(text):
    """Extract structured sections from a DESIGN.md file."""
    sections = {}
    # Match main section headers like "## Color Palette", "## Typography", etc.
    section_pattern = re.compile(r"^##\s+(.+)$", re.MULTILINE)
    # Also match sub-headers like "### Primary", "### Secondary" etc.
    sub_pattern = re.compile(r"^###\s+(.+)$", re.MULTILINE)

    # Find top-level sections
    top_matches = list(section_pattern.finditer(text))
    if not top_matches:
        return sections

    for i, match in enumerate(top_matches):
        section_title = match.group(1).strip()
        start = match.end()
        # End at the next top-level section, or at end of file
        if i + 1 < len(top_matches):
            end = top_matches[i + 1].start()
        else:
            end = len(text)
        section_text = text[start:end].strip()
        # Clean up the text: remove internal ### sub-headers for cleaner display
        # but keep their content
        lines = section_text.split("\n")
        cleaned_lines = []
        for line in lines:
            sub = sub_pattern.match(line)
            if sub:
                # Keep sub-header but inline it
                cleaned_lines.append(f"  {sub.group(1).strip()}:")
            else:
                cleaned_lines.append(line)
        sections[section_title] = "\n".join(cleaned_lines)

    return sections


def generate(design_name):
    """Generate UI from a DESIGN.md file."""
    if design_name not in DESIGN_MDS:
        print(f"Error: Unknown design '{design_name}'")
        print(f"Available: {', '.join(DESIGN_MDS.keys())}")
        sys.exit(1)

    info = DESIGN_MDS[design_name]
    design_path = info['path']

    # Read the DESIGN.md file
    try:
        with open(design_path, "r") as f:
            design_text = f.read()
    except FileNotFoundError:
        print(f"Error: DESIGN.md file not found at {design_path}")
        sys.exit(1)

    print(f"Generating UI from {design_name} DESIGN.md...")
    print(f"  Path: {design_path}")

    # Parse and display sections
    sections = _parse_design_sections(design_text)
    if sections:
        print()
        print("Design sections:")
        for title, content in sections.items():
            print(f"  {title}:")
            # Show first few lines of content, trimmed
            content_lines = content.split("\n")
            for line in content_lines[:8]:
                print(f"    {line}")
            if len(content_lines) > 8:
                print(f"    ... ({len(content_lines)} total lines)")
            print()
    else:
        print("  [No structured sections found in DESIGN.md]")

    print(f"  See the DESIGN.md file for full design tokens and components.")
