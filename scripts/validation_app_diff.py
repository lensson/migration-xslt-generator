#!/usr/bin/env python3
"""
validation_app_diff.py - Display validation app code diff for changeset(s)

Usage:
    python validation_app_diff.py <changeset>
    python validation_app_diff.py <revision>:<node>
    python validation_app_diff.py <node_hash>
    python validation_app_diff.py <changeset1,changeset2,changeset3>
    python validation_app_diff.py --diff-only <changeset>

Examples:
    python validation_app_diff.py 535200
    python validation_app_diff.py 535200:a1b2c3d4e5f6
    python validation_app_diff.py 535200,535195,535190
    python validation_app_diff.py --diff-only 535200

Cross-platform compatible (Windows, Linux, macOS).
"""

import subprocess
import os
import sys
import re
from typing import Optional, Tuple, List, Dict


# Configuration
WORKSPACE = "/home/zhenac/fiber_code/sw"

# File patterns to include
INCLUDE_PATTERNS = r'\.(cpp|json)$'
INCLUDE_APPS = r'(switch_validator_app|xpon_validator_app|clock_validator_app|switch_validator|xpon_validator|TranslatorStrategy|ValidationRule)'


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
        # Format: rev:node - use NODE as source of truth (globally unique)
        parts = input_str.split(':', 1)
        node = parts[1]
        # Get revision from node
        rev_output, _ = run_hg_command(["log", "-r", node, "--template", "{rev}"])
        if rev_output.strip():
            return rev_output.strip(), node
        return None, node
    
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


def get_validation_files(revision: str) -> List[Dict]:
    """Get all validation app files modified in a revision."""
    output, _ = run_hg_command(["log", "-r", revision, "-v", "--template", "{file_mods}"])
    
    val_files = []
    for line in output.strip().split():
        if not line:
            continue
        if re.search(INCLUDE_PATTERNS, line) and re.search(INCLUDE_APPS, line):
            val_files.append({
                'path': line,
                'basename': os.path.basename(line),
                'type': 'cpp_rule' if line.endswith('.cpp') else 'json_config'
            })
    
    return val_files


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


