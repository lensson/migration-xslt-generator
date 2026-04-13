#!/usr/bin/env python3
"""
interface.py - CLI Interface Templates for XSLT Migration Generator

This module contains all UI templates and interface functions used by the
XSLT migration tool. Centralizes interface definitions to avoid duplication.

Usage:
    from interface import show_choose_mode
    show_choose_mode()
"""

from typing import Optional


# =============================================================================
# CHOOSE MODE INTERFACE
# =============================================================================

def show_choose_mode(prompt: Optional[str] = None) -> None:
    """
    Display the main mode selection interface.

    Args:
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Enter your choice (1/2/3/4) or [Q] to quit: _"

    print("""
================================================================================
                         XSLT Migration Generator
================================================================================

  Step 1: Please choose a mode:

  [1] Mode 1: Intent-Based Generation
      Use when you know exactly what changes you want to make.
      Input: Natural language description + optional XML samples

  [2] Mode 2: YANG Change-Based Generation
      Use when YANG files have been modified.
      Input: YANG changeset diff from Mercurial
      Flow: find_yang_changes.py → select changeset → view diff

  [3] Mode 3: Validation Application Change-Based Generation
      Use when C++ validation rules have been modified.
      Input: C++ code changeset diff from Mercurial
      Apps: switch_validator, xpon_validator, clock_validator

  [4] Mode 4: File-Based Generation
      Use when you have C++ files or YANG files to provide directly.
      Input: Complete C++ file or deviation YANG file
      - Type A: C++ validation rule class (*CheckRule.cpp)
      - Type B: Deviation YANG file (*-dev.yang)

  """ + prompt)


def get_choose_mode_text() -> str:
    """
    Get the Choose Mode interface as a string.

    Returns:
        The complete Choose Mode interface text.
    """
    return """================================================================================
                         XSLT Migration Generator
================================================================================

  Step 1: Please choose a mode:

  [1] Mode 1: Intent-Based Generation
      Use when you know exactly what changes you want to make.
      Input: Natural language description + optional XML samples

  [2] Mode 2: YANG Change-Based Generation
      Use when YANG files have been modified.
      Input: YANG changeset diff from Mercurial
      Flow: find_yang_changes.py → select changeset → view diff

  [3] Mode 3: Validation Application Change-Based Generation
      Use when C++ validation rules have been modified.
      Input: C++ code changeset diff from Mercurial
      Apps: switch_validator, xpon_validator, clock_validator

  [4] Mode 4: File-Based Generation
      Use when you have C++ files or YANG files to provide directly.
      Input: Complete C++ file or deviation YANG file
      - Type A: C++ validation rule class (*CheckRule.cpp)
      - Type B: Deviation YANG file (*-dev.yang)

  Enter your choice (1/2/3/4) or [Q] to quit: _"""


# =============================================================================
# MODE 1: INTENT-BASED GENERATION INTERFACES
# =============================================================================

def show_collect_intent(prompt: Optional[str] = None) -> None:
    """
    Display Step 2.1.1: Intent Collection Interface for Mode 1.

    Args:
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Enter your intent description (or 'B' for Back, 'Q' to quit): _"

    print("""
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.1: Describe Your Intent

  Please describe the configuration changes you want to make:

  - Describe what the new/changed feature should do
  - Mention which YANG module(s) or configuration area is affected
  - Include any special constraints or conditions

  Example:
    "I want to add MAC address limit validation for PON ports.
     The validation should check if the MAC count exceeds the
     configured threshold and reject the operation if exceeded."

================================================================================

  """ + prompt)


def show_collect_input_xml(prompt: Optional[str] = None) -> None:
    """
    Display Step 2.1.2: Input XML Collection Interface.

    Args:
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Enter your input XML (or press Enter to skip, 'B' for Back, 'Q' to quit): _"

    print("""
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.2: Provide Input XML (Optional)

  If you have an example configuration BEFORE migration, paste it here.

  This helps verify the transformation is correct.

  Guidelines:
  - Paste complete XML configuration snippet
  - Include the relevant container/field structure
  - Ensure the XML is valid

================================================================================

  """ + prompt)


def show_collect_output_xml(prompt: Optional[str] = None) -> None:
    """
    Display Step 2.1.3: Output XML Collection Interface.

    Args:
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Enter your expected output XML (or press Enter to skip, 'B' for Back, 'Q' to quit): _"

    print("""
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.3: Provide Expected Output XML (Optional)

  If you know what the configuration should look like AFTER migration,
  paste it here.

  This helps verify the XSLT produces the correct output.

  Guidelines:
  - Paste complete XML configuration snippet
  - Show the expected structure after transformation
  - Ensure the XML is valid

================================================================================

  """ + prompt)


def show_confirm_intent(intent: str, has_input: bool = False, has_output: bool = False, prompt: Optional[str] = None) -> None:
    """
    Display Step 2.1.4: Final Intent Confirmation Interface.

    Args:
        intent: The collected intent text
        has_input: Whether input XML was provided
        has_output: Whether output XML was provided
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Confirm and proceed (Y/N/E/B/Q): _"

    input_status = "Yes" if has_input else "No"
    output_status = "Yes" if has_output else "No"

    print(f"""
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.4: Confirm Intent

  Your intent:

  {intent}

  Input XML provided: {input_status}
  Output XML provided: {output_status}

