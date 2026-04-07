---
name: migration-xslt-generator
description: Automatically generate XSLT migration scripts for Lightspan release upgrades, transforming ConfD configuration data. Use when creating XSLT migration files, upgrading board versions (e.g., LLLT-A from 26.3 to 26.6), or when YANG files are modified.
---

# Migration XSLT Generator

Generate XSLT migration scripts for Lightspan release upgrades to transform ConfD configuration data.

---

## Quick Start

When user says "I want to create XSLT" (or similar intent):

1. **Display the Choose Mode interface** - Reference [workflow.md](workflow.md#step-1-choose-mode)
2. **Wait for user to select a mode**
3. **Follow the workflow** for the selected mode

---

## Quick Reference Workflow

```
┌─────────┐
│  Start  │
└────┬────┘
     ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 1: Choose Mode ─┬──────────────────────────────────────────┤
│                      ├─ Mode 1: Intent-Based                    │
│                      ├─ Mode 2: YANG-Based                     │
│                      ├─ Mode 3: Validation-Based                │
│                      └─ Mode 4: File-Based                     │
└───────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 2: Input Collection (Mode-Specific)                         │
│                                                                      │
│  Mode 1: 2.1.1 Collect Intent → 2.1.4 Confirm                     │
│  Mode 2: 2.2.1 Search → 2.2.2 Select → 2.2.3 View → 2.2.4 Select  │
│  Mode 3: 2.3.1 Search → 2.3.2 Select → 2.3.3 View → 2.3.4 Map → 2.3.5 Select │
│  Mode 4: 2.4.1 Receive → 2.4.2 Identify → 2.4.3 Read YANG → 2.4.4 Confirm │
└───────────────────────────────────────────────────────────────────┘
                              │
                              ▼
     ┌───────────────────────────────────────────────────────────────────┐
     │ Step 3-8: Common Steps                                              │
     │                                                                     │
     │ Step 3: Read YANG Schema                                             │
     │ Step 4: Analyze Changes                                              │
     │ Step 5: Decision Matrix ─┬─ XSLT Required → Step 6-7              │
     │                         └─ No XSLT → Show Reason                     │
     │ Step 6: Generate XSLT                                                │
     │ Step 7: User Feedback Loop (Repeat until satisfied)                    │
     │ Step 8: Save & Board Integration                                     │
     └───────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                         ┌─────────┐
                         │   Done  │
                         └─────────┘
```

---

## Four Generation Modes

| Mode | Name | Use Case | Input Type |
|------|------|----------|------------|
| Mode 1 | Intent-Based | User knows exactly what changes they want | Intent description + Sample XML |
| Mode 2 | YANG-Based | YANG files have been modified | YANG changeset diff |
| Mode 3 | Validation Application Change-Based | C++ validation rules have been modified | C++ code changeset diff |
| Mode 4 | File-Based | User provides files directly | Whole C++ file or deviation YANG |

### Mode 4 File Types

| File Type | Description | Use Case |
|-----------|-------------|----------|
| C++ Rule File | Validation rule class (`*CheckRule.cpp`) | New validation rule for migration |
| Deviation YANG | Full deviation YANG file (`*-dev.yang`) | Add migration for deviation logic |

---

## Documentation Map

| Document | Purpose |
|----------|---------|
| [workflow.md](workflow.md) | Complete workflow, decision logic, process flow |
| [gui.md](gui.md) | UI templates and interface definitions |
| [Strategy.md](Strategy.md) | Transformation logic, classification rules, XSLT patterns |
| [Background.md](Background.md) | XSLT framework, version info, domain mapping |

---

## Tools

| Script | Purpose |
|--------|---------|
| `scripts/find_yang_changes.py` | Find YANG changes in hg commits |
| `scripts/yang_diff.py` | Display YANG diff for changeset |
| `scripts/find_validation_app_changes.py` | Find validation app changes |
| `scripts/validation_app_diff.py` | Display validation app diff |

---

## Workspace Structure

| Type | Location |
|------|----------|
| YANG schema | `vobs/dsl/yang/` |
| XSLT scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/` |
| Merged scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/merged/` |
| Domain scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/<domain>/` |

---

## YANG Change Decision Matrix (Quick Reference)

| YANG Change | XSLT Required |
|-------------|---------------|
| `deviate not-supported` | **Yes** |
| `deviate replace` type | **Yes** |
| `deviate add` with `default` | **Yes** |
| `deviate add` with `must constraint` | **Yes** |
| `deviate add` with `mandatory true` | **Yes** |
| `deviate add` optional leaf | **No** |
| `deviate add` with `unique` | **No** |
| `revision` only change | **No** |

For complete decision rules, see [Strategy.md](Strategy.md).
