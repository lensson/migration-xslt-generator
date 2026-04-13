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

### 2.1.2: Collect Input XML (Optional)

**Called after:** Step 2.1.1 (Collect Intent)

**Interface:** Call `show_collect_input_xml()` from [interface.py](../scripts/interface.py)

For programmatic use:

```python
from interface import show_collect_input_xml
show_collect_input_xml()
```

The interface displays:

```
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

  Enter your input XML (or press Enter to skip, 'B' for Back, 'Q' to quit): _
```

**Decision Logic:**
| User Input | Result | Next Step |
|------------|--------|-----------|
| XML content provided | `has_input = True` | → 2.1.3: Collect Output XML |
| Empty (Enter pressed) | `has_input = False` | → 2.1.4: Confirm Intent |
| 'N' or 'n' | `has_input = False` | → 2.1.4: Confirm Intent |

### 2.1.3: Collect Output XML (Optional)

**Condition:** Only shown if user provided input XML in Step 2.1.2.

**Interface:** Call `show_collect_output_xml()` from [interface.py](../scripts/interface.py)

For programmatic use:

```python
from interface import show_collect_output_xml
show_collect_output_xml()
```

The interface displays:

```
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

  Enter your expected output XML (or press Enter to skip, 'B' for Back, 'Q' to quit): _
```

**Decision Logic:**
| User Input | Result | Next Step |
|------------|--------|-----------|
| XML content provided | `has_output = True` | → 2.1.4: Confirm Intent |
| Empty (Enter pressed) | `has_output = False` | → 2.1.4: Confirm Intent |
| 'N' or 'n' | `has_output = False` | → 2.1.4: Confirm Intent |

### 2.1.4: Confirm Intent

**Interface:** Call `show_confirm_intent()` from [interface.py](../scripts/interface.py)

For programmatic use:

```python
from interface import show_confirm_intent
show_confirm_intent(intent="your intent description here")
```

The interface displays:

```
================================================================================
                    Mode 1: Intent-Based Generation
================================================================================

  Step 2.1.4: Confirm Intent

  Your intent:
  [parsed intent description]

  Input XML provided: [Yes/No]
  Output XML provided: [Yes/No]

================================================================================

  Confirm and proceed (Y/N/E/B/Q): _
```

**User Options:**
| Option | Description |
|--------|-------------|
| Y | Proceed to Step 3 (Read Schema) |
| N | Return to Step 2.1.1 (re-enter intent) |
| E | Edit intent description |
| B | Back to previous step |
| Q | Quit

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

**Action:** Run `scripts/find_validation_app_changes.py`

**Selection Logic:**
- If user has commits → Show up to 3 of user's recent commits
- If user has no commits → Show up to 3 of all users' recent commits

```
=== Find Recent Validation App Changes for User: {username} ===

(Showing 3 commits from {'your recent commits' | 'recent commits'})

┌─────┬────────────┬──────────────────┬─────────────────────────────────────────────────────────┬─────────────────────────────────┐
│ #   │Changeset   │Date              │Description                                              │Validation App Files              │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 1   │ 698235     │ 2026-03-19 09:47 │ [BBN-353908]Adjust the rule to get the chip form cag...│ CSstBoardWorkModeStrategy.cpp    │
│     │            │                  │                                                          │ CSstDimensionIntermediateS...    │
│     │            │                  │                                                          │ CSwitchDebug.cpp                 │
│     │            │                  │                                                          │ ... +5 more files               │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 2   │ 697562     │ 2026-03-17 13:44 │ [BBN-352898]Adjust TranslatorStrategyCategory.json. ...│ TranslatorStrategyCategory.json  │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 3   │ 697552     │ 2026-03-17 10:27 │ [BBN-352898]Adjust TranslatorStrategyCategory.json. ...│ TranslatorStrategyCategory.json  │
└─────┴────────────┴──────────────────┴─────────────────────────────────────────────────────────┴─────────────────────────────────┘

Select option:
  1, 2, 3       - Select single or multiple (comma-separated) changesets
  4             - Input changeset(s) manually
  <changeset>   - Direct input (e.g., 518388)
  B             - Back to ChooseMode
  Q             - Quit and exit

Enter your choice: _
```

### 2.3.2: Select Changeset

