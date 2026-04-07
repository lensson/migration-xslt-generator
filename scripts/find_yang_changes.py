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
from datetime import datetime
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

    # Parse commits
    for line in output.strip().split('\n'):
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

    return commits[:3]  # Return only top 3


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


def print_changetable(commits: List[Dict]) -> None:
    """Print commits in a formatted table."""
    if not commits:
        print("No commits with YANG files found")
        return

    # Calculate column widths
    col_widths = {
        'idx': 3,
        'rev': 10,
        'node': 12,
        'date': 16,
        'desc': 0,
        'file': 14
    }
    
    max_desc_len = 0
    max_file_len = 14
    
    for commit in commits:
        max_desc_len = max(max_desc_len, len(commit['desc']))
    
    col_widths['desc'] = min(max_desc_len, 65)
    
    for commit in commits:
        for f in commit['files']:
            basename = os.path.basename(f)
            max_file_len = max(max_file_len, len(f"{basename}|+{commit['adds']}/-{commit['dels']}"))
    
    col_widths['file'] = min(max_file_len, 80)
    
    # Build table
    PAD = 2
    C = {k: v + PAD for k, v in col_widths.items()}
    
    # Build borders
    def build_border(char: str, join_char: str) -> str:
        parts = []
        for key in ['idx', 'rev', 'node', 'date', 'desc', 'file']:
            parts.append(char * C[key])
        return join_char.join(parts)
    
    top = "┌" + build_border("─", "┬") + "┐"
    mid = "├" + build_border("─", "┼") + "┤"
    bot = "└" + build_border("─", "┴") + "┘"
    
    fmt = "│{idx:<{c_idx}}│{rev:<{c_rev}}│{node:<{c_node}}│{date:<{c_date}}│{desc:<{c_desc}}│{file:<{c_file}}│"
    
    print(top)
    print(fmt.format(
        idx=" #",
        rev="Changeset",
        node="Node",
        date="Date",
        desc="Description",
        file="YANG Files",
        **C
    ))
    print(mid)
    
    for idx, commit in enumerate(commits, 1):
        desc = commit['desc']
        if len(desc) > col_widths['desc']:
            desc = desc[:col_widths['desc']-3] + "..."
        
        files = commit['files']
        first_file = os.path.basename(files[0]) if files else ""
        first_file_entry = f"{first_file}|+{commit['adds']}/-{commit['dels']}"
        
        print(fmt.format(
            idx=f" {idx}",
            rev=f" {commit['rev']}",
            node=f" {commit['node']}",
            date=f" {commit['date']}",
            desc=f" {desc}",
            file=f" {first_file_entry}",
            **C
        ))
        
        # Remaining files
        for j in range(1, min(len(files), 3)):
            basename = os.path.basename(files[j])
            print(fmt.format(
                idx="",
                rev="",
                node="",
                date="",
                desc="",
                file=f" {basename}",
                **C
            ))
        
        # More files indicator
        if len(files) > 3:
            print(fmt.format(
                idx="",
                rev="",
                node="",
                date="",
                desc="",
                file=f" ... +{len(files) - 3} more files",
                **C
            ))
        
        if idx < len(commits):
            print(mid)
    
    print(bot)


def main():
    """Main entry point."""
    print()
    print("=== Find Recent YANG Changes ===")
    print()
    
    user = get_current_user()
    print(f"User: {user}")
    print()
    
    # Try user's commits first, then all if empty
    commits = find_yang_changes(limit=10, user=user)
    
    if not commits:
        commits = find_yang_changes(limit=10, user=None)
    
    if not commits:
        print("No commits with YANG files found")
        sys.exit(1)
    
    print_changetable(commits)
    
    print()
    print("Select option:")
    print("  1, 2, 3       - Select single or multiple (comma-separated) changesets")
    print("  4             - Input changeset(s) manually")
    print("  <changeset>   - Direct input (e.g., 518388)")
    print("  B             - Back to ChooseMode")
    print("  Q             - Quit and exit")
    print()


if __name__ == "__main__":
    main()
