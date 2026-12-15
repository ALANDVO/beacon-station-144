"""CLI entry point for beacon-station-144."""

import sys
from . import DESIGN_MDS

def list_designs():
    """List available DESIGN.md files."""
    print("Available DESIGN.md files:")
    for name, info in DESIGN_MDS.items():
        print(f"  - {name}: {info['path']}")

def generate(design_name):
    """Generate UI from a DESIGN.md file."""
    if design_name not in DESIGN_MDS:
        print(f"Error: Unknown design '{design_name}'")
        print(f"Available: {', '.join(DESIGN_MDS.keys())}")
        sys.exit(1)
    
    info = DESIGN_MDS[design_name]
    design_path = info['path']
    
    print(f"Generating UI from {design_name} DESIGN.md...")
    print(f"  Path: {design_path}")
    print(f"  See the DESIGN.md file for full design tokens and components.")
    # In a full implementation, this would parse the DESIGN.md and generate UI code
    print("  [UI generation placeholder - see DESIGN.md for design system details]")
