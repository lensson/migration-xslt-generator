#!/usr/bin/env python3
"""
find_validation_app_changes.py - Find recent validation app changes from Mercurial

Usage:
    python find_validation_app_changes.py

This script queries Mercurial for recent commits that modified validation app files.
Cross-platform compatible (Windows, Linux, macOS).
"""

import subprocess
import os
import sys
import re
from typing import List, Dict, Optional, Tuple


# Configuration
WORKSPACE = "/home/zhenac/fiber_code/sw"

# Validation app directories to search
VALIDATION_PATTERNS = [
    "vobs/dsl/sw/y/build/apps/switch_validator_app/**",
    "vobs/dsl/sw/y/build/apps/xpon_validator_app/**",
    "vobs/dsl/sw/y/build/apps/clock_validator_app/**",
    "vobs/dsl/sw/y/src/switch_validator/**",
    "vobs/dsl/sw/y/src/xpon_validator/**",
]

# File patterns to include
INCLUDE_PATTERNS = r'\.(cpp|json)$'
INCLUDE_APPS = r'(switch_validator_app|xpon_validator_app|clock_validator_app|switch_validator/|xpon_validator/|TranslatorStrategy|ValidationRule)'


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


def find_validation_changes(limit: int = 50, user: Optional[str] = None) -> List[Dict]:
    """Find recent commits with validation app file changes."""
    commits = []
    
    # Build hg log command with multiple -I patterns
    cmd = ["log", f"--limit={limit}"]
    for pattern in VALIDATION_PATTERNS:
        cmd.extend(["-I", pattern])
    
    cmd.append("--template={rev}|{node|short}|{date|isodate}|{desc|firstline}|{author|person}|{file_mods}\n")
    
    output, returncode = run_hg_command(cmd)
    
    if returncode != 0 or not output.strip():
        return []
    
    # Parse commits
    for line in output.strip().split('\n'):
        if '|' not in line:
            continue
        
        # file_mods is the last field and may contain multiple files separated by spaces
        parts = line.split('|')
        if len(parts) < 5:
            continue
        
        rev = parts[0]
        node = parts[1]
        date = parts[2]
        desc = parts[3]
        author = parts[4]
        file_mods_str = '|'.join(parts[5:]) if len(parts) > 5 else ""
        
        # Filter for validation app .cpp and .json files
        val_files = []
        for f in file_mods_str.replace(' ', '\n').split('\n'):
            if not f:
                continue
            if re.search(INCLUDE_PATTERNS, f) and re.search(INCLUDE_APPS, f):
                val_files.append(f)
        
        if not val_files:
            continue
        
        # Remove duplicates and count
        val_files = list(set(val_files))
        
        # Clean date
        date_clean = re.sub(r'\s+[+-]?\d{4}$', '', date)
        
        # Check if user's own commit
        user_marker = f"({author})"
        is_own = author == user
        
        commits.append({
            'rev': rev,
            'node': node,
            'date': date_clean,
            'desc': desc,
            'author': author,
            'files': val_files,
            'file_count': len(val_files),
            'is_own': is_own
        })
    
    return commits


def select_commits_for_display(commits: List[Dict], max_display: int = 3) -> List[Dict]:
    """Select commits to display: user's first, then others."""
    user_commits = [c for c in commits if c['is_own']]
    other_commits = [c for c in commits if not c['is_own']]
    
    selected = []
    source = ""
    
    if len(user_commits) >= max_display:
        selected = user_commits[:max_display]
        source = "your recent commits"
    else:
        # Add user's commits first
        for c in user_commits:
            selected.append(c)
        
        # Fill up with others
        needed = max_display - len(selected)
        for c in other_commits:
            if len(selected) >= max_display:
                break
            if c not in selected:
                selected.append(c)
        
        if len(user_commits) > 0:
            source = "your recent + others"
        else:
            source = "recent commits"
    
    return selected, source


def print_changetable(commits: List[Dict], source: str) -> None:
    """Print commits in a formatted table."""
    if not commits:
        print("No commits with validation app (.cpp/.json) files found")
        return
    
    print(f"(Showing {len(commits)} commits from {source})")
    print()
    
    # Calculate column widths
    col_widths = {
        'idx': 3,
        'rev': 10,
        'date': 16,
        'desc': 0,
        'file': 14
    }
    
    max_desc_len = 0
    max_file_len = 14
    
    for commit in commits:
        desc_with_marker = f"{commit['desc']} ({commit['author']})"
        max_desc_len = max(max_desc_len, len(desc_with_marker))
        
        for f in commit['files']:
            basename = os.path.basename(f)
            max_file_len = max(max_file_len, len(basename))
    
    col_widths['desc'] = min(max_desc_len, 65)
    
    # Build table
    PAD = 2
    C = {k: v + PAD for k, v in col_widths.items()}
    
    def build_border(char: str, join_char: str) -> str:
        parts = []
        for key in ['idx', 'rev', 'date', 'desc', 'file']:
            parts.append(char * C[key])
        return join_char.join(parts)
    
    top = "┌" + build_border("─", "┬") + "┐"
    mid = "├" + build_border("─", "┼") + "┤"
    bot = "└" + build_border("─", "┴") + "┘"
    
    fmt = "│{idx:<{c_idx}}│{rev:<{c_rev}}│{date:<{c_date}}│{desc:<{c_desc}}│{file:<{c_file}}│"
    
    print(top)
    print(fmt.format(
        idx=" #",
        rev="Changeset",
        date="Date",
        desc="Description",
        file="Validation Files",
        **C
    ))
    print(mid)
    
    for idx, commit in enumerate(commits, 1):
        desc_with_marker = f"{commit['desc']} ({commit['author']})"
        if len(desc_with_marker) > col_widths['desc']:
            desc_with_marker = desc_with_marker[:col_widths['desc']-3] + "..."
        
        files = commit['files']
        first_file = os.path.basename(files[0]) if files else ""
        
        print(fmt.format(
            idx=f" {idx}",
            rev=f" {commit['rev']}",
            date=f" {commit['date']}",
            desc=f" {desc_with_marker}",
            file=f" {first_file}",
            **C
        ))
        
        # Remaining files (show at most 3)
        for j in range(1, min(len(files), 3)):
            basename = os.path.basename(files[j])
            print(fmt.format(
                idx="",
                rev="",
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
                date="",
                desc="",
                file=f" ... +{len(files) - 3} more files",
                **C
            ))
        
        if idx < len(commits):
            print(mid)
    
    print(bot)


