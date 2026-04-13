#!/usr/bin/env python3
"""
find_yang_changes.py - Find recent YANG changes from Mercurial repository

Usage:
    python find_yang_changes.py

This script queries Mercurial for recent commits that modified YANG files.
Cross-platform compatible (Windows, Linux, macOS).
"""

import subprocess
import os
import sys
import re
from typing import List, Dict, Optional, Tuple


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


def get_current_user() -> str:
    """Get current Mercurial username."""
    output, _ = run_hg_command(["config", "ui.username"])
    if output:
        # Extract name before '<'
        user = output.split('<')[0].strip()
        if user:
            return user
    # Fallback
    return os.environ.get("USER", os.environ.get("USERNAME", "zhenac"))


def format_short_date(date_str: str) -> str:
    """Format date string to short format (first 16 chars)."""
    return date_str[:16] if len(date_str) >= 16 else date_str


def find_yang_changes(limit: int = 10, user: Optional[str] = None) -> List[Dict]:
    """Find recent commits with YANG file changes."""
    commits = []

    # Build hg log command
    cmd = ["log", f"--limit={limit}", "-I", "vobs/dsl/yang/**/*.yang"]
    
    if user:
        cmd.extend(["-u", user])
    
    cmd.append("--template={rev}|{node|short}|{date|isodate}|{desc|firstline}\n")

    output, returncode = run_hg_command(cmd)

    if returncode != 0 or not output.strip():
        return []

    # Parse commits - only take top 3
    count = 0
    for line in output.strip().split('\n'):
        if count >= 3:
            break
        if '|' not in line:
            continue
        
        parts = line.split('|')
        if len(parts) >= 4:
            rev = parts[0]
            node = parts[1]
            date = format_short_date(parts[2])
            desc = parts[3] if len(parts) > 3 else ""

            # Get YANG files for this revision
            yang_files, adds, dels = get_yang_files_for_rev(rev)
            
            if yang_files:
                commits.append({
                    'rev': rev,
                    'node': node,
                    'date': date,
                    'desc': desc,
                    'files': yang_files,
                    'adds': adds,
                    'dels': dels,
                    'file_count': len(yang_files)
                })
                count += 1

    return commits


def get_yang_files_for_rev(rev: str) -> Tuple[List[str], int, int]:
    """Get YANG files modified in a specific revision."""
    # Get file mods
    output, _ = run_hg_command(["log", "-r", rev, "-v", "--template", "{file_mods}"])
    
    yang_files = []
    for line in output.strip().split():
        if line.endswith('.yang'):
            yang_files.append(line)
    
    yang_files = list(set(yang_files))  # Remove duplicates
    
    # Calculate adds/deletes
    total_adds = 0
    total_dels = 0
    
    for yang_file in yang_files:
        diff_output, _ = run_hg_command(["diff", f"-r{str(int(rev)-1)}", f"-r{rev}", "-I", yang_file])
        if diff_output:
            for line in diff_output.split('\n'):
                if line.startswith('+') and not line.startswith('+++'):
                    total_adds += 1
                elif line.startswith('-') and not line.startswith('---'):
                    total_dels += 1
    
    return yang_files, max(0, total_adds - 1), total_dels  # Subtract 1 for the diff header line


def build_table(commits: List[Dict]) -> None:
    """Build and print the commits table using printf-style formatting."""
    if not commits:
        print("No commits with YANG files found")
        return

    # Column widths: content-only (no padding)
    col_widths = {
        'idx': 3,      # #
        'rev': 10,     # Changeset
        'node': 12,    # Node
        'date': 16,    # Date
        'desc': 0,     # Description
        'file': 14     # YANG Files (file|+add/-del)
    }
    
    max_desc_len = 0
    max_file_len = 14
    
    for commit in commits:
        max_desc_len = max(max_desc_len, len(commit['desc']))
        for f in commit['files']:
            basename = os.path.basename(f)
            entry = f"{basename}|+{commit['adds']}/-{commit['dels']}"
            max_file_len = max(max_file_len, len(entry))
    
    col_widths['desc'] = min(max_desc_len, 65)
    col_widths['file'] = min(max_file_len, 80)
    
    PAD = 2
    C = {k: v + PAD for k, v in col_widths.items()}
    
    # Build borders using printf (same as bash)
    def build_border(join_char: str, start_char: str, end_char: str) -> str:
        parts = []
        for key in ['idx', 'rev', 'node', 'date', 'desc', 'file']:
            char = "─" * C[key]
            parts.append(char)
        return start_char + join_char.join(parts) + end_char
    
    top = build_border("┬", "┌", "┐")
    mid = build_border("┼", "├", "┤")
    bot = build_border("┴", "└", "┘")
    
    # Print table header
    print(top)
    print(f"│{' #':<{C['idx']}}│{'Changeset':<{C['rev']}}│{'Node':<{C['node']}}│{'Date':<{C['date']}}│{'Description':<{C['desc']}}│{'YANG Files':<{C['file']}}│")
    print(mid)
    
    first_commit = True
    for idx, commit in enumerate(commits, 1):
        desc = commit['desc']
        if len(desc) > col_widths['desc']:
            desc = desc[:col_widths['desc']-3] + "..."
        
        files = commit['files']
        first_file = os.path.basename(files[0]) if files else ""
        first_file_entry = f"{first_file}|+{commit['adds']}/-{commit['dels']}"
        
        # Print separator before commit (except first)
        if not first_commit:
            print(mid)
        first_commit = False
        
        # First row: commit info + first file entry
        print(f"│ {idx:<{C['idx']-1}}│ {commit['rev']:<{C['rev']-1}}│ {commit['node']:<{C['node']-1}}│ {commit['date']:<{C['date']-1}}│ {desc:<{C['desc']-1}}│ {first_file_entry:<{C['file']-1}} │")
        
        # Remaining file entries (one per line)
        for j in range(1, len(files)):
            basename = os.path.basename(files[j])
            print(f"│{' ' * C['idx']}│{' ' * C['rev']}│{' ' * C['node']}│{' ' * C['date']}│{' ' * C['desc']}│ {basename:<{C['file']-1}} │")
        
        # More files indicator
        if len(files) > 3:
            more_msg = f"... +{len(files) - 3} more files"
            print(f"│{' ' * C['idx']}│{' ' * C['rev']}│{' ' * C['node']}│{' ' * C['date']}│{' ' * C['desc']}│ {more_msg:<{C['file']-1}} │")
    
    print(bot)


