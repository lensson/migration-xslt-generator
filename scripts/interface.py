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


def show_confirm_intent(intent: str, prompt: Optional[str] = None) -> None:
    """
    Display Step 2.1.2: Intent Confirmation Interface.

    Args:
        intent: The collected intent text
        prompt: Optional custom prompt text (defaults to standard)
    """
    if prompt is None:
        prompt = "Confirm and proceed (Y/N/B/Q): _"

    print(f"""
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.2: Confirm Intent

  Your intent:

  {intent}

================================================================================

  """ + prompt)


# =============================================================================
# MAIN ENTRY POINT (for testing)
# =============================================================================

if __name__ == "__main__":
    show_choose_mode()