def display_single_changeset(revision: str, source: str = "DIRECT", diff_only: bool = False) -> int:
    """Display diff for a single changeset. Returns exit code."""
    node = None
    
    # Parse revision/node
    if ':' in revision:
        parts = revision.split(':', 1)
        node = parts[1]
        rev_output, _ = run_hg_command(["log", "-r", node, "--template", "{rev}"])
        if not rev_output.strip():
            print(f"Error: Node {node} not found")
            return 1
        revision = rev_output.strip()
    elif re.match(r'^[0-9]+$', revision):
        pass  # Already a revision number
    else:
        # Node hash
        node = revision
        rev_output, _ = run_hg_command(["log", "-r", node, "--template", "{rev}"])
        if not rev_output.strip():
            print(f"Error: Node {node} not found")
            return 1
        revision = rev_output.strip()
    
    # Validate revision exists
    output, returncode = run_hg_command(["log", "-r", revision])
    if returncode != 0:
        print(f"Error: Revision {revision} not found")
        return 1
    
    # Get changeset info
    info = get_changeset_info(revision)
    if not info:
        print(f"Error: Could not get info for revision {revision}")
        return 1
    
    # Header
    print()
    print("=" * 60)
    print("  Validation App Code Diff Viewer")
    print("=" * 60)
    print()
    
    if source == "DIRECT":
        print(f"Changeset Input: {revision}")
        print(f"Source: Direct input (not from ChangeList)")
        print()
    
    print(f"Changeset: {info['rev']}")
    print(f"Node:       {info['node_full']}")
    print(f"Date:       {info['date_rfc']}")
    print(f"Author:     {info['author']}")
    print(f"Description: {info['desc']}")
    print()
    
    # Get validation files
    val_files = get_validation_files(revision)
    
    if not val_files:
        print("=" * 60)
        print()
        print(f"No validation app file updated in changeset {revision}.")
        print()
        print("Back to last option...")
        print()
        return 3
    
    # Calculate changes
    total_adds = 0
    total_dels = 0
    cpp_count = 0
    json_count = 0
    
    print(f"Modified Validation App Files ({len(val_files)}):")
    print("-" * 60)
    
    for idx, val_file in enumerate(val_files, 1):
        print()
        print(f"[{idx}] {val_file['basename']}")
        print(f"    Path: {val_file['path']}")
        print(f"    Type: {'Validation Rule (C++)' if val_file['type'] == 'cpp_rule' else 'Configuration (JSON)'}")
        
        if val_file['type'] == 'cpp_rule':
            cpp_count += 1
        else:
            json_count += 1
        
        diff_output = get_diff(revision, val_file['path'])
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
    
    # Summary
    print()
    print("=" * 60)
    print("  Summary")
    print("=" * 60)
    print()
    print(f"Changeset:    {info['rev']}")
    print(f"Node:         {info['node_full']}")
    print(f"Total Files:  {len(val_files)} files")
    print(f"  - C++ Rule Files: {cpp_count}")
    print(f"  - JSON Configs:   {json_count}")
    print()
    print(f"Total Add:    +{total_adds} lines")
    print(f"Total Delete: -{total_dels} lines")
    print()
    
    # Validation rule analysis
    print("=" * 60)
    print("  Validation Rule Analysis")
    print("=" * 60)
    print()
    print("Modified C++ Rules:")
    print()
    
    for idx, val_file in enumerate(val_files, 1):
        if val_file['type'] == 'cpp_rule':
            print(f"[{idx}] {val_file['basename']}")
            print("    -> Rule file modified - may need XSLT mapping")
            print()
    
    print("Modified JSON Configs:")
    print()
    
    for idx, val_file in enumerate(val_files, 1):
        if val_file['type'] == 'json_config':
            print(f"[{idx}] {val_file['basename']}")
            if 'TranslatorStrategyCategory.json' in val_file['basename']:
                print("    -> Strategy mapping changed - affects XSLT generation")
            elif 'ValidationRuleCategory.json' in val_file['basename']:
                print("    -> Rule category mapping changed")
            else:
                print("    -> Configuration file modified")
            print()
    
    print("=" * 60)
    
    # If in diff-only mode, return here
    if diff_only:
        return 0
    
    # Selection prompt
    print()
    print("  Select Validation App File for XSLT Generation")
    print("=" * 60)
    print()
    print("Please select an option:")
    print()
    
    if len(val_files) > 1:
        for i in range(len(val_files)):
            print(f"  {i+1} - Analyze {val_files[i]['basename']}")
        print(f"  A - Analyze ALL {len(val_files)} files")
    else:
        print(f"  1 - Analyze {val_files[0]['basename']}")
    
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
    if choice.upper() == 'A' and len(val_files) > 1:
        print("---")
        print(f"SELECTED: ALL")
        print(f"CHANGESET: {info['rev']}")
        print(f"NODE: {info['node_full']}")
        print(f"FILE_COUNT: {len(val_files)}")
        for i, f in enumerate(val_files, 1):
            print(f"FILE_{i}: {f['path']}")
            print(f"TYPE_{i}: {f['type']}")
        return 0
    
    elif choice.isdigit():
        idx = int(choice)
        if 1 <= idx <= len(val_files):
            print("---")
            print(f"SELECTED: {val_files[idx-1]['path']}")
            print(f"CHANGESET: {info['rev']}")
            print(f"NODE: {info['node_full']}")
            print(f"TYPE: {val_files[idx-1]['type']}")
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
    # Check for --diff-only flag
    diff_only = False
    args = sys.argv[1:]
    
    if args and args[0] == "--diff-only":
        diff_only = True
        args = args[1:]
    
    if not args:
        print(f"Usage: {sys.argv[0]} [options] <changeset|revision:node|node_hash|changeset1,changeset2,...>")
        print("Options:")
        print("  --diff-only    Show diff only, exit after displaying changes")
        print("Examples:")
        print(f"  {sys.argv[0]} 535200")
        print(f"  {sys.argv[0]} 535200:a1b2c3d4e5f6")
        print(f"  {sys.argv[0]} --diff-only 535200")
        sys.exit(1)
    
    input_str = args[0]
    
    # Check if multiple changesets
    if ',' in input_str:
        # Multiple changesets mode
        changesets = [s.strip() for s in input_str.split(',') if s.strip()]
        
        print()
        print("=" * 60)
        print("  Validation App Code Diff Viewer (Multiple Changesets)")
        print("=" * 60)
        print()
        print("Selected Changesets:")
        
        for idx, changeset in enumerate(changesets, 1):
            output, _ = run_hg_command(["log", "-r", changeset, "--template", "{desc|firstline}"])
            desc = output.strip() if output.strip() else "Unknown"
            print(f"  [{idx}] {changeset} - {desc}")
        
        print()
        print(f"Processing {len(changesets)} changesets...")
        
        # Process each changeset
        total_processed = 0
        for idx, changeset in enumerate(changesets, 1):
            print()
            print("=" * 60)
            print(f"  Changeset {idx}/{len(changesets)}: {changeset}")
            print("=" * 60)
            
            exit_code = display_single_changeset(changeset, source="MULTI", diff_only=diff_only)
            
            if exit_code == 3:
                # No validation files, skip
                continue
            elif exit_code not in (0, 2):
                sys.exit(exit_code)
            
            total_processed += 1
        
        if total_processed == 0:
            print()
            print("No validation app files found in any of the selected changesets.")
            sys.exit(3)
    else:
        # Single changeset mode
        exit_code = display_single_changeset(input_str, source="DIRECT", diff_only=diff_only)
        sys.exit(exit_code)


if __name__ == "__main__":
    main()