def get_changeset_from_index(commits: List[Dict], idx: int) -> Optional[str]:
    """Get changeset revision from index."""
    if 1 <= idx <= len(commits):
        return commits[idx - 1]['rev']
    return None


def run_validation_diff(changesets: str) -> int:
    """Run validation_app_diff.py for given changeset(s)."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    diff_script = os.path.join(script_dir, "validation_app_diff.py")
    
    if not os.path.exists(diff_script):
        # Fallback to .sh if .py doesn't exist
        diff_script = os.path.join(script_dir, "validation_app_diff.sh")
    
    try:
        result = subprocess.run(
            [sys.executable, diff_script, changesets],
            cwd=WORKSPACE
        )
        return result.returncode
    except Exception as e:
        print(f"Error running validation_app_diff: {e}")
        return 1


def main():
    """Main entry point."""
    print()
    print("=== Find Recent Validation App Changes ===")
    print()
    
    user = get_current_user()
    print(f"User: {user}")
    print()
    
    # Find validation changes
    commits = find_validation_changes(limit=50, user=user)
    
    if not commits:
        print("No commits with validation app files found")
        sys.exit(1)
    
    # Select commits for display
    selected_commits, source = select_commits_for_display(commits, max_display=3)
    print_changetable(selected_commits, source)
    
    # Interactive selection loop
    while True:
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
            
            exit_code = run_validation_diff(manual_input)
            
            if exit_code == 2:
                continue
            elif exit_code in (0, 1):
                sys.exit(exit_code)
            elif exit_code == 3:
                continue
            else:
                sys.exit(exit_code)
        
        elif ',' in choice:
            # Multiple selection (e.g., 1,2 or 1,2,3)
            selected_revs = []
            for sel in choice.split(','):
                sel = sel.strip()
                if sel.isdigit():
                    idx = int(sel)
                    rev = get_changeset_from_index(selected_commits, idx)
                    if rev:
                        selected_revs.append(rev)
            
            if selected_revs:
                changeset_str = ','.join(selected_revs)
                exit_code = run_validation_diff(changeset_str)
                
                if exit_code == 2:
                    continue
                elif exit_code in (0, 1):
                    sys.exit(exit_code)
                elif exit_code == 3:
                    continue
                else:
                    sys.exit(exit_code)
            else:
                print(f"Error: Invalid selection '{choice}'")
                continue
        
        elif choice.isdigit():
            # Single selection
            idx = int(choice)
            rev = get_changeset_from_index(selected_commits, idx)
            
            if rev:
                exit_code = run_validation_diff(rev)
                
                if exit_code == 2:
                    continue
                elif exit_code in (0, 1):
                    sys.exit(exit_code)
                elif exit_code == 3:
                    continue
                else:
                    sys.exit(exit_code)
            else:
                print(f"Error: Invalid selection '{choice}'")
                continue
        
        elif re.match(r'^[0-9]+:[a-f0-9]+$', choice) or re.match(r'^[0-9]+$', choice):
            # Direct changeset input
            exit_code = run_validation_diff(choice)
            
            if exit_code == 0:
                print()
                print("=" * 60)
                print("  Validation App Changes Detected")
                print("=" * 60)
                print()
                print(f"Changeset: {choice}")
                print()
                print("The above code changes may require XSLT migration script generation.")
                print()
                print("Select option:")
                print("  G             - Generate XSLT migration script")
                print("  V             - View code diff again")
                print("  B             - Back to changeset selection")
                print("  Q             - Quit and exit")
                print()
                print("Enter your choice: ", end="", flush=True)
                
                try:
                    confirm_choice = input().strip()
                except EOFError:
                    confirm_choice = ""
                
                print()
                
                if confirm_choice.upper() == 'G':
                    print("=" * 60)
                    print("  XSLT Generation via AI Agent")
                    print("=" * 60)
                    print()
                    print(f"Changeset: {choice}")
                    print()
                    print("Please use the AI agent to continue with XSLT generation.")
                    print()
                    print("The AI agent will:")
                    print("  1. Map code diff -> YANG schema")
                    print("  2. Analyze code changes and map to TranslatorStrategyCategory.json")
                    print("  3. Generate XSLT following Mode 3 workflow")
                    print()
                    print("Exiting script. Please use AI agent for XSLT generation.")
                    sys.exit(3)
                
                elif confirm_choice.upper() == 'V':
                    exit_code = run_validation_diff(choice)
                    if exit_code != 2:
                        continue
                
                elif confirm_choice.upper() == 'B':
                    continue
                
                elif confirm_choice.upper() == 'Q':
                    sys.exit(0)
                
                else:
                    print("Invalid choice. Returning to changeset selection...")
                    continue
            
            elif exit_code == 2:
                continue
            elif exit_code in (0, 1):
                sys.exit(exit_code)
            elif exit_code == 3:
                continue
            else:
                sys.exit(exit_code)
        
        else:
            print(f"Error: Invalid selection '{choice}'")
            continue


if __name__ == "__main__":
    main()