================================================================================

  """ + prompt)


# =============================================================================
# MODE 4: FILE-BASED GENERATION INTERFACES
# =============================================================================

def show_file_input(prompt: Optional[str] = None) -> None:
    """
    Display Step 2.4: File Input Interface for Mode 4.

    Args:
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Enter file path(s) or paste file content (comma-separated for multiple files): _"

    print("""
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4: File Input

  Please provide the file(s) you want to use for XSLT generation:

  Supported File Types:

  | File Type         | Description                    | Example                          |
  |-------------------|--------------------------------|----------------------------------|
  | C++ Rule File     | Validation rule class file     | *CheckRule.cpp, *Validator.cpp   |
  | Deviation YANG    | Full deviation YANG file       | *-dev.yang                       |
  | IACM YANG         | Full IACM YANG file            | bbf-qos-tm.yang                  |

  Input Methods:

  | Method         | Description                        | Example                          |
  |----------------|------------------------------------|----------------------------------|
  | File Path      | Full or relative path to file       | vobs/dsl/validation/rules/...    |
  | Paste          | Direct paste of file content        | (Paste entire file content)      |
  | Multiple Files | Comma-separated paths               | file1.cpp, file2.yang            |

================================================================================

  """ + prompt)


def get_file_input_text() -> str:
    """
    Get the File Input interface as a string.

    Returns:
        The complete File Input interface text.
    """
    return """================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4: File Input

  Please provide the file(s) you want to use for XSLT generation:

  Supported File Types:

  | File Type         | Description                    | Example                          |
  |-------------------|--------------------------------|----------------------------------|
  | C++ Rule File     | Validation rule class file     | *CheckRule.cpp, *Validator.cpp   |
  | Deviation YANG    | Full deviation YANG file       | *-dev.yang                       |
  | IACM YANG         | Full IACM YANG file            | bbf-qos-tm.yang                  |

  Input Methods:

  | Method         | Description                        | Example                          |
  |----------------|------------------------------------|----------------------------------|
  | File Path      | Full or relative path to file       | vobs/dsl/validation/rules/...    |
  | Paste          | Direct paste of file content        | (Paste entire file content)      |
  | Multiple Files | Comma-separated paths               | file1.cpp, file2.yang            |

================================================================================

  Enter file path(s) or paste file content (comma-separated for multiple files): _"""


def show_identify_type(file_type: str, file_path: str, details: dict, prompt: Optional[str] = None) -> None:
    """
    Display Step 2.4.2: Identify File Type Interface.

    Args:
        file_type: The identified file type ('cpp_rule', 'deviation_yang', 'iacm_yang')
        file_path: Path to the identified file
        details: Dictionary containing type-specific details
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Confirm file type (Y/N/E/B/Q): _"

    type_descriptions = {
        'cpp_rule': "C++ Validation Rule (New Validation)",
        'deviation_yang': "Deviation YANG (Full Logic)",
        'iacm_yang': "IACM YANG (Schema Modification)"
    }

    type_desc = type_descriptions.get(file_type, "Unknown Type")

    details_lines = []
    if file_type == 'cpp_rule':
        details_lines.append(f"Rule Class: {details.get('rule_class', 'N/A')}")
        details_lines.append(f"Validation Logic: {details.get('validation_logic', 'N/A')}")
        details_lines.append(f"YANG Domain: {details.get('yang_domain', 'N/A')}")
    elif file_type == 'deviation_yang':
        details_lines.append(f"Target Module: {details.get('target_module', 'N/A')}")
        details_lines.append(f"Deviation Count: {details.get('deviation_count', 0)}")
    elif file_type == 'iacm_yang':
        details_lines.append(f"YANG Module: {details.get('yang_module', 'N/A')}")
        details_lines.append(f"Namespace: {details.get('namespace', 'N/A')}")

    details_str = "\n  ".join(details_lines) if details_lines else "N/A"

    print(f"""
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.2: Identified File Type

  Type: {type_desc}

  File: {file_path}

  Details:
    {details_str}

================================================================================

  """ + prompt)


def show_confirm_files(files: list, file_type: str, related_yang: list, prompt: Optional[str] = None) -> None:
    """
    Display Step 2.4.4: Confirm Files Interface.

    Args:
        files: List of identified file paths
        file_type: The type of files ('cpp_rule', 'deviation_yang', 'iacm_yang')
        related_yang: List of related YANG files
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Confirm and proceed (Y/N/E/B/Q): _"

    type_descriptions = {
        'cpp_rule': "C++ Validation Rule (NEW)",
        'deviation_yang': "Deviation YANG (Full Logic)",
        'iacm_yang': "IACM YANG (Schema Modification)"
    }

    type_desc = type_descriptions.get(file_type, "Unknown Type")

    files_list = "\n  ".join([f"[{i+1}] {f}" for i, f in enumerate(files)])
    yang_list = "\n  ".join([f"[{i+1}] {y}" for i, y in enumerate(related_yang)]) if related_yang else "None"

    print(f"""
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.4: Confirm Files

  Type: {type_desc}

  Identified Files:
    {files_list}

  Related YANG Files:
    {yang_list}

================================================================================

  """ + prompt)


# =============================================================================
# MAIN ENTRY POINT (for testing)
# =============================================================================

if __name__ == "__main__":
    show_choose_mode()
