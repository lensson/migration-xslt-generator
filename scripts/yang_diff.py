#!/usr/bin/env python3
"""
yang_diff.py - Display YANG file diff for a given changeset/revision

Usage:
    python yang_diff.py <changeset>
    python yang_diff.py <revision>:<node>
    python yang_diff.py <node_hash>

Examples:
    python yang_diff.py 599970
    python yang_diff.py 599970:6af21798fe14
    python yang_diff.py 6af21798fe14

Cross-platform compatible (Windows, Linux, macOS).
"""

import subprocess
import os
import sys
import re
from typing import Optional, Tuple, List, Dict


# Configuration
WORKSPACE = "/home/zhenac/fiber_code/sw"


def run_hg_command(args: List[str], cwd: str = WORKSPACE) -> Tuple[str, int]:
    """Execute hg command and return output with return code."""
    try:
        result = subprocess.run(
            ["hg"] + args,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        return result.stdout, result.returncode
    except FileNotFoundError:
        return "", 127  # hg not found
    except Exception as e:
        return str(e), 1


def parse_changeset(input_str: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Parse changeset input (rev, rev:node, or node hash).
    Returns (revision, node_hash).
    """
    if ':' in input_str:
        # Format: rev:node
        parts = input_str.split(':', 1)
        return parts[0], parts[1]
    
    if re.match(r'^[0-9]+$', input_str):
        # Pure number - revision
        rev = input_str
        node_output, _ = run_hg_command(["log", "-r", rev, "--template", "{node|short}"])
        return rev, node_output.strip()
    
    # Assume node hash
    node = input_str
    rev_output, _ = run_hg_command(["log", "-r", node, "--template", "{rev}"])
    if rev_output.strip():
        return rev_output.strip(), node
    
    return None, None


def get_changeset_info(revision: str) -> Optional[Dict]:
    """Get changeset information."""
    output, returncode = run_hg_command([
        "log", "-r", revision,
        "--template={rev}|{node|short}|{date|isodate}|{date|rfc822date}|{desc|firstline}|{author|person}\n"
    ])
    
    if returncode != 0 or not output.strip():
        return None
    
    parts = output.strip().split('|')
    if len(parts) < 6:
        return None
    
    # Get full node hash
    full_node_output, _ = run_hg_command(["log", "-r", revision, "--template", "{node}"])
    
    return {
        'rev': parts[0],
        'node_short': parts[1],
        'date_iso': parts[2],
        'date_rfc': parts[3],
        'desc': parts[4],
        'author': parts[5],
        'node_full': full_node_output.strip()
    }


def get_yang_files(revision: str) -> List[str]:
    """Get all YANG files modified in a revision."""
    output, _ = run_hg_command(["log", "-r", revision, "-v", "--template", "{file_mods}"])
    
    yang_files = []
    for line in output.strip().split():
        if line.endswith('.yang'):
            yang_files.append(line)
    
    return list(set(yang_files))


def get_diff(revision: str, file_path: str) -> str:
    """Get diff for a specific file between revision-1 and revision."""
    prev_rev = str(int(revision) - 1)
    diff_output, _ = run_hg_command(["diff", f"-r{prev_rev}", f"-r{revision}", "-I", file_path])
    return diff_output


def count_changes(diff_output: str) -> Tuple[int, int]:
    """Count additions and deletions in diff output."""
    adds = 0
    dels = 0
    
    for line in diff_output.split('\n'):
        if line.startswith('+') and not line.startswith('+++'):
            adds += 1
        elif line.startswith('-') and not line.startswith('---'):
            dels += 1
    
    return adds, dels


def analyze_yang_diff(diff_output: str) -> List[str]:
    """Analyze YANG diff and return migration recommendations."""
    recommendations = []
    
    patterns = [
        (r'deviate\s+add', "Contains 'deviate add': May require data transformation for new constraints"),
        (r'deviate\s+delete', "Contains 'deviate delete': May require removing old data structures"),
        (r'deviate\s+replace', "Contains 'deviate replace': May require type/structure conversion"),
        (r'revision', "Contains new revision: Schema versioning detected"),
        (r'\bmust\s+', "Contains 'must' constraint: New validation rules added"),
        (r'\bleaf\b', "Contains 'leaf' changes: Field-level modifications"),
        (r'\bcontainer\b', "Contains 'container' changes: Structure modifications"),
        (r'\blist\s', "Contains 'list' changes: List structure modifications"),
        (r'\bidentity\s', "Contains 'identity' changes: New identity definitions"),
        (r'\btypedef\b', "Contains 'typedef' changes: Type definitions modified"),
    ]
    
    for pattern, message in patterns:
        if re.search(pattern, diff_output):
            recommendations.append(f"  -> {message}")
    
    return recommendations


def display_diff(revision: str, yang_files: List[str]) -> int:
    """Display diff for given revision and YANG files. Returns selection."""
    info = get_changeset_info(revision)
    if not info:
        print(f"Error: Could not get info for revision {revision}")
        return 1
    
    print()
    print("=" * 60)
    print("  YANG Diff Viewer")
    print("=" * 60)
    print()
    print(f"Changeset: {info['rev']}")
    print(f"Node:       {info['node_full']}")
    print(f"Date:       {info['date_rfc']}")
    print(f"Author:     {info['author']}")
    print(f"Description: {info['desc']}")
    print()
    print(f"Modified YANG Files ({len(yang_files)}):")
    print("-" * 60)
    
    total_adds = 0
    total_dels = 0
    file_basenames = []
    
    for idx, yang_file in enumerate(yang_files, 1):
        basename = os.path.basename(yang_file)
        file_basenames.append(basename)
        
        print()
        print(f"[{idx}] {basename}")
        print(f"    Path: {yang_file}")
        
        diff_output = get_diff(revision, yang_file)
        adds, dels = count_changes(diff_output)
        total_adds += adds
        total_dels += dels
        
        if diff_output.strip():
            print(f"    Changes: +{adds} / -{dels}")
            print()
            print("-" * 60)
            print(diff_output)
            print("-" * 60)
        else:
            print("    Changes: +0 / -0 (binary or non-text file)")
        print()
    
    print()
    print("=" * 60)
    print("  Summary")
    print("=" * 60)
    print()
    print(f"Changeset:    {info['rev']}")
    print(f"Node:         {info['node_full']}")
    print(f"YANG Files:   {len(yang_files)} files")
    print(f"Total Add:    +{total_adds} lines")
    print(f"Total Delete: -{total_dels} lines")
    print()
    
    # Migration analysis
    print("=" * 60)
    print("  Migration Analysis")
    print("=" * 60)
    print()
    
    for idx, yang_file in enumerate(yang_files, 1):
        basename = os.path.basename(yang_file)
        print(f"[{idx}] {basename}")
        
        diff_output = get_diff(revision, yang_file)
        recommendations = analyze_yang_diff(diff_output)
        
        if recommendations:
            for rec in recommendations:
                print(rec)
        else:
            print("  -> No specific migration patterns detected")
        print()
    
    print("=" * 60)
    print()
    print("  Select YANG File for XSLT Generation")
    print("=" * 60)
    print()
    print("Please select an option:")
    print()
    
    # Selection prompt
    if len(yang_files) > 1:
        for i in range(len(yang_files)):
            print(f"  {i+1} - Generate XSLT for {file_basenames[i]}")
        print(f"  A - Generate XSLT for ALL {len(yang_files)} YANG files")
    else:
        print(f"  1 - Generate XSLT for {file_basenames[0]}")
    
    print("  B - Back to changeset list")
    print("  Q - Quit")
    print()
    print("Enter your choice: ", end="", flush=True)
    
    try:
        choice = input().strip()
    except EOFError:
        choice = ""
    
    print()
    
    # Process choice
    if choice.upper() == 'A' and len(yang_files) > 1:
        print("---")
        print(f"SELECTED: ALL")
        print(f"CHANGESET: {info['rev']}")
        print(f"NODE: {info['node_full']}")
        print(f"FILE_COUNT: {len(yang_files)}")
        for i, f in enumerate(yang_files, 1):
            print(f"FILE_{i}: {f}")
        return 0
    
    elif choice.isdigit():
        idx = int(choice)
        if 1 <= idx <= len(yang_files):
            print("---")
            print(f"SELECTED: {yang_files[idx-1]}")
            print(f"CHANGESET: {info['rev']}")
            print(f"NODE: {info['node_full']}")
            return 0
    
    elif choice.upper() == 'B':
        print("Returning to changeset list...")
        return 2
    
    elif choice.upper() == 'Q':
        print("Exiting.")
        return 0
    
    else:
        print("Error: Invalid selection.")
        return 1


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <changeset|revision:node|node_hash>")
        print("Examples:")
        print(f"  {sys.argv[0]} 599970")
        print(f"  {sys.argv[0]} 599970:6af21798fe14")
        print(f"  {sys.argv[0]} 6af21798fe14")
        sys.exit(1)
    
    input_str = sys.argv[1]
    
    revision, node = parse_changeset(input_str)
    
    if not revision:
        print(f"Error: Could not parse input '{input_str}'")
        sys.exit(1)
    
    # Validate revision exists
    output, returncode = run_hg_command(["log", "-r", revision])
    if returncode != 0:
        print(f"Error: Revision {revision} not found")
        sys.exit(1)
    
    # Get YANG files
    yang_files = get_yang_files(revision)
    
    if not yang_files:
        print()
        print("=" * 60)
        print("  YANG Diff Viewer")
        print("=" * 60)
        print()
        
        info = get_changeset_info(revision)
        if info:
            print(f"Changeset: {info['rev']}")
            print(f"Node:       {info['node_full']}")
            print(f"Date:       {info['date_rfc']}")
            print(f"Author:     {info['author']}")
            print(f"Description: {info['desc']}")
        
        print()
        print("=" * 60)
        print()
        print(f"No YANG file updated in changeset {revision}.")
        print()
        print("Back to last option...")
        print()
        sys.exit(3)
    
    exit_code = display_diff(revision, yang_files)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