Reference: [workflow.md - Step 2.3.2](workflow.md#step-232-select-changeset)

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, `3` | Select single changeset from the list |
| `1,2`, `1,2,3` | Select multiple changesets (comma-separated) |
| `4` | Manually input changeset number (will prompt for input) |
| Direct input | Enter changeset number directly (e.g., `698235`) |
| `A` | Select ALL shown changesets |
| `B` | Back to Choose Mode |
| `Q` | Quit and return to main menu |

### 2.3.3: View Code Diff

Reference: [workflow.md - Step 2.3.3](workflow.md#step-233-view-code-diff)

**IMPORTANT:** 必须使用 `scripts/validation_app_diff.py` 脚本获取代码 diff，禁止直接使用 `hg diff` 等命令。

**命令执行：**
```bash
cd /home/zhenac/fiber_code/sw
timeout 60 python .cursor/skills/migration-xslt-generator/scripts/validation_app_diff.py <changeset> 2>&1
```

**输出示例：**
```
============================================================
  Validation App Code Diff Viewer
============================================================

Changeset Input: 683087
Source: Direct input (not from ChangeList)

Changeset: 683087
Node:       1f571642b1328113987dcb3fe1d6b4d1f248afdd
Date:       Thu, 04 Dec 2025 17:38:27 +0800
Author:     feimal
Description: BBN-331546: queue weight check update due to hw limitation for LLLT-A

Modified Validation App Files (9):
------------------------------------------------------------

[1] TranslatorStrategyCategory.json
    Path: vobs/dsl/sw/y/build/apps/switch_validator_app/TranslatorStrategyCategory.json
    Type: Configuration (JSON)
    Changes: +9 / -0

------------------------------------------------------------
[diff content...]

[2] MixModeWeightCheckRule.cpp
    Path: vobs/dsl/sw/y/src/switch_validator/logic/src/validationRules/prepareEnd/qos/fiber/TM/MixModeWeightCheckRule.cpp
    Type: Validation Rule (C++)
    Changes: +169 / -0

------------------------------------------------------------
[diff content...]

============================================================
  Summary
============================================================

Changeset:    683087
Total Files:  9 files
  - C++ Rule Files: 5
  - JSON Configs:   4

Total Add:    +191 lines
Total Delete: -24 lines

============================================================
  Validation Rule Analysis
============================================================

Modified C++ Rules:
  [1] MixModeWeightCheckRule.cpp (NEW)
  [2] XponChannelPartitionStrategy.cpp
  ...

Modified JSON Configs:
  [1] TranslatorStrategyCategory.json
  [2] ValidationRuleCategory.json
  ...

============================================================

  Select Validation App File for XSLT Generation
============================================================

Please select an option:
  1 - Analyze TranslatorStrategyCategory.json
  2 - Analyze ValidationRuleCategory.json
  3 - Analyze MixModeWeightCheckRule.cpp
  ...
  A - Analyze ALL 9 files
  B - Back to changeset list
  Q - Quit

Enter your choice:
```

**文件过滤逻辑：**
- 只处理 **C++ 规则文件**（`.cpp` 文件）
- JSON 配置文件（如 `TranslatorStrategyCategory.json`、`ValidationRuleCategory.json` 等）**不是逻辑代码**，无需关注
- 核心关注新增或修改的 C++ 验证规则实现文件

### 2.3.4: Understand the Rule

Reference: [workflow.md - Step 2.3.4](workflow.md#step-234-understand-the-rule)

**Purpose:** 理解 C++ 规则的完整逻辑，找出与 YANG Schema 的关联。

**关联分析流程：**

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. DmspDataDef.hpp 中的 YANG 类型映射                                     │
├─────────────────────────────────────────────────────────────────────────┤
│ typedef Yang::ietfInterfaces::interfaces::interface::bbfQosTm::tmRoot:: │
│           childrenType::queues::lm_queue TmRootQueueList;               │
│   → 指向: /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../queues   │
│   → IACM YANG: bbf-qos-traffic-mngt.yang                               │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 2. switch_validator_subscription.yang 中的规则订阅                       │
├─────────────────────────────────────────────────────────────────────────┤
│ MixModeWeightCheckRule 出现在以下订阅中:                                  │
│   - /if:interfaces/if:interface (channel-partition-type)                │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../queues          │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../scheduler-node  │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../child-scheduler-nodes │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 3. 关联的 IACM YANG 文件                                                 │
├─────────────────────────────────────────────────────────────────────────┤
│ [1] bbf-qos-traffic-mngt.yang                                           │
│     路径: IACM/BBF/QOS/bbf-qos-traffic-mngt.yang                        │
│     相关节点:                                                            │
│       grouping scheduling-gen-attr {                                     │
│         leaf weight { type scheduling-weight; }  ← MAX_MIX_MODE_WEIGHT=215 │
│       }                                                                 │
│                                                                          │
│ [2] nokia-sdan-qos-enhanced-scheduling-extension.yang                   │
│     路径: IACM/NOKIA/QOS/nokia-sdan-qos-enhanced-scheduling-extension.yang │
│     相关节点:                                                            │
│       list prio-to-weight-profile {                                     │
│         leaf default-weight { ... }  ← 范围: 1-215                      │
│         list mapping-entry {                                           │
│           leaf weight { ... }  ← 范围: 1-215                             │
│         }                                                               │
│       }                                                                 │
└─────────────────────────────────────────────────────────────────────────┘
```

**Step 3 无需确认：** 理解完 Rule 后，直接进入 Step 4，不需要额外确认步骤。

### 2.3.5: Select Rule Files

Reference: [workflow.md - Step 2.3.5](workflow.md#step-235-select-file)

**输出示例：**
```
================================================================================
                              Step 2.3.5: Select Rule Files
================================================================================

  请选择要生成 XSLT 的规则文件：

  ┌─────┬───────────────────────────────────────────��─────────────────────┬──────────────┐
  │ #   │ Rule File                                                         │ Changes      │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 1   │ MixModeWeightCheckRule.cpp                                       │ +169 lines   │
  │     │ MixModeWeightCheckRule.hpp                                       │ +26 lines    │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 2   │ XponChannelPartitionStrategy.cpp                                 │ +118 / -3    │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 3   │ ValidationRuleInit.cpp                                           │ +2 lines     │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 4   │ TmRootSchedulerModeAndTc2QInfoContext.cpp                        │ +7 lines     │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 5   │ BPEthTmTC2QAndQCheck.cpp                                         │ +25 / -21    │
  ├─────┼─────────────────────────────────────────────────────────────────┼──────────────┤
  │ 6   │ CSstTc2QueueMappingCheckRules.cpp                                │ +21 lines    │
  └─────┴─────────────────────────────────────────────────────────────────┴──────────────┘

  Related YANG Files (auto-detected):
    - bbf-qos-traffic-mngt.yang (IACM/BBF/QOS/)
    - nokia-sdan-qos-enhanced-scheduling-extension.yang (IACM/NOKIA/QOS/)
    - bbf-qos-scheduler.yang (IACM/BBF/QOS/)

================================================================================

  请输入选择 (1-6, 逗号分隔多选, A=全部, Q=退出): _
```

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1` | 选择单个规则文件 |
| `1,2` | 选择多个规则文件（逗号分隔） |
| `A` | 选择所有 C++ 规则文件 |
| `B` | Back to changeset list |
| `Q` | Quit |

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

Source: [interface.py - show_file_input()](../scripts/interface.py)

### 2.4.1: Receive File(s)

For programmatic use, call:

```python
from interface import show_file_input
show_file_input()
```

The interface displays:

```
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

  Enter file path(s) or paste file content (comma-separated for multiple files): _
```

### 2.4.2: Identify Type

Reference: [interface.py - show_identify_type()](../scripts/interface.py)

For programmatic use, call:

```python
from interface import show_identify_type

# For C++ Rule
show_identify_type(
    file_type='cpp_rule',
    file_path='vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp',
    details={
        'rule_class': 'VsiMaxMacCountCheckRule',
        'validation_logic': 'MAC count validation for VSI',
        'yang_domain': 'l2forwarding'
    }
)

# For Deviation YANG
show_identify_type(
    file_type='deviation_yang',
    file_path='vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang',
    details={
        'target_module': 'bbf-qos-tm',
        'deviation_count': 3
    }
)
```

#### Type 1: C++ Validation Rule (New Validation)

```
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.2: Identified File Type

  Type: C++ Validation Rule (New Validation)

  File: vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp

  Details:
    Rule Class: VsiMaxMacCountCheckRule
    Validation Logic: MAC count validation for VSI
    YANG Domain: l2forwarding

================================================================================

  Confirm file type (Y/N/E/B/Q): _
```

#### Type 2: Deviation YANG (Full Logic)

```
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.2: Identified File Type

  Type: Deviation YANG (Full Logic)

  File: nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang

  Details:
    Target Module: bbf-qos-tm
    Deviation Count: 3

================================================================================

  Confirm file type (Y/N/E/B/Q): _
```

### 2.4.3: Read Related YANG

Reference: [workflow.md - Step 2.4.3](workflow.md#step-243-read-related-yang)

```
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.3: Reading Related YANG Schema

  Loading YANG files...

  Reading: vobs/dsl/yang/IACM/bbf-qos-tm.yang
  Reading: vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang

  [Loading schema files...]

  Schema loaded successfully.

================================================================================

  Options:
  [Y] Continue to analysis
  [V] View schema details
  [B] Back

  Enter your choice:
```

### 2.4.4: Confirm Files

Reference: [interface.py - show_confirm_files()](../scripts/interface.py)

For programmatic use, call:

```python
from interface import show_confirm_files

show_confirm_files(
    files=[
        'vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang'
    ],
    file_type='deviation_yang',
    related_yang=[
        'bbf-qos-tm.yang',
        'nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang'
    ]
)
```

```
================================================================================
|                    Mode 4: File-Based Generation
================================================================================

  Step 2.4.4: Confirm Files

  Type: Deviation YANG (Full Logic)

  Identified Files:
    [1] vobs/dsl/yang/deviations/qos-fiber/nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang

  Related YANG Files:
    [1] bbf-qos-tm.yang
    [2] nokia-bbf-qos-traffic-mngt-qos-fiber-dev.yang

================================================================================

  Confirm and proceed (Y/N/E/B/Q): _
```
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

## Step 7: User Feedback Loop

Reference: [workflow.md - Step 7](workflow.md#step-7-user-feedback-loop)

### 7.1: XSLT Review Interface

```
============================================================
  Step 7.1: Review Generated XSLT
============================================================

Changeset: [changeset号]
Issue: [issue号]
YANG File: [yang文件名]

Generated XSLT:
------------------------------------------------------------

<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:bbf-qos-tm="urn:bbf:yang:bbf-qos-traffic-mngt">

    <xsl:strip-space elements="*"/>
    <xsl:output method="xml" indent="yes"/>

    <!-- Default identity transform -->
    <xsl:template match="*">
        <xsl:copy>
            <xsl:copy-of select="@*"/>
            <xsl:apply-templates/>
        </xsl:copy>
    </xsl:template>

    <!-- Handle bac-entry max-queue-size -->
    <xsl:template match="bbf-qos-tm:bac-entry">
        <xsl:copy>
            <xsl:copy-of select="@*"/>
            <xsl:apply-templates select="node()"/>
        </xsl:copy>
    </xsl:template>

</xsl:stylesheet>

============================================================
  Feedback Options
============================================================

  [Enter]     - Accept XSLT, proceed to save
  [E]         - Edit/Modify XSLT (will prompt for modification details)
  [C]         - Comment & Return to Step 4 (Submit feedback, re-analyze)
  [Q]         - Quit and discard

Enter your choice:
>
```

### 7.2: Modification Interface

**Trigger:** User enters 'E' or provides modification instructions

```
============================================================
  Step 7.2: Modify XSLT
============================================================

Current XSLT:
[显示当前XSLT]

============================================================
  Please describe your modification:
============================================================

Examples:
  - "change namespace to xxx"
  - "add condition for node /path/to/node"
  - "set default value to 10000"
  - "remove this template"
  - "add xmlns for module xxx"

Enter modification: [等待用户输入]
```

### Modification Result Display

```
============================================================
  Modification Applied
============================================================

Change: [描述修改内容]
Status: Success / Failed

Updated XSLT:
------------------------------------------------------------

<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    ...>

    [显示修改后的XSLT]

</xsl:stylesheet>

============================================================

Press Enter to continue to review...
```

### Feedback Loop Continuation

After modification, return to Step 7.1 for re-review:

```
============================================================
  Step 7.1: Review Generated XSLT (Updated)
============================================================

Changeset: [changeset号]
Issue: [issue号]

Modified XSLT:
------------------------------------------------------------

[显示更新后的XSLT]

============================================================
  Feedback Options
============================================================

  [Enter]     - Accept XSLT, proceed to save
  [E]         - Edit/Modify XSLT (will prompt for modification details)
  [C]         - Comment & Return to Step 4 (Submit feedback, re-analyze)
  [Q]         - Quit and discard

Enter your choice:
>
```

### 7.3: Comment & Return to Step 4 Interface

**Trigger:** User enters 'C' when not satisfied with current XSLT

```
============================================================
  Step 7.3: Submit Comment & Return to Step 4
============================================================

Current XSLT:
[显示当前XSLT]

============================================================
  Describe Your Feedback
============================================================

Please describe what needs to be changed or improved:

Examples:
  - "The namespace should be bbf-qos-tm instead of xxx"
  - "Need to handle the case when admin-status is down"
  - "This template should also match /interface/channel"
  - "The xpath expression is incorrect for this node"
  - "Missing condition for optional nodes"

Enter your comment: [等待用户输入]
```

**After Comment Submitted:**

```
============================================================
  Comment Submitted
============================================================

Comment: [用户输入的反馈内容]

Status: Saved

Your feedback will be used to re-analyze the changes
and generate a better XSLT in the next iteration.

Press Enter to return to Step 4 (Analyze Changes)...
```

**Flow After Comment:**

```
┌─────────────────────────────────────────────────────────────────────┐
│  Step 7.3: Submit Comment                                          │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Return to Step 4: Analyze Changes                                   │
│  - Re-analyze the input with user feedback                          │
│  - Consider the comment in next XSLT generation                     │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                         Step 4 → Step 5 → Step 6 → Step 7.1
                         (重新生成 XSLT，用户可以继续反馈)
```

---

## Step 8: Save Interface

Reference: [workflow.md - Step 8](workflow.md#step-8-save-xslt-to-file)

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

## Step 9: Board Integration

Reference: [workflow.md - Step 9](workflow.md#step-9-board-integration-post-save)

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
