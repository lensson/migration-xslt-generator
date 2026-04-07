---
name: migration-xslt-generator
description: Automatically generate XSLT migration scripts for Lightspan release upgrades, transforming ConfD configuration data. Use when creating XSLT migration files, upgrading board versions (e.g., LLLT-A from 26.3 to 26.6), or when YANG files are modified.
---

# Migration XSLT Generator

Generate XSLT migration scripts for Lightspan release upgrades to transform ConfD configuration data.

---

## File Responsibilities

| File | Purpose |
|------|---------|
| **workflow.md** | Complete workflow steps, decision logic, process flow |
| **gui.md** | All UI templates and interface definitions |
| **Strategy.md** | Transformation logic, classification rules, XSLT patterns |
| **Background.md** | XSLT framework, version info, domain mapping, reference data |

---

## Quick Start - Choose Mode

When user says "I want to create XSLT" (or similar intent), **display the Choose Mode interface from [gui.md](gui.md#step-1-choose-mode)**, then wait for user selection.

---

## Workflow Overview

```
+=================================================================================+
|                    Unified XSLT Generation Workflow                              |
+=================================================================================+

    ┌─────────┐
    │  Start  │
    └────┬────┘
         │
         ▼
+-------------------------------------------------------------------+
|  Step 1: Choose Mode                                              |
|  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐    |
|  │  Mode 1   │  │  Mode 2   │  │  Mode 3   │  │  Mode 4   │    |
|  │  Intent   │  │   YANG    │  │Validation │  │   File    │    |
|  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘    |
+-------------------------------------------------------------------+
         │               │               │               │
         ▼               ▼               ▼               ▼
+-------------------------------------------------------------------+
|  Step 2: Input Collection (Mode-Specific)                          |
+-------------------------------------------------------------------+
         │               │               │               │
    ┌────┴────┐    ┌─────┴─────┐   ┌────┴────┐   ┌────┴────┐
    │ 2.1.x   │    │  2.2.x    │   │  2.3.x   │   │  2.4.x   │
    │ Intent  │    │   YANG    │   │Validation│   │   File   │
    │  Input  │    │   Input   │   │  Input   │   │   Input   │
    └────┬────┘    └─────┬─────┘   └────┬────┘   └────┬────┘
         │               │               │               │
         │    ┌──────────┴──────────┐     │     ┌──────┴──────┐
         │    │                     │     │     │              │
         ▼    ▼                     ▼     ▼     ▼              ▼
    ┌─────────────────────────────────────────────┐  ┌─────────────────┐
    │  Step 2.3.4: Map to YANG (Mode 3 only)   │  │ Mode 4 Types:   │
    └──────────────────┬──────────────────────────┘  │ - 2.4.1: C++    │
                       │                             │ - 2.4.2: Dev YANG│
                       ▼                             └─────────────────┘
                       ▼
+-------------------------------------------------------------------+
|  Step 3: Read YANG Schema                                        │
|  - Load IACM YANG files                                           |
|  - Load Deviation YANG files                                      |
+-------------------------------------------------------------------+
         │
         ▼
+-------------------------------------------------------------------+
|  Step 4: Analyze Changes                                          |
|  - Classify intent type                                            |
|  - Identify transformation patterns                                 |
+-------------------------------------------------------------------+
         │
         ▼
+-------------------------------------------------------------------+
|  Step 5: Decision Matrix                                           │
|  ┌─────────────────┐     ┌─────────────────┐                     │
|  │ XSLT Required   │     │ No XSLT Needed  │                     │
|  │ Continue        │     │ Show Reason     │                     │
|  └────────┬────────┘     └────────┬────────┘                     │
+-------------------------------------------------------------------+
         │               │
         ▼               ▼
+-------------------------------------------------------------------+
|  Step 6: Generate XSLT                                            │
|  - Apply transformation patterns                                     │
|  - Generate migration script                                       │
+-------------------------------------------------------------------+
         │
         ▼
+-------------------------------------------------------------------+
|  Step 7: User Feedback Loop                                        │
|  ┌─────────────────────────────────────────┐                     │
|  │ Display XSLT → Get Feedback → Modify    │◄──┐                  │
|  │ (Repeat until user is satisfied)       │   │                  │
|  └─────────────────────────────────────────┘   │                  │
+-------------------------------------------------------------------+   │
         │                                           │
         ▼                                           │
+-------------------------------------------------------------------+   │
|  Step 8: Save XSLT to File                                        │   │
|  - Choose domain                                                   │   │
|  - Enter version (source → target)                                │   │
+-------------------------------------------------------------------+   │
         │                                           │
         ▼                                           │
+-------------------------------------------------------------------+   │
|  Board Integration (Optional)                                       │   │
|  - Select boards                                                   │   │
|  - Update merged XSLT files                                        │   │
+-------------------------------------------------------------------+   │
         │                                           │
         └───────────────────────────────────────────┘
         │
         ▼
    ┌─────────┐
    │   Done  │
    └─────────┘

+=================================================================================+
|  Step 2 Substeps Detail                                                   |
+=================================================================================+

Mode 1 (Intent-Based) - Step 2.1:
  ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
  │  2.1.1    │───►│  2.1.2    │───►│  2.1.3    │───►│  2.1.4    │
  │  Collect   │    │  Collect   │    │  Collect   │    │  Confirm  │
  │  Intent   │    │  Input XML │    │  Output XML│    │  Intent   │
  │  (Required)│    │  (Optional)│    │  (Optional)│    │           │
  └───────────┘    └───────────┘    └───────────┘    └─────┬─────┘
                                                            │
Mode 2 (YANG-Based) - Step 2.2:                            ▼
  ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
  │  2.2.1    │───►│  2.2.2    │───►│  2.2.3    │───►│  2.2.4    │
  │  Search   │    │  Select   │    │  View Diff│    │  Select   │
  │  Changes  │    │  Changeset│    │           │    │  YANG File│
  │  (HG)    │    │           │    │           │    │           │
  └───────────┘    └───────────┘    └───────────┘    └───────────┘

Mode 3 (Validation-Based) - Step 2.3:
  ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
  │  2.3.1    │───►│  2.3.2    │───►│  2.3.3    │───►│  2.3.4    │───►│  2.3.5    │
  │  Search   │    │  Select   │    │  View Code│    │  Map to   │    │  Select   │
  │  Changes  │    │  Changeset│    │  Diff     │    │  YANG     │    │  File     │
  │  (HG)    │    │           │    │           │    │           │    │           │
  └───────────┘    └───────────┘    └───────────┘    └───────────┘    └───────────┘

Mode 4 (File-Based) - Step 2.4:
  ┌───────────┐    ┌───────────┐    ┌───────────┐    ┌───────────┐
  │  2.4.1    │───►│  2.4.2    │───►│  2.4.3    │───►│  2.4.4    │
  │  Receive  │    │  Identify │    │  Read     │    │  Confirm  │
  │  File(s)  │    │  Type     │    │  Related  │    │  Files    │
  │  (Path/   │    │  (C++/    │    │  YANG     │    │           │
  │   Paste)  │    │   YANG)   │    │  Schema   │    │           │
  └───────────┘    └─────┬─────┘    └───────────┘    └─────┬─────┘
                         │                                  │
                         └──────┬───────────────────────────┘
                                │
            ┌────────────────────┴────────────────────┐
            ▼                                         ▼
      ┌───────────┐                             ┌───────────┐
      │  2.4.2.1  │                             │  2.4.2.2  │
      │  C++ Rule │                             │  Dev YANG │
      │  (New     │                             │  (Full    │
      │  Valid.)  │                             │  Logic)   │
      └───────────┘                             └───────────┘

```

---

## Workflow Steps

| Step | Name | Description |
|------|------|-------------|
| Step 1 | Choose Mode | Select input mode (Intent/YANG/Validation/File) |
| Step 2 | Input Collection | Gather input based on selected mode |
| Step 3 | Read Schema | Read YANG schema files |
| Step 4 | Analyze Changes | Analyze and classify changes |
| Step 5 | Decision | Determine if XSLT is required |
| Step 6 | Generate XSLT | Generate XSLT migration script |
| Step 7 | User Feedback | Review and modify generated XSLT |
| Step 8 | Save & Board Integration | Save XSLT to domain directory and integrate |

---

## Step 1: Choose Mode

Reference: [gui.md - Choose Mode Interface](gui.md#step-1-choose-mode)

### Available Modes

| Mode | Name | Use Case |
|------|------|----------|
| Mode 1 | Intent-Based | User knows exactly what changes they want |
| Mode 2 | YANG-Based | YANG files have been modified (via Mercurial) |
| Mode 3 | Validation Application Change-Based | C++ validation rules have been modified (via Mercurial) |
| Mode 4 | File-Based | User provides files directly (C++ class or deviation YANG) |

---

## Step 2: Input Collection

Step 2 is mode-specific. Based on the selected mode from Step 1, proceed to the corresponding substep:

| Substep | Mode | Output to Step 3 | Reference |
|---------|------|------------------|-----------|
| Step 2.1 | Mode 1: Intent-Based | Intent description + Sample XML (optional) | [gui.md#step-21](gui.md#step-21-intent-input) |
| Step 2.2 | Mode 2: YANG-Based | YANG file changeset diff | [gui.md#step-22](gui.md#step-22-yang-input) |
| Step 2.3 | Mode 3: Validation Application Change-Based | C++ file changeset diff | [gui.md#step-23](gui.md#step-23-validation-input) |
| Step 2.4 | Mode 4: File-Based | Whole YANG file or C++ file content | [gui.md#step-24](gui.md#step-24-file-input) |

### Step 2 Output Summary

| Mode | Output Type | Description |
|------|-------------|-------------|
| Mode 1 | Intent + Sample XML | Natural language description of desired transformation, plus optional before/after XML samples |
| Mode 2 | YANG Diff | Diff output showing specific YANG changes (deviate add/delete/replace) from Mercurial changeset |
| Mode 3 | Code Diff | Diff output showing C++ code changes from Mercurial changeset |
| Mode 4 | Whole File | Complete file content (deviation YANG file or C++ validation rule class) |

---

## Step 2.1: Mode 1 - Intent Input

Reference: [gui.md - Step 2.1 Intent Input](gui.md#step-21-intent-input)

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 2.1.1 | Collect Intent | Ask user to describe the migration intent |
| 2.1.2 | Collect Input XML (Optional) | Ask for sample input XML if available |
| 2.1.3 | Collect Output XML (Optional) | Ask for expected output XML if available |
| 2.1.4 | Confirm Intent | Display summary and confirm before proceeding |

### 2.1.1: Collect Intent

**Purpose:** Collect migration intent from the user.

**Required Input:** Migration Intent - Description of what transformation is needed

**Intent Classification (Reference [Strategy.md](Strategy.md)):**

| Intent Type | Pattern | Example |
|-------------|---------|---------|
| DELETE_NODE | "delete", "remove" | Delete the leaf node "vendor-id" |
| RENAME_NODE | "rename", "change name to" | Rename leaf "olt-id" to "ont-id" |
| CHANGE_VALUE | "change value", "set to" | If value > 9600, set to 9600 |
| ADD_NODE | "add", "insert" | Add leaf "pbit-mode" with default "all" |
| CONDITIONAL_UPDATE | "if", "when", "where" | If admin-status equals "down" |

### 2.1.2: Collect Input XML (Optional)

**Purpose:** Gather sample configuration before migration for better understanding.

**Input:** Sample XML configuration (optional, can be skipped)

### 2.1.3: Collect Output XML (Optional)

**Purpose:** Gather expected configuration after migration for verification.

**Input:** Expected XML configuration (optional, can be skipped)

### 2.1.4: Confirm Intent

**Purpose:** Display parsed intent summary and wait for user confirmation.

**Output:** Intent summary with classified type

**Next Step:** Proceed to [Step 3: Read Schema](#step-3-read-schema)

---

## Step 2.2: Mode 2 - YANG Input

Reference: [gui.md - Step 2.2 YANG Input](gui.md#step-22-yang-input)

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 2.2.1 | Search Changes | Run script to find YANG-related commits |
| 2.2.2 | Select Changeset | User selects changeset(s) from list or inputs manually |
| 2.2.3 | View Diff | Display YANG diff for selected changeset |
| 2.2.4 | Select YANG File | User selects YANG file(s) for XSLT generation |

### 2.2.1: Search Changes

**Purpose:** Find recent YANG-related commits from Mercurial.

**Action:** Run `scripts/find_yang_changes.py`

**Output:** Display up to 3 recent YANG-related commits in ChangeList format

### 2.2.2: Select Changeset

**Purpose:** User selects changeset(s) to view.

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, `3` | Select single changeset |
| `1,2`, `1,2,3` | Select multiple changesets (comma-separated) |
| `4` | Manually input changeset number |
| Direct input | Enter changeset number directly (e.g., `599970`) |
| `A` | Select ALL shown changesets |
| `Q` | Quit and return to main menu |

### 2.2.3: View Diff

**Purpose:** Display YANG diff for the selected changeset.

**Action:** Run `scripts/yang_diff.py` for selected changeset

**Output:** YANG diff content showing changes (deviate add, delete, replace)

**Changeset Information to Collect:**
| Field | Description |
|-------|-------------|
| Changeset number | Mercurial revision (e.g., `599970`) |
| Node hash | Full node identifier (e.g., `6af21798fe14`) |
| YANG file path | Full path in vobs |
| Diff content | Changes (deviate add, delete, replace) |

### 2.2.4: Select YANG File

**Purpose:** User selects YANG file(s) for XSLT generation.

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, ... | Select specific YANG file |
| `A` | Select ALL YANG files in changeset |
| `B` | Back to changeset list |
| `Q` | Quit |

**Next Step:** Proceed to [Step 3: Read Schema](#step-3-read-schema)

---

## Step 2.3: Mode 3 - Validation Application Change Input

Reference: [gui.md - Step 2.3 Validation Input](gui.md#step-23-validation-input)

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 2.3.1 | Search Changes | Run script to find validation app changes |
| 2.3.2 | Select Changeset | User selects changeset(s) from list or inputs manually |
| 2.3.3 | View Code Diff | Display code diff for selected changeset |
| 2.3.4 | Map to YANG | Map validation rules to YANG Domain |
| 2.3.5 | Select File | User selects file(s) for XSLT generation |

### 2.3.1: Search Changes

**Purpose:** Find recent validation app commits from Mercurial.

**Action:** Run `scripts/find_validation_app_changes.py`

**Output:** Display up to 3 recent validation app commits in ChangeList format

**Supported Validation Apps:**
| App | Description |
|-----|-------------|
| `switch_validator_app` | Switch validator application |
| `xpon_validator_app` | XPON validator application |
| `clock_validator_app` | Clock validator application |
| `switch_validator` | Switch validator (Configuration) |
| `xpon_validator` | XPON validator (Configuration) |

### 2.3.2: Select Changeset

**Purpose:** User selects changeset(s) to view.

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, `3` | Select single changeset |
| `1,2`, `1,2,3` | Select multiple changesets (comma-separated) |
| `4` | Manually input changeset number |
| Direct input | Enter changeset number directly (e.g., `535200`) |
| `A` | Select ALL shown changesets |
| `Q` | Quit and return to main menu |

### 2.3.3: View Code Diff

**Purpose:** Display code diff for the selected changeset.

**Action:** Run `scripts/validation_app_diff.py` for selected changeset

**Output:** C++ code diff showing changes

**Input Format (Single Changeset):**
```
SELECTED: <filepath>
CHANGESET: <revision>
NODE: <node_hash>
TYPE: <cpp_rule|json_config>
```

**Input Sources:**
| Source Type | File Pattern | Example |
|------------|--------------|---------|
| C++ Rule Files | `*.cpp` | `VsiMaxMacCountCheckRule.cpp` |
| JSON Config | `*.json` | `TranslatorStrategyCategory.json` |

### 2.3.4: Map to YANG

**Purpose:** Map validation rules to YANG Domain.

**Action:** Analyze code diff → TranslatorStrategyCategory.json → YANG Domain

**Reference:** [gui.md - Code Diff Mapping](gui.md#step-2a-code-diff-mapping)

### Translator Strategy → YANG Domain Mapping

Reference [Strategy.md](Strategy.md) for complete mapping rules.

| Translator Strategy | YANG Domain | Example YANG Paths |
|-------------------|-------------|-------------------|
| ForwarderStrategy | l2forwarding | /bbf-l2-fwd:forwarding/... |
| ForwardingDatabaseStrategy | l2forwarding | /bbf-l2-fwd:forwarding/forwarding-database |
| VlanSubInterfaceStrategy | l2forwarding | /bbf-l2-fwd:forwarding/vlan-sub-interfaces |
| QoSClassifierStrategy | qos | /bbf-qos-cls:classifiers/... |
| QoSPolicyStrategy | qos | /bbf-qos-pol:policies/... |
| QoSPoliceStrategy | qos | /bbf-qos-tm:tm-profiles/... |
| PonStrategy | pon | /bbf-pon-types:onus/... |
| ClockStrategy | clock | (domain-specific) |

### 2.3.5: Select File

**Purpose:** User selects file(s) for XSLT generation.

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, ... | Select specific file |
| `A` | Select ALL files |
| `B` | Back to changeset list |
| `Q` | Quit |

**Next Step:** Proceed to [Step 3: Read Schema](#step-3-read-schema)

---

## Step 2.4: Mode 4 - File Input

Reference: [gui.md - Step 2.4 File Input](gui.md#step-24-file-input)

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 2.4.1 | Receive File(s) | User provides file path(s) or pastes file content |
| 2.4.2 | Identify Type | Analyze file to determine type (C++ Rule or Deviation YANG) |
| 2.4.3 | Read Related YANG | Load related YANG schema files |
| 2.4.4 | Confirm Files | Display identified files and wait for confirmation |

### 2.4.1: Receive File(s)

**Purpose:** Receive file(s) from user via path or paste.

**Input Methods:**
| Method | Description | Example |
|--------|-------------|---------|
| File Path | Full or relative path to file | `vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp` |
| Paste | Direct paste of file content in chat | (Paste entire file content) |
| Multiple Files | Comma-separated paths | `file1.cpp, file2.yang` |

**Supported File Types:**
| File Type | Description | Example |
|-----------|-------------|---------|
| C++ Rule File | Validation rule class | `*CheckRule.cpp`, `*Validator.cpp` |
| Deviation YANG | Full deviation YANG file | `*-dev.yang` |
| IACM YANG | Full IACM YANG file | `bbf-qos-tm.yang` |

### 2.4.2: Identify Type

**Purpose:** Analyze the provided file(s) to determine the input type.

**Output:** Two possible subtypes:

#### 2.4.2.1: C++ Validation Rule (New Validation)

**When:** User provides a C++ class file representing a new validation rule.

**Analysis:**
1. Identify the rule class name (e.g., `VsiMaxMacCountCheckRule`)
2. Extract validation logic from the class
3. Determine the entity being validated (e.g., VSI, MAC count)
4. Map to YANG Domain via `TranslatorStrategyCategory.json`

**Output to Step 3:**
- C++ file content (full file)
- Identified validation rule class
- Target YANG Domain

#### 2.4.2.2: Deviation YANG (Full Logic)

**When:** User provides a deviation YANG file.

**Analysis:**
1. Parse the full deviation YANG file
2. Extract all deviation statements
3. Identify target paths and their modifications
4. Determine affected YANG modules

**Output to Step 3:**
- Full deviation YANG file content
- All deviation targets and changes
- Affected YANG modules

### 2.4.3: Read Related YANG

**Purpose:** Load related YANG schema files based on identified type.

**For C++ Rule:**
1. Search for YANG files matching the identified domain
2. Load IACM YANG files referenced by the rule
3. Load deviation YANG files for the domain

**For Deviation YANG:**
1. Identify target IACM YANG modules
2. Load the base IACM YANG files
3. Load any related deviation files

### 2.4.4: Confirm Files

**Purpose:** Display identified files and wait for user confirmation.

**Output Format:**
```
============================================================
  Identified Files
============================================================

Type: C++ Validation Rule (NEW)

File: vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp
Rule Class: VsiMaxMacCountCheckRule
Validation Logic: MAC count validation for VSI
YANG Domain: l2forwarding (mapped via TranslatorStrategyCategory.json)

Related YANG Files:
  [1] bbf-l2-forwarding.yang
  [2] nokia-bbf-l2-forwarding-l2forwarding-dev.yang

============================================================
```

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `Y` | Accept and continue |
| `E` | Edit/Add more files |
| `B` | Back to file input |
| `Q` | Quit |

**Next Step:** Proceed to [Step 3: Read YANG Schema](#step-3-read-schema)

---

## Step 3: Read YANG Schema

Reference: [gui.md - Schema Reading](gui.md#step-3-read-schema)

**Purpose:** Read YANG schema files based on the input from Step 2.

**Input Processing by Mode:**

| Mode | Step 2 Output | Schema Loading Strategy |
|------|---------------|------------------------|
| Mode 1 | Intent description | Search YANG files matching intent path |
| Mode 2 | YANG changeset diff | Load affected YANG files from diff |
| Mode 3 | C++ code diff | Load YANG files mapped from TranslatorStrategyCategory |
| Mode 4 | Whole file (C++/YANG) | Load related YANG files from file content |

**Action:** Load YANG files from the following locations:

| Type | Location |
|------|----------|
| IACM YANG Files | `vobs/dsl/yang/IACM/` |
| Deviation YANG Files | `vobs/dsl/yang/deviations/` |

**Output:** Schema context with module info, deviation targets, and related containers

**Next Step:** Proceed to [Step 4: Analyze Changes](#step-4-analyze-changes)

---

## Step 4: Analyze Changes

Reference [Strategy.md](Strategy.md) for:
- Intent classification rules
- YANG change classification rules
- Intent parsing patterns
- XSLT pattern selection logic

Reference: [gui.md - Analysis Interface](gui.md#step-4-analysis-interface)

**Input Processing by Mode:**

| Mode | Step 2 Output | Analysis Approach |
|------|---------------|-------------------|
| Mode 1 | Intent + Sample XML | Parse intent, classify intent type, select XSLT pattern |
| Mode 2 | YANG diff | Classify YANG changes (deviate add/delete/replace) |
| Mode 3 | C++ code diff | Extract validation logic, map to YANG, classify changes |
| Mode 4 | Whole file | Analyze full file logic, identify migration requirements |

**Output:** Analysis results with change classifications

**Next Step:** Proceed to [Step 5: Decision](#step-5-decision)

---

## Step 5: Decision

Reference [Strategy.md](Strategy.md) for:
- When XSLT is required
- When XSLT is NOT required
- Transformation type classification

Reference: [gui.md - Decision Interface](gui.md#step-5-decision-interface)

### Quick Reference - When XSLT is Required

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
| `deviate delete` constraint | **No** |

**Next Step:** Proceed to [Step 6: Generate XSLT](#step-6-generate-xslt) or show "No XSLT Required" message

---

## Step 6: Generate XSLT

Reference [Strategy.md](Strategy.md) for:
- XSLT template structure
- Common XSLT patterns
- Intent-specific patterns
- Framework integration

Reference: [gui.md - Generate XSLT](gui.md#step-6-generate-xslt)

**Output:** Generated XSLT migration script

**Next Step:** Proceed to [Step 7: User Feedback Loop](#step-7-user-feedback-loop)

---

## Step 7: User Feedback Loop

Reference: [gui.md - Feedback Loop Interface](gui.md#step-7-feedback-loop)

**Purpose:** Allow user to review and modify the generated XSLT.

**Process:**
1. Display the generated XSLT
2. Prompt for user feedback
3. Parse feedback and apply modifications
4. Repeat until satisfied or user saves

### Common Feedback Actions

| User Input | Action |
|------------|--------|
| "add namespace xxx" | Add xmlns declaration to stylesheet |
| "change path to yyy" | Modify match path in template |
| "add condition" | Add predicate to match expression |
| "remove this template" | Delete the specified template |
| "change target value" | Modify value in template |
| "S" or "save" | Proceed to save prompt |

**Next Step:** Proceed to [Step 8: Save XSLT to File](#step-8-save-xslt-to-file)

---

## Step 8: Save XSLT to File

Reference: [gui.md - Save Interface](gui.md#step-8-save-interface)

### File Naming Format

```
lsr{source}_to_lsr{target}_{domain}_{change_title}_{sequence}.xsl
```

Example: `lsr2603_to_lsr2606_qos_delete_pass_case_classifier_1.xsl`

Reference [Background.md](Background.md) for version mapping (26.3→2603, 26.6→2606).

### Domain Selection

Reference: [gui.md - Domain Selection](gui.md#domain-selection)

| Domain | Description |
|--------|-------------|
| qos | QoS policies, classifiers, policing |
| l2forwarding | Layer 2 forwarding, bridge |
| l2fwd | Layer 2 forwarding (short) |
| multicast | IGMP/MLD, multicast routing |
| pon | PON/ONT configurations |
| merged | Combined migration scripts |

### Board Integration (Post-Save)

Reference: [gui.md - Board Integration Interface](gui.md#step-8-board-integration)

After saving the XSLT file, prompt for board integration.

**Board Integration Logic:**
1. Scan merged directory for boards matching version
2. Display available boards for user selection
3. For each selected board:
   - Read merged xsl file
   - Check if new XSLT is included via `<xsl:include>`
   - Add if not included
4. Update migration.xml if needed

---

## Return Options

After displaying result (XSLT or reason):
- `[B]` - Back to previous view
- `[Q]` - Quit and return to main menu

---

## Validation Checklist

Before finalizing XSLT, verify:

- [ ] Root template matches `/` and applies templates
- [ ] All namespace declarations present
- [ ] Framework imports included (if using framework utilities)
- [ ] XPath expressions are valid
- [ ] Logic handles all cases (empty, missing, multiple)
- [ ] File naming follows convention
- [ ] Output path is correct
- [ ] Board integration completed (if applicable)

---

## Error Handling

### Missing Input XML
1. Generate XSLT based on intent pattern (reference Strategy.md)
2. Add comments explaining the logic
3. Suggest user validates with real data

### Ambiguous Intent
1. Ask clarifying questions
2. Provide examples matching the likely intent
3. Generate XSLT with comments for user to verify

### Complex Transformations
1. Break into smaller, composable XSLT
2. Create a merged XSLT that includes them all
3. Document the transformation flow

---

## Workspace Structure

Reference [Background.md](Background.md) for complete directory structure.

| Type | Location |
|------|----------|
| YANG schema | `vobs/dsl/yang/` |
| XSLT scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/` |
| Merged scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/merged/` |
| Domain scripts | `vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/<domain>/` |

---

## Tools

| Script | Purpose |
|--------|---------|
| `scripts/find_yang_changes.py` | Find YANG changes in hg commits |
| `scripts/yang_diff.py` | Display YANG diff for changeset |
| `scripts/find_validation_app_changes.py` | Find validation app changes |
| `scripts/validation_app_diff.py` | Display validation app diff |

---

## Related Documents

| Document | Purpose |
|----------|---------|
| [workflow.md](workflow.md) | This file - workflow and decision logic |
| [gui.md](gui.md) | UI templates and interface definitions |
| [Strategy.md](Strategy.md) | Transformation logic and XSLT patterns |
| [Background.md](Background.md) | Framework reference and version info |