def get_changeset_from_index(commits: List[Dict], idx: int) -> Optional[str]:
    """Get changeset revision from index."""
    if 1 <= idx <= len(commits):
        return commits[idx - 1]['rev']
    return None


def run_yang_diff(changesets: str) -> int:
    """Run yang_diff.py for given changeset(s)."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    diff_script = os.path.join(script_dir, "yang_diff.py")
    
    if not os.path.exists(diff_script):
        diff_script = os.path.join(script_dir, "yang_diff.sh")
    
    try:
        result = subprocess.run(
            [sys.executable, diff_script, changesets],
            cwd=WORKSPACE
        )
        return result.returncode
    except Exception as e:
        print(f"Error running yang_diff: {e}")
        return 1


def main():
    """Main entry point."""
    user = get_current_user()
    
    print()
    print(f"=== Find Recent YANG Changes for User: {user} ===")
    print()

    # Try user's commits first, then all if empty
    commits = find_yang_changes(limit=10, user=user)
    
    if not commits:
        commits = find_yang_changes(limit=10, user=None)
    
    if not commits:
        print("No commits with YANG files found")
        sys.exit(1)
    
    # Interactive loop
    while True:
        build_table(commits)
        
        print()
        print("Select option:")
        print("  1, 2, 3       - Select single or multiple (comma-separated) changesets")
        print("  4             - Input changeset(s) manually")
        print("  <changeset>   - Direct input (e.g., 518388)")
        print("  B             - Back to ChooseMode")
        print("  Q             - Quit and exit")
        print()
        print("Enter your choice: ", end="", flush=True)
        
        try:
            choice = input().strip()
        except EOFError:
            choice = ""
        
        print()
        
        if choice.upper() == 'B':
            print("Returning to ChooseMode...")
            sys.exit(2)
        
        elif choice.upper() == 'Q':
            print("Exiting.")
            sys.exit(0)
        
        elif choice == '4':
            # Manual input
            print("Enter changeset number or node hash:")
            print("> ", end="", flush=True)
            try:
                manual_input = input().strip()
            except EOFError:
                manual_input = ""
            
            if not manual_input:
                print("No input provided. Returning to change list...")
                continue
            
            exit_code = run_yang_diff(manual_input)
            if exit_code == 2:
                continue
            elif exit_code in (0, 1):
                sys.exit(exit_code)
            else:
                sys.exit(exit_code)
        
        elif ',' in choice:
            # Multiple selection (e.g., 1,2 or 1,2,3)
            selected_revs = []
            for sel in choice.split(','):
                sel = sel.strip()
                if sel.isdigit():
                    idx = int(sel)
                    rev = get_changeset_from_index(commits, idx)
                    if rev:
                        selected_revs.append(rev)
            
            if selected_revs:
                changeset_str = ','.join(selected_revs)
                exit_code = run_yang_diff(changeset_str)
                
                if exit_code == 2:
                    continue
                elif exit_code in (0, 1):
                    sys.exit(exit_code)
                else:
                    sys.exit(exit_code)
            else:
                print(f"Error: Invalid selection '{choice}'")
                continue
        
        elif choice.isdigit():
            # Single selection
            idx = int(choice)
            rev = get_changeset_from_index(commits, idx)
            
            if rev:
                exit_code = run_yang_diff(rev)
                
                if exit_code == 2:
                    continue
                elif exit_code in (0, 1):
                    sys.exit(exit_code)
                else:
                    sys.exit(exit_code)
            else:
                print(f"Error: Invalid selection '{choice}'")
                continue
        
        elif re.match(r'^[0-9]+:[a-f0-9]+$', choice) or re.match(r'^[0-9]+$', choice):
            # Direct changeset input
            exit_code = run_yang_diff(choice)
            
            if exit_code == 2:
                continue
            elif exit_code in (0, 1):
                sys.exit(exit_code)
            else:
                sys.exit(exit_code)
        
        else:
            print(f"Error: Invalid selection '{choice}'")
            continue


if __name__ == "__main__":
    main()
