# GUI.md - UI Templates and Interface Definitions

This document contains all UI templates and interface definitions for the XSLT migration tool.

Reference: [workflow.md](workflow.md) for workflow and decision logic.

---

## File Responsibilities

| File | Purpose |
|------|---------|
| **workflow.md** | Complete workflow steps, decision logic, process flow |
| **gui.md** | All UI templates and interface definitions (documentation) |
| **interface.py** | Python interface functions for programmatic use |
| **Strategy.md** | Transformation logic, classification rules, XSLT patterns |
| **Background.md** | XSLT framework, version info, domain mapping, reference data |

---

## Step 1: Choose Mode

Reference: [workflow.md - Step 1](workflow.md#step-1-choose-mode)

Source: [interface.py - show_choose_mode()](../scripts/interface.py)

### Main Mode Selection Interface

For programmatic use, call:

```python
from interface import show_choose_mode
show_choose_mode()
```

The interface displays:

```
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

  Enter your choice (1/2/3/4) or [Q] to quit: _
```

### Mode Selection - Text Version

```
============================================================
  XSLT Migration - Choose Mode
============================================================

Please choose a mode:

  [1] Mode 1: Intent-Based Generation
      Use when you know exactly what changes you want to make.

  [2] Mode 2: YANG Change-Based Generation
      Use when YANG files have been modified.

  [3] Mode 3: Validation Application Change-Based Generation
      Use when C++ validation rules have been modified.

  [4] Mode 4: File-Based Generation
      Use when you have C++ files or YANG files to provide directly.

Enter your choice (1/2/3/4) or 'Q' to quit:
```

---

## Step 2: Input Collection Interfaces

Reference: [workflow.md - Step 2](workflow.md#step-2-input-collection)

---

## Step 2.1: Mode 1 - Intent Input

Reference: [workflow.md - Step 2.1](workflow.md#step-21-mode-1---intent-input)

Source: [interface.py - show_collect_intent()](../scripts/interface.py)

### 2.1.1: Collect Intent

For programmatic use, call:

```python
from interface import show_collect_intent
show_collect_intent()
```

The interface displays:

```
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

  Enter your intent description (or 'B' for Back, 'Q' to quit): _
```

### 2.1.2: Confirm Intent

Reference: [interface.py - show_confirm_intent()](../scripts/interface.py)

### 2.1.2: Collect Input XML (Optional)

```
============================================================
  XSLT Migration - Input XML (Optional)
============================================================

Step 2: Provide sample input XML (Optional)
-------------------------------------------
If you have a sample configuration before migration, paste it here.

This helps me understand the exact structure and generate more accurate XSLT.

To skip, press Enter without entering content.
```

### 2.1.3: Collect Output XML (Optional)

```
============================================================
  XSLT Migration - Output XML (Optional)
============================================================

Step 3: Provide expected output XML (Optional)
----------------------------------------------
If you know what the configuration should look like after migration,
paste it here.
```

### 2.1.4: Confirm Intent

```
============================================================
  Intent Summary
============================================================

Mode: Intent-Based Generation

Intent: [parsed intent description]
Intent Type: [classified type]

Optional Input XML: [provided / not provided]
Optional Output XML: [provided / not provided]

Proceed with XSLT generation?
  [Y] Yes - Generate XSLT
  [E] Edit intent
  [B] Back to input

Enter your choice:
```

---

## Step 2.2: Mode 2 - YANG Input

Reference: [workflow.md - Step 2.2](workflow.md#step-22-mode-2---yang-input)

### 2.2.1: Search Changes

```
============================================================
  YANG Change-Based Generation
============================================================

Searching for YANG changes...

Running: scripts/find_yang_changes.py

[Searching Mercurial for recent YANG-related commits...]

============================================================
  Found Changesets
============================================================

[1] Changeset: 599970
    Node: 6af21798fe14
    Files: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang
    Description: Add max-queue-size deviation

[2] Changeset: 598765
    Node: 3fa52b8c1d27
    Files: vobs/dsl/yang/IACM/bbf-qos-tm.yang
    Description: Update BAC profile types

[3] Changeset: 597432
    Node: 9bc74e2f5a83
    Files: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-classifiers-qos-fiber-dev.yang
    Description: Add classifier deviation

============================================================
  Select Changesets
============================================================

Options:
  [1], [2], [3] - Select single changeset
  [1,2], [1,2,3] - Select multiple changesets
  [A] - Select all changesets
  [Q] - Quit

Enter your choice:
```

### 2.2.3: View Diff

Reference: [workflow.md - Step 2.2.3](workflow.md#step-2223-view-diff)

```
============================================================
  YANG Diff Viewer
============================================================

Changeset: 599970
Node: 6af21798fe14
File: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang

--------------------------------------------------------
  Diff Content
--------------------------------------------------------

+deviation bbf-qos-tm:bac-entry/max-queue-size {
+    deviate add {
+        default "9600";
+    }
+}

--------------------------------------------------------

Changes:
  [1] Deviate add with default value

Analysis:
  - Target: /bac-entry/max-queue-size
  - Action: Add with default "9600"
  - XSLT Required: Yes

============================================================

Options:
  [Y] Accept and generate XSLT
  [V] View full file
  [B] Back to changeset list
  [Q] Quit

Enter your choice:
```

### 2.2.4: Select YANG File

Reference: [workflow.md - Step 2.2.4](workflow.md#step-2224-select-yang-file)

```
============================================================
  Select YANG File
============================================================

Changeset: 599970
Modified YANG Files: 2

[1] nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang
[2] nokia-bbf-qos-classifiers-qos-fiber-dev.yang

Options:
  [1], [2] - Select specific YANG file
  [A] - Select ALL YANG files
  [B] - Back to changeset list
  [Q] - Quit

Enter your choice:
```

---

## Step 2.3: Mode 3 - Validation Application Change Input

Reference: [workflow.md - Step 2.3](workflow.md#step-23-mode-3---validation-input)

### 2.3.1: Search Changes

Reference: [workflow.md - Step 2.3.1](workflow.md#step-231-search-changes)

```
============================================================
  Validation Application Change-Based Generation
============================================================

Searching for validation rule changes...

Running: scripts/find_validation_app_changes.py

============================================================
  Found Changesets
============================================================

[1] Changeset: 535200
    App: switch_validator_app
    Files: validation/rules/VsiMaxMacCountCheckRule.cpp
    Description: Add MAC count validation for VSI

[2] Changeset: 534100
    App: switch_validator_app
    Files: validation/rules/TranslatorStrategyCategory.json
    Description: Update strategy mappings

[3] Changeset: 532980
    App: xpon_validator_app
    Files: validation/rules/XponPortCheckRule.cpp
    Description: Add PON port validation

============================================================
  Select Changesets
============================================================

Options:
  [1], [2], [3] - Select single changeset
  [1,2], [1,2,3] - Select multiple changesets
  [4] - Manual input changeset number
  [A] - Select all changesets
  [Q] - Quit

Enter your choice:
```

### 2.3.2: Select Changeset

Reference: [workflow.md - Step 2.3.2](workflow.md#step-232-select-changeset)

Same interface as 2.3.1 above.

### 2.3.3: View Code Diff

Reference: [workflow.md - Step 2.3.3](workflow.md#step-233-view-code-diff)

```
============================================================
  Validation Application Change Code Diff
============================================================

Changeset: 535200
Node: abc123def456
App: switch_validator_app
Files: VsiMaxMacCountCheckRule.cpp

--------------------------------------------------------
  Code Diff
--------------------------------------------------------

@@ -45,6 +45,12 @@ class VsiMaxMacCountCheckRule {
+    void validate(const VsiConfig& config) override {
+        auto macCount = config.getMacCount();
+        if (macCount > MAX_MAC_COUNT) {
+            throw ValidationException("MAC count exceeds limit");
+        }
+    }
+}

--------------------------------------------------------

Detected Changes:
  - Added new validation rule: VsiMaxMacCountCheckRule
  - Validates MAC count against maximum

Mapping Analysis:
  - Strategy: ForwarderStrategy
  - YANG Domain: l2forwarding
  - Target Path: /bbf-l2-fwd:forwarding/forwarding-database

============================================================

Options:
  [Y] Accept mapping and continue
  [E] Edit mapping
  [B] Back to changeset list
  [Q] Quit

Enter your choice:
```

### 2.3.4: Map to YANG

Reference: [workflow.md - Step 2.3.4](workflow.md#step-234-map-to-yang)

```
============================================================
  Code Diff to YANG Schema Mapping
============================================================

Input Files:
  [1] VsiMaxMacCountCheckRule.cpp
  [2] TranslatorStrategyCategory.json

Mapping Results:

[1] VsiMaxMacCountCheckRule.cpp
    -> Translator Strategy: ForwarderStrategy
    -> YANG Domain: l2forwarding
    -> Related YANG Files:
       - vobs/dsl/yang/IACM/BBF/L2FWD/bbf-l2-forwarding.yang
       - vobs/dsl/yang/deviations/l2forwarding/...-dev.yang

[2] TranslatorStrategyCategory.json
    -> Modified Strategy Mappings:
       - VsiMaxMacCountCheckRule -> ForwarderStrategy (new)
    -> Affected YANG Domains: l2forwarding

============================================================

Detected YANG Files to Process:
  [1] bbf-l2-forwarding.yang
  [2] nokia-bbf-l2-forwarding-l2forwarding-dev.yang

============================================================

Options:
  [Y] Accept and continue
  [E] Edit mapping
  [B] Back

Enter your choice:
```

### 2.3.5: Select File

Reference: [workflow.md - Step 2.3.5](workflow.md#step-235-select-file)

```
============================================================
  Select File
============================================================

Changeset: 535200
Modified Files: 2

[1] VsiMaxMacCountCheckRule.cpp (C++ Rule)
[2] TranslatorStrategyCategory.json (JSON Config)

Options:
  [1], [2] - Select specific file
  [A] - Select ALL files
  [B] - Back to changeset list
  [Q] - Quit

Enter your choice:
```

```
--------------------------------------------------------
  Reading YANG Schema
--------------------------------------------------------

Reading: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang
Reading: vobs/dsl/yang/IACM/bbf-qos-tm.yang
Reading: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-classifiers-qos-fiber-dev.yang

[Loading schema files...]

Schema loaded successfully.

Schema Context:
- Module: bbf-qos-tm (IACM)
- Deviation target: /tm-profiles/bac-entry/max-queue-size
- Related containers: tm-profiles, bac-entry, max-queue-size

============================================================

Options:
  [Y] Continue to analysis
  [V] View schema details
  [B] Back

Enter your choice:
```

---

## Step 2.4: Mode 4 - File Input

Reference: [workflow.md - Step 2.4](workflow.md#step-24-mode-4---file-input)

### 2.4.1: Receive File(s)

```
============================================================
  File-Based Generation
============================================================

Step 1: Provide your file(s)
----------------------------------
You can provide files in two ways:

1. File Path: Enter the full or relative path to the file
   Example: vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp

2. Paste Content: Paste the file content directly in chat

Supported file types:
  - C++ Rule Files: *CheckRule.cpp, *Validator.cpp
  - Deviation YANG: *-dev.yang
  - IACM YANG: bbf-*.yang

Multiple files: Separate paths with comma

Enter file path(s) or paste content:
>
```

### 2.4.2: Identify Type

#### Type 1: C++ Validation Rule (New Validation)

```
============================================================
  Identified: C++ Validation Rule
============================================================

File: VsiMaxMacCountCheckRule.cpp
Rule Class: VsiMaxMacCountCheckRule
File Type: C++ Validation Rule (NEW)

Extracted Information:
  - Validation Type: MAC count validation
  - Target Entity: VSI (Virtual Switching Instance)
  - Validation Logic: Check MAC count against maximum limit

YANG Domain Mapping:
  - Strategy: ForwarderStrategy
  - Domain: l2forwarding
  - Target Path: /bbf-l2-fwd:forwarding/forwarding-database

Related YANG Files to Load:
  [1] bbf-l2-forwarding.yang
  [2] nokia-bbf-l2-forwarding-l2forwarding-dev.yang

============================================================

Options:
  [Y] Accept and continue
  [E] Edit/Add more files
  [B] Back to file input
  [Q] Quit

Enter your choice:
```

#### Type 2: Deviation YANG (Full Logic)

```
============================================================
  Identified: Deviation YANG File
============================================================

File: nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang
File Type: Deviation YANG (Full File)

Deviations Found:
  [1] deviation bbf-qos-tm:bac-entry/max-queue-size
        - Action: deviate add default "9600"
  [2] deviation bbf-qos-tm:bac-entry/priority
        - Action: deviate add must ". >= 0"
  [3] deviation bbf-qos-tm:tm-profiles
        - Action: deviate not-supported

Affected YANG Modules:
  [1] bbf-qos-tm (IACM)

Related YANG Files to Load:
  [1] bbf-qos-tm.yang (IACM)
  [2] nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang (this file)

============================================================

Options:
  [Y] Accept and continue
  [E] Edit/Add more files
  [B] Back to file input
  [Q] Quit

Enter your choice:
```

### 2.4.3: Read Related YANG

```
============================================================
  Reading Related YANG Schema
============================================================

Loading YANG files...

Reading: vobs/dsl/yang/IACM/bbf-l2-forwarding.yang
Reading: vobs/dsl/yang/deviations/l2forwarding/nokia-bbf-l2-forwarding-l2forwarding-dev.yang

[Loading schema files...]

Schema loaded successfully.

Schema Context:
- Module: bbf-l2-forwarding (IACM)
- Target Paths: /forwarding/forwarding-database/...
- Namespace: bbf-l2-fwd

============================================================

Options:
  [Y] Continue to analysis
  [V] View schema details
  [B] Back

Enter your choice:
```

### 2.4.4: Confirm Files

```
============================================================
  Identified Files Summary
============================================================

Type: C++ Validation Rule (NEW VALIDATION)

Provided Files:
  - VsiMaxMacCountCheckRule.cpp

Identified Rule: VsiMaxMacCountCheckRule
  - MAC count validation for VSI
  - Mapped to YANG Domain: l2forwarding

Related YANG Files:
  [1] bbf-l2-forwarding.yang
  [2] nokia-bbf-l2-forwarding-l2forwarding-dev.yang

Changes to Generate:
  [1] New validation rule for MAC count check
      - Requires: Add configuration validation for existing VSI entries
      - Pattern: ADD_VALIDATION_RULE

============================================================

Options:
  [Y] Accept and continue to Step 3
  [E] Edit/Add more files
  [B] Back to file input
  [Q] Quit

Enter your choice:
```

---

## Step 3: Analysis Interface

Reference: [workflow.md - Step 3](workflow.md#step-3-analyze-changes)

```
============================================================
  Change Analysis
============================================================

Analyzing changes...

Input Type: YANG Diff
Source: Mode 2 - YANG Change-Based Generation

--------------------------------------------------------
  Analysis Results
--------------------------------------------------------

Changes Detected:
  [1] deviate add with default value
      - Target: /tm-profiles/bac-entry/max-queue-size
      - Change: Add default "9600"
      - Classification: ADD_DEFAULT_VALUE

  [2] deviate add with must constraint
      - Target: /tm-profiles/bac-entry
      - Change: Add must constraint ". >= 0"
      - Classification: ADD_CONSTRAINT

--------------------------------------------------------
  Intent Type Classification
--------------------------------------------------------

Primary Intent: ADD_NODE
  - Adding new leaf with default value
  - Pattern: "deviate add with default"

Secondary Intent: CONDITIONAL_UPDATE
  - May need to update existing values that don't satisfy constraint

============================================================

Options:
  [Y] Continue to decision
  [D] View detailed analysis
  [B] Back

Enter your choice:
```

---

## Step 4: Decision Interface

Reference: [workflow.md - Step 4](workflow.md#step-4-decision-matrix)

```
============================================================
  Decision Matrix
============================================================

XSLT Generation Required: YES

--------------------------------------------------------
  Decision Summary
--------------------------------------------------------

| YANG Change                    | XSLT Required | Reason      |
|--------------------------------|---------------|-------------|
| deviate add with default       | YES           | Add values  |
| deviate add with must          | YES           | Update to   |
|                                |               | satisfy     |
|                                |               | constraint  |

--------------------------------------------------------
  Transformation Type
--------------------------------------------------------

Primary Type: ADD_DEFAULT_VALUE
  - Add missing leaf nodes with default values
  - Update existing values that don't satisfy constraints

XSLT Template Category: Value Update Pattern

============================================================

Options:
  [Y] Generate XSLT
  [D] View decision details
  [B] Back to analysis

Enter your choice:
```

### No XSLT Required Decision

```
============================================================
  Decision Matrix
============================================================

XSLT Generation Required: NO

--------------------------------------------------------
  Decision Summary
--------------------------------------------------------

| YANG Change                    | XSLT Required | Reason      |
|--------------------------------|---------------|-------------|
| revision only change           | NO            | No data     |
|                                |               | migration   |
| deviate add optional leaf      | NO            | No action   |
|                                |               | needed      |

--------------------------------------------------------

Reason: No configuration data migration needed.
The YANG changes only affect schema metadata (revision dates)
and do not require transformation of existing configuration data.

============================================================

Options:
  [B] Back to mode selection
  [Q] Quit

Enter your choice:
```

---

## Step 5: Generate XSLT

Reference: [workflow.md - Step 5](workflow.md#step-5-generate-xslt)

```
============================================================
  Generating XSLT
============================================================

Target: /tm-profiles/bac-entry/max-queue-size
Transformation: Add default value "9600"

[Generating XSLT template...]

XSLT Generated Successfully.

============================================================
```

---

## Step 6: User Feedback Loop

Reference: [workflow.md - Step 6](workflow.md#step-6-user-feedback-loop)

### Generated XSLT Display

```
============================================================
  Generated XSLT
============================================================

<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:bbf-qos-tm="urn:bbf:yang:bbf-qos-tm">

    <xsl:strip-space elements="*"/>
    <xsl:output method="xml" indent="yes"/>

    <!-- Default identity transform -->
    <xsl:template match="*">
        <xsl:copy>
            <xsl:copy-of select="@*"/>
            <xsl:apply-templates/>
        </xsl:copy>
    </xsl:template>

    <!-- Add default max-queue-size if missing -->
    <xsl:template match="bbf-qos-tm:bac-entry[not(bbf-qos-tm:max-queue-size)]">
        <xsl:copy>
            <xsl:copy-of select="@*"/>
            <xsl:element name="bbf-qos-tm:max-queue-size">9600</xsl:element>
            <xsl:apply-templates select="node()"/>
        </xsl:copy>
    </xsl:template>

</xsl:stylesheet>

============================================================
  Feedback
============================================================

Please review the generated XSLT above.

Options:
  - Enter modification instructions
    (e.g., "add namespace", "change path", "add condition")
  - Enter 'S' or 'save' if satisfied with the generated XSLT

Enter your feedback:
>
```

### Feedback Confirmation

```
============================================================
  Feedback Processed
============================================================

Modifications applied:
  - Added namespace declaration for bbf-qos-tm

Updated XSLT:

<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:bbf-qos-tm="urn:bbf:yang:bbf-qos-tm"
    xmlns:ext="http://example.com/xslt-utils">

    <!-- ... updated content ... -->

</xsl:stylesheet>

============================================================

Options:
  [S] Save - Accept and save to file
  [M] Modify - Enter more feedback
  [Q] Quit without saving

Enter your choice:
```

---

## Step 7: Save Interface

Reference: [workflow.md - Step 7](workflow.md#step-7-save-xslt-to-file)

### Save Prompt

```
============================================================
  Save XSLT File
============================================================

Suggested file location:
  Path: vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/qos/
  File: lsr2603_to_lsr2606_qos_update_bac_max_queue_size_1.xsl

Detected domain: qos
  Reason: Namespace match with bbf-qos-tm

Version mapping reference:
  26.3 → 2603, 26.6 → 2606, 26.9 → 2609, 26.12 → 2612

Do you want to save this XSLT file?

Options:
  [Y] Yes - Save to suggested location
  [V x y] Version - Specify versions (x=source, y=target, e.g., V 2603 2606)
  [N] No - Return without saving
  [C] Custom - Specify custom path/filename
  [D] Domain - Change domain (show available domains)

Enter your choice:
```

### Domain Selection

```
============================================================
  Select Domain
============================================================

Available domains:
  [1] qos        - QoS policies, classifiers, policing
  [2] l2fwd      - Layer 2 forwarding, bridge
  [3] multicast  - IGMP/MLD, multicast routing
  [4] pon        - PON/ONT configurations
  [5] cfm        - Connectivity Fault Management
  [6] erps       - ERPS ring protection
  [7] ipfix      - IPFIX cache configurations
  [8] remove     - Remove unsupported nodes
  [9] merged     - Combined migration scripts
  [10] default   - Default migration scripts

Enter your choice (1-10) or 'b' to go back:
```

### Save Confirmation

```
============================================================
  Save Confirmation
============================================================

File: lsr2603_to_lsr2606_qos_update_bac_max_queue_size_1.xsl
Path: vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/qos/

Save this file?
  [Y] Yes - Save file
  [N] No - Cancel

Enter your choice:
```

### Save Success

```
============================================================
  File Saved Successfully
============================================================

File: lsr2603_to_lsr2606_qos_update_bac_max_queue_size_1.xsl
Path: vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/qos/

Options:
  [B] Integrate with board
  [S] Save another XSLT
  [Q] Return to main menu

Enter your choice:
```

---

## Step 8: Board Integration

Reference: [workflow.md - Step 8](workflow.md#step-8-board-integration-post-save)

### Board Integration Prompt

```
============================================================
  Board Integration
============================================================

XSLT file saved successfully:
  Path: vobs/dsl/sw/y/build/apps/dmsupgrader_app/xsl/qos/
  File: lsr2603_to_lsr2606_qos_update_bac_max_queue_size_1.xsl

Version: 26.3 → 26.6

Would you like to integrate this XSLT into board-level merged files?

Available boards for lsr2603_to_lsr2606:
  [1] cfnt-b      [2] lllt-a      [3] cfnt-d      [4] cfxr-k
  [5] lmnt-a      [6] lmnt-b      [7] lmnt-c      [8] lmnt-d
  [9] lant-a      [10] lant-z     [11] all        [12] n

Options:
  - Enter board numbers (e.g., 1,2,3 or 1-5)
  - Enter 'all' to add to all boards
  - Enter 'n' to skip board integration

Enter your choice:
```

### Board Integration Results

```
============================================================
  Board Integration Results
============================================================

Processing: lsr2603_to_lsr2606_qos_update_bac_max_queue_size_1.xsl

[1] cfnt-b
    - Merged file: lsr2603_to_lsr2606_migration_cfnt-b.xsl
    - Status: Updated (added include)
    - migration.xml: Already has merged entry

[2] lllt-a
    - Merged file: lsr2603_to_lsr2606_migration_lllt-a.xsl
    - Status: Updated (added include)
    - migration.xml: Already has merged entry

[3] cfnt-d
    - Merged file: lsr2603_to_lsr2606_migration_cfnt-d.xsl
    - Status: Already includes this XSLT
    - migration.xml: Already has merged entry

============================================================

Board integration completed.

Options:
  [S] Start new XSLT generation
  [Q] Return to main menu

Enter your choice:
```

---

## Return Options

After displaying result (XSLT or reason):

```
Options:
  [B] Back to previous view
  [Q] Quit and return to main menu
```

---

## Common Interface Elements

### Loading Indicator

```
[Loading... Please wait]
```

### Error Message

```
============================================================
  Error
============================================================

[Error description]

Options:
  [R] Retry
  [B] Back
  [Q] Quit

Enter your choice:
```

### Confirmation Prompt

```
============================================================
  Confirmation
============================================================

[Question or statement]

  [Y] Yes
  [N] No

Enter your choice:
```

---

## Related Documents

| Document | Purpose |
|----------|---------|
| [workflow.md](workflow.md) | Workflow and decision logic |
| [Strategy.md](Strategy.md) | Transformation logic and XSLT patterns |
| [Background.md](Background.md) | Framework reference and version info |
