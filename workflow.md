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
|  Step 2: Input Collection (Mode-Specific)                        |
|  ┌───────────────────────────────────────────────────────────┐    |
|  │ Mode 1: 2.1.1→2.1.2→2.1.3→2.1.4 (Intent/Input/Output)     │    |
|  │ Mode 2: 2.2.1→2.2.2→2.2.3→2.2.4 (Search/Select/Diff/File)│    |
|  │ Mode 3: 2.3.1→2.3.2→2.3.3→2.3.4→2.3.5 (Changes/Rule/Map)│    |
|  │ Mode 4: 2.4.1→2.4.2→2.4.3→2.4.4 (Receive/Identify/Read) │    |
|  └───────────────────────────────────────────────────────────┘    |
+-------------------------------------------------------------------+
         │               │               │               │
         ▼               ▼               ▼               ▼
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
  └───────────┘    └─────┬─────┘    └─────┬─────┘    └─────┬─────┘
                         │               │               │
                         │ Skip if       │ Skip if       │
                         │ Enter (no XML)│ Enter (no XML)│
                         │               │ or both       │
                         │               │ provided      │
                         └───────┬───────┘               │
                                 │                         │
                    ┌────────────┴────────────┐           │
                    │   Step 2.1.2 Logic      │           │
                    ├─────────────────────────┤           │
                    │ • User enters XML       │           │
                    │   → has_input = True    │           │
                    │   → Go to 2.1.3         │           │
                    │ • User presses Enter    │           │
                    │   → has_input = False    │           │
                    │   → Go to 2.1.4         │           │
                    └─────────────────────────┘           │
                                                         │
                    ┌─────────────────────────────────────┴────────┐
                    │   Step 2.1.3 Logic (only if has_input=True)   │
                    ├─────────────────────────────────────────────────┤
                    │ • User enters XML          → Go to 2.1.4     │
                    │ • User presses Enter (N)  → Go to 2.1.4     │
                    │ • User provides both in one batch → 2.1.4   │
                    └─────────────────────────────────────────────────┘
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

**Interface:** Call `show_collect_input_xml()` from [interface.py](../scripts/interface.py)

**Input:** Sample XML configuration (optional, can be skipped)

**Decision Logic:**
|| User Action | Result | Next Step |
||-------------|--------|-----------|
|| User pastes/inputs XML | `has_input = True` | → Step 2.1.3 |
|| User presses Enter (empty) | `has_input = False` | → Step 2.1.4 |
|| User enters 'N' | `has_input = False` | → Step 2.1.4 |

### 2.1.3: Collect Output XML (Optional)

**Purpose:** Gather expected configuration after migration for verification.

**Condition:** Only shown if user provided input XML in Step 2.1.2.

**Interface:** Call `show_collect_output_xml()` from [interface.py](../scripts/interface.py)

**Input:** Expected XML configuration (optional, can be skipped)

**Decision Logic:**
|| User Action | Result | Next Step |
||-------------|--------|-----------|
|| User pastes/inputs XML | `has_output = True` | → Step 2.1.4 |
|| User presses Enter (empty) | `has_output = False` | → Step 2.1.4 |

**Note:** If user provides both input and output in Step 2.1.2 (using a special delimiter or format), skip this step entirely.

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

**Output:** Display up to 3 recent validation app commits in table format with options

**Table Format (Placeholder):**

```
┌─────┬────────────┬──────────────────┬─────────────────────────────────────────────────────────┬─────────────────────────────────┐
│ #   │Changeset   │Date              │Description                                              │Validation App Files              │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 1   │ {rev}      │ {date}           │ {desc} ({user_marker})                                 │ {file1}                          │
│     │            │                  │                                                         │ {file2}                          │
│     │            │                  │                                                         │ {file3}                          │
│     │            │                  │                                                         │ ... +{count-3} more files        │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 2   │ {rev}      │ {date}           │ {desc} ({author})                                      │ {file1}                          │
├─────┼────────────┼──────────────────┼─────────────────────────────────────────────────────────┼─────────────────────────────────┤
│ 3   │ {rev}      │ {date}           │ {desc} ({author})                                      │ {file1}                          │
└─────┴────────────┴──────────────────┴─────────────────────────────────────────────────────────┴─────────────────────────────────┘
```

**Selection Logic:**
- If user has commits → Show up to 3 of user's recent commits
- If user has no commits → Show up to 3 of all users' recent commits

**Display Source Message:**
- With user commits: `(Showing 3 commits from your recent commits)`
- Without user commits: `(Showing 3 commits from recent commits)`

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1`, `2`, `3` | Select single changeset from the list |
| `1,2`, `1,2,3` | Select multiple changesets (comma-separated) |
| `4` | Manually input changeset number (next step will prompt for input) |
| Direct input | Enter changeset number directly (e.g., `535200`) |
| `A` | Select ALL shown changesets |
| `B` | Back to Choose Mode |
| `Q` | Quit and return to main menu |

**Supported Validation Apps:**
| App | Description |
|-----|-------------|
| `switch_validator_app` | Switch validator application |
| `xpon_validator_app` | XPON validator application |
| `clock_validator_app` | Clock validator application |
| `switch_validator` | Switch validator (Configuration) |
| `xpon_validator` | XPON validator (Configuration) |

**Next Step:** Proceed to [Step 2.3.2: Select Changeset](#step-232-select-changeset) |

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

**IMPORTANT:** 必须使用 `scripts/validation_app_diff.py` 脚本获取代码 diff，禁止直接使用 `hg diff` 等命令。

**Action:** Run `scripts/validation_app_diff.py` for selected changeset

```
cd /home/zhenac/fiber_code/sw
timeout 60 python .cursor/skills/migration-xslt-generator/scripts/validation_app_diff.py <changeset> 2>&1
```

**File Filtering Logic:**
- 只处理 **C++ 规则文件**（`.cpp` 文件）
- JSON 配置文件（如 `TranslatorStrategyCategory.json`、`ValidationRuleCategory.json` 等）**不是逻辑代码**，无需关注
- 核心关注新增或修改的 C++ 验证规则实现文件

**Output:** C++ 代码 diff 显示变更内容，包含：
- Changeset 信息（编号、Node、日期、作者、描述）
- Modified Files 列表
- 每个文件的 diff 内容（+行/-行）
- Summary 统计（总文件数、C++文件数、JSON文件数、加行数、减行数）

**Input Sources:**
| Source Type | File Pattern | Description |
|------------|--------------|-------------|
| C++ Rule Files | `*.cpp` | 核心逻辑代码，如 `VsiMaxMacCountCheckRule.cpp` |
| C++ Header Files | `*.hpp` | 规则头文件，如 `VsiMaxMacCountCheckRule.hpp` |
| JSON Config | `*.json` | **不是逻辑代码**，跳过 |

**Next Step:** Proceed to [Step 2.3.4: Understand the Rule](#step-234-understand-the-rule)

### 2.3.4: Understand the Rule

**Purpose:** 理解 C++ 规则的完整逻辑（不涉及 YANG Schema 关联）。

**理解规则的关键要素：**

1. **规则目的**：规则是做什么验证的
2. **检查条件**：触发规则的条件是什么
3. **检查逻辑**：具体检查哪些字段/值
4. **错误阈值**：哪些值会导致验证失败
5. **影响的配置数据**：规则检查的是哪些 YANG 节点的数据

**示例：`MixModeWeightCheckRule` 规则分析**

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 规则名称：MixModeWeightCheckRule                                         │
├─────────────────────────────────────────────────────────────────────────┤
│ 规则目的：在 Mixed PP 模式下检查 queue weight 不能超过 215                  │
│                                                                         │
│ 检查条件：                                                               │
│   - 板卡处于 Mix Mode（存在 PP 模式的 channel-partition）                │
│                                                                         │
│ 检查范围：                                                               │
│   1. TmRoot Queues（channel-partition 下的 queues）                     │
│   2. Scheduler Node Weight（scheduler-node 节点）                        │
│   3. Scheduler Node Queues（scheduler-node 下的子队列）                  │
│                                                                         │
│ 错误阈值：                                                               │
│   - weight > 215 → 验证失败                                             │
│   - 错误消息："In mixed pp mode, weight value must be no more than 215." │
│                                                                         │
│ 数据来源：                                                               │
│   - QueueInfo::eirExtendedWeight（inline 类型队列的 weight）              │
│   - SchedulerNodeWeight（scheduler-node 的 weight）                      │
└─────────────────────────────────────────────────────────────────────────┘
```

**理解输出：**

| 项目 | 内容 |
|------|------|
| 规则名称 | MixModeWeightCheckRule |
| 验证目标 | queue weight 值 |
| 阈值限制 | weight ≤ 215 |
| 触发条件 | board 处于 Mix/PP Mode |
| 检查路径 | channel-partition → queues → weight |

**Step 2.3.4 无需确认：** 理解完 Rule 后，直接进入 Step 2.3.5，不需要额外确认步骤。

**Next Step:** Proceed to [Step 2.3.5: Select Rule Files](#step-235-select-rule-files)

### 2.3.5: Select Rule Files

**Purpose:** 用户选择要生成 XSLT 的规则文件（C++ 规则文件）。

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `1` | 选择单个规则文件 |
| `1,2` | 选择多个规则文件（逗号分隔） |
| `A` | 选择所有 C++ 规则文件 |
| `B` | Back to changeset list |
| `Q` | Quit |

**Output Format:**
```
┌─────┬─────────────────────────────────────────────────────────────────────┬────────────────────┐
│ #   │ Rule File                                                           │ Changes            │
├─────┼─────────────────────────────────────────────────────────────────────┼────────────────────┤
│ 1   │ MixModeWeightCheckRule.cpp (NEW)                                    │ +104 lines         │
│ 2   │ MixModeWeightCheckRule.hpp (NEW)                                   │ +26 lines          │
│ 3   │ XponChannelPartitionStrategy.cpp                                   │ +118 / -3 lines    │
└─────┴─────────────────────────────────────────────────────────────────────┴────────────────────┘
```

**Next Step:** Proceed to [Step 3: Read YANG Schema](#step-3-read-schema)

---

## Step 2.4: Mode 4 - File Input

Reference: [gui.md - Step 2.4 File Input](gui.md#step-24-file-input)

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 2.4.1 | Receive File(s) | User provides file path(s) or pastes file content |
| 2.4.2 | Identify Type | Analyze file to determine type (C++ Rule or Deviation YANG) |
| 2.4.3 | Confirm Files | Display identified files and wait for confirmation |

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

**分析步骤：**

1. **识别规则类**
   - 找到继承自 `PrepareEndValidationRule` 的类
   - 例如：`MixModeWeightCheckRule`

2. **理解验证逻辑**
   - 分析 `dataExecuteValidate()` 方法
   - 提取检查的字段和阈值
   - 例如：weight > 215 → 验证失败

**Output to Step 3:**
- C++ file content (full file)
- Identified validation rule class
- Validation logic summary

#### 2.4.2.2: Deviation YANG (Full Logic)

**When:** User provides a deviation YANG file.

**分析步骤：**

1. **识别 Deviation YANG**
   - 文件名以 `-dev.yang` 结尾
   - 包含 `deviation` 语句

2. **解析 Deviation 内容**
   - 提取所有 deviation target 路径
   - 识别修改类型 (add/delete/replace)
   - 例如：
     - `deviate add must constraint`
     - `deviate replace max-elements`

**Output to Step 3:**
- Full deviation YANG file content
- All deviation targets and changes summary

### 2.4.3: Confirm Files

**Purpose:** Display identified files and wait for user confirmation.

**Output Format (C++ Rule):**
```
============================================================
  Identified Files
============================================================

Type: C++ Validation Rule

File: vobs/dsl/validation/rules/VsiMaxMacCountCheckRule.cpp
Rule Class: VsiMaxMacCountCheckRule
Validation Logic: MAC count validation for VSI

YANG Schema Mapping: Will be performed in Step 3

============================================================
```

**Output Format (Deviation YANG):**
```
============================================================
  Identified Files
============================================================

Type: Deviation YANG

File: vobs/dsl/yang/deviations/qos/nokia-sdan-qos-enhanced-scheduling-extension-qos-fiber-xpon-hwv5-dev.yang

Deviation Summary:
  - deviate add: must constraint on prio-to-weight-profile/weight
  - deviate replace: max-elements 512 → 507

YANG Schema Mapping: Will be performed in Step 3

============================================================
```

**User Selection Options:**
| Option | Description |
|--------|-------------|
| `Y` | Accept and continue to Step 3 |
| `E` | Edit/Add more files |
| `B` | Back to file input |
| `Q` | Quit |

**Next Step:** Proceed to [Step 3: Read YANG Schema](#step-3-read-schema)

---

## Step 3: Read YANG Schema

Reference: [gui.md - Schema Reading](gui.md#step-3-read-schema)

**Purpose:** 根据不同 Mode 的输入类型，查找并读取对应的 YANG Schema。

**重要说明：**

1. **Migration 需要的 Schema 位置：**
   - Migration 需要的 YANG Schema 都在 `IACM` 目录
   - 需要的是 **正常数据 YANG**（IACM YANG），而不是 **deviation YANG**

2. **Step 3 根据输入类型采用不同策略：**

---

### Mode 1: Intent-Based

**输入类型：** 自然语言描述

**查找策略：**
1. 分析 Intent 描述中的关键词
2. 搜索可能的 YANG 路径（如 `bbf-qos-tm`、`interface`、`channel-partition` 等）
3. 在 IACM 目录中查找匹配的 YANG 文件

**示例：**
- Intent: "删除 prio-to-weight-profile 中的 weight 字段"
- 搜索: `bbf-qos-traffic-mngt.yang`、`nokia-sdan-qos-enhanced-scheduling-extension.yang`

---

### Mode 2: YANG-Based (Deviation YANG)

**输入类型：** Deviation YANG changeset diff

**查找策略：**
1. 从 Deviation YANG 文件名解析目标模块
   - 例如：`nokia-sdan-qos-enhanced-scheduling-extension-qos-fiber-xpon-hwv5-dev.yang`
   - 目标模块: `nokia-sdan-qos-enhanced-scheduling-extension`
2. 解析 deviation 语句中的 target 路径
   - 例如：`deviation "/bbf-qos-tm:tm-profiles/nokia-qos-sched-ext:prio-to-weight-profile/..."`
   - 目标路径指向: `bbf-qos-tm` 模块和 `nokia-qos-sched-ext` 模块
3. 在 IACM 目录中查找被 deviation 的 YANG 文件

**示例：**

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Mode 2: Deviation YANG 分析                                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│ Deviation YANG: nokia-sdan-qos-enhanced-scheduling-extension-qos-fiber- │
│                xpon-hwv5-dev.yang                                       │
│                                                                         │
│ 1. 解析目标模块：                                                       │
│    - nokia-sdan-qos-enhanced-scheduling-extension (导入模块)           │
│    - bbf-qos-tm (被 deviation 的模块)                                  │
│                                                                         │
│ 2. 解析 deviation target 路径：                                         │
│    - /bbf-qos-tm:tm-profiles/nokia-qos-sched-ext:prio-to-weight-profile │
│      /nokia-qos-sched-ext:default-weight                               │
│                                                                         │
│ 3. 映射到 IACM YANG：                                                   │
│    - bbf-qos-traffic-mngt.yang (IACM/BBF/QOS/)                        │
│    - nokia-sdan-qos-enhanced-scheduling-extension.yang (IACM/NOKIA/QOS/) │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

### Mode 3: Validation Application Change-Based (C++ Rule)

**输入类型：** C++ 规则代码 diff

**查找策略：**
1. 分析 `switch_validator_subscription.yang` 找到规则注册的 YANG 节点路径
2. 分析 `DmspDataDef.hpp` 找到规则中使用的 typedef 类型映射
3. 根据类型映射找到对应的 IACM YANG 文件

**三种 Validator App 的关联方式：**

| Validator App | 关联方式 | 关联文件路径 |
|---------------|----------|--------------|
| switch_validator | DmspDataDef.hpp + subscription.yang | `vobs/dsl/sw/y/src/switch_validator/logic/` |
| xpon_validator | 类似结构 | `vobs/dsl/sw/y/src/xpon_validator/logic/` |
| clock_validator | 类似结构 | `vobs/dsl/sw/y/src/clock_validator/logic/` |

**关联文件查找路径：**

| 关联文件 | 路径 | 用途 |
|----------|------|------|
| DmspDataDef.hpp | `{validator}/logic/include/` | YANG 类型映射定义 |
| `*_subscription.yang` | `{validator}/logic/` | 规则订阅 YANG 节点 |
| IACM YANG | `vobs/dsl/yang/IACM/` | 正常数据 YANG Schema |

**Mode 3 YANG 关联流程：**

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Step 3: Read YANG Schema (Mode 3 - C++ Rule)                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│   C++ Rule File ──────────────────────────────────────────────────────  │
│   │                                                                     │
│   │  1. 分析 *_subscription.yang                                      │
│   │     → 找到规则注册的 YANG 节点路径                                 │
│   │     → 例如: MixModeWeightCheckRule 在 scheduler-node 节点注册      │
│   │                                                                     │
│   │  2. 分析 DmspDataDef.hpp                                         │
│   │     → 找到规则中使用的 typedef 类型映射                            │
│   │     → 例如: TmRootQueueList → bbfQosTm::tmRoot::queues          │
│   │                                                                     │
│   │  3. 映射到 IACM YANG                                             │
│   │     → 根据类型定义找到对应的 IACM YANG 文件                       │
│   │     → 例如: bbf-qos-traffic-mngt.yang                            │
│   │                                                                     │
│   │  4. 提取关键字段                                                  │
│   │     → 确定规则检查的 YANG 节点和字段                              │
│   │     → 例如: weight <= 215                                        │
│   │                                                                     │
│   └────────────────────────────────────────────────────────────────────  │
│   │                                                                     │
│   ▼                                                                     │
│   IACM YANG Schema Files                                                │
│   - bbf-qos-traffic-mngt.yang                                         │
│   - nokia-sdan-qos-enhanced-scheduling-extension.yang                 │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

**Mode 3 示例：`MixModeWeightCheckRule`**

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. switch_validator_subscription.yang 中的规则订阅                       │
├─────────────────────────────────────────────────────────────────────────┤
│ MixModeWeightCheckRule 出现在以下订阅中:                                 │
│   - /if:interfaces/if:interface (channel-partition-type)               │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../queues         │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../scheduler-node │
│   - /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../child-scheduler-nodes │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 2. DmspDataDef.hpp 中的 YANG 类型映射                                   │
├─────────────────────────────────────────────────────────────────────────┤
│ typedef Yang::ietfInterfaces::interfaces::interface::bbfQosTm::tmRoot:: │
│           childrenType::queues::lm_queue TmRootQueueList;               │
│   → 指向: /if:interfaces/if:interface/bbf-qos-tm:tm-root/.../queues   │
│   → IACM YANG: bbf-qos-traffic-mngt.yang                              │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ 3. 关联的 IACM YANG 文件                                                │
├─────────────────────────────────────────────────────────────────────────┤
│ [1] bbf-qos-traffic-mngt.yang                                           │
│     路径: IACM/BBF/QOS/bbf-qos-traffic-mngt.yang                       │
│     相关节点:                                                            │
│       grouping scheduling-gen-attr {                                    │
│         leaf weight { type scheduling-weight; }  ← MAX_MIX_MODE_WEIGHT=215 │
│       }                                                                 │
│                                                                          │
│ [2] nokia-sdan-qos-enhanced-scheduling-extension.yang                   │
│     路径: IACM/NOKIA/QOS/nokia-sdan-qos-enhanced-scheduling-extension.yang │
│     相关节点:                                                            │
│       list prio-to-weight-profile {                                     │
│         leaf default-weight { ... }  ← 范围: 1-215                     │
│         list mapping-entry {                                           │
│           leaf weight { ... }  ← 范围: 1-215                           │
│         }                                                               │
│       }                                                                 │
└─────────────────────────────────────────────────────────────────────────┘
```

---

### Mode 4: File-Based

**输入类型：** 用户提供的完整文件（C++ Rule 或 Deviation YANG）

**查找策略：** 根据文件类型选择 Mode 2 或 Mode 3 的策略

| 文件类型 | 策略 | 说明 |
|----------|------|------|
| C++ Rule (`.cpp`/`.hpp`) | Mode 3 策略 | 通过 subscription.yang + DmspDataDef.hpp 查找 IACM YANG |
| Deviation YANG (`-dev.yang`) | Mode 2 策略 | 解析 deviation target 路径查找 IACM YANG |

**Mode 4.2.1 C++ 规则分析流程（与 Mode 3 相同）：**

1. **分析 `*_subscription.yang`**
   - 找到规则注册的 YANG 节点路径

2. **分析 `DmspDataDef.hpp`**
   - 找到规则中使用的 typedef 类型映射

3. **映射到 IACM YANG**
   - 根据类型定义找到对应的 IACM YANG 文件

4. **提取关键字段**
   - 确定规则检查的 YANG 节点和字段

**Mode 4.2.2 Deviation YANG 分析流程（与 Mode 2 相同）：**

1. **解析目标模块**
   - 从文件名解析被 deviation 的模块

2. **解析 deviation target 路径**
   - 找到所有 deviation 语句的目标路径

3. **映射到 IACM YANG**
   - 根据 target 路径找到对应的 IACM YANG 文件

---

### Step 3 Output Summary

| Mode | 输入类型 | 找到的 Schema |
|------|----------|---------------|
| Mode 1 | Intent | 根据关键词搜索的 IACM YANG |
| Mode 2 | Deviation YANG diff | 被 deviation 的 IACM YANG 文件 |
| Mode 3 | C++ Rule diff | 通过 subscription + DmspDataDef 映射的 IACM YANG |
| Mode 4 (C++) | C++ Rule 文件 | 通过 subscription + DmspDataDef 映射的 IACM YANG |
| Mode 4 (YANG) | Deviation YANG 文件 | 被 deviation 的 IACM YANG 文件 |

**Output:**
- Schema context with module info
- Deviation targets and related containers
- 关联的 IACM YANG 文件列表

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

### Substeps

| Substep | Name | Description |
|---------|------|-------------|
| 7.1 | Display and Prompt | Display generated XSLT, prompt for feedback |
| 7.2 | Apply Modifications | Parse feedback and apply modifications |

### Substep Flow

```
┌───────────┐    ┌───────────┐    ┌───────────┐
│  7.1      │───►│  User     │───►│  7.2      │
│  Display  │    │  Feedback │    │  Apply    │
│  XSLT     │    │           │    │  Mods     │
└─────┬─────┘    └───────────┘    └─────┬─────┘
      │                                  │
      │         ┌───────────┐            │
      │         │  7.1      │◄───────────┘
      │         │  Again    │    (Loop until satisfied)
      │         └───────────┘
      │
      ▼ (User满意)
┌───────────┐
│  Step 8   │
│  Save     │
└───────────┘
```

### 7.1: Display XSLT and Prompt for Feedback

**Purpose:** Display generated XSLT and collect user feedback.

**Action:** Display the generated XSLT content to the user.

**Prompt Options:**
```
============================================================
  Step 7.1: Review Generated XSLT
============================================================

XSLT Content:
[显示生成的XSLT代码]

============================================================
  Feedback Options
============================================================

  [Enter]     - Accept XSLT, proceed to save
  [E]         - Edit/Modify XSLT (will prompt for modification details)
  [C]         - Comment & Back to Step 4 (Submit feedback, return to Analyze Changes)
  [Q]         - Quit and discard

Enter your choice:
```

**User Decision Logic:**
| User Action | Next Step |
|-------------|-----------|
| User presses Enter | → Step 8 (Save) |
| User enters 'E' | → Step 7.2 (Collect modification details) |
| User enters 'C' | → Submit comment → Back to Step 4 (Analyze Changes) |
| User enters 'Q' | → Quit |
| User enters modification details directly | → Step 7.2 (Parse feedback) |

### Feedback Loop with Comment (返回 Step 4)

当用户对生成的 XSLT 不满意时，可以选择 `[C]` 提交 comment 并返回 Step 4 重新分析：

```
User不满意XSLT
     │
     ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Step 7.1: User enters 'C' (Comment & Back to Step 4)              │
└─────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Step 7.1.1: Submit Comment                                         │
│  - User describes the issue or desired change                       │
│  - Comment will be attached to the issue/changeset                  │
└─────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Prompt:                                                              │
│  ┌─────────────────────────────────────────────────────────────────┐ │
│  │ Please describe your feedback:                                   │ │
│  │                                                                 │ │
│  │ Example:                                                        │ │
│  │   - "The namespace should be bbf-qos-tm instead of xxx"         │ │
│  │   - "Need to handle the case when admin-status is down"         │ │
│  │   - "This template should also match /interface/channel"        │ │
│  │                                                                 │ │
│  │ Enter your comment: [等待用户输入]                                │ │
│  └─────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Step 7.1.2: Attach Comment to Issue (Optional)                     │
│  - Offer to attach comment to JIRA issue if issue number known      │
│  - Or save comment locally for reference                           │
└─────────────────────────────────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Return to Step 4: Analyze Changes                                   │
│  - Re-analyze the input with user feedback                          │
│  - Consider the comment in next XSLT generation                     │
│  - May generate a different/better XSLT based on feedback          │
└─────────────────────────────────────────────────────────────────────┘
     │
     ▼
     Step 4 → Step 5 → Step 6 → Step 7
     (重新生成 XSLT，用户可以继续反馈)
```

**Comment Workflow Summary:**

| Option | Action | Next Step |
|--------|--------|-----------|
| `[C]` | Submit comment, return to Step 4 | → Step 4 (Analyze Changes) with user feedback |
| `[E]` | Direct edit without comment | → Step 7.2 (Modify XSLT) |
| `[Enter]` | Accept current XSLT | → Step 8 (Save) |

**重复反馈流程示例：**

```
Step 7.1: 用户审查 XSLT → 不满意
     │
     ├── [C] 提交 comment → 返回 Step 4
     │         │
     │         ▼
     │    Step 4 重新分析 + 用户 feedback
     │         │
     │         ▼
     │    Step 6 生成新 XSLT
     │         │
     │         ▼
     │    Step 7.1 再次审查 (循环)
     │         │
     │         └── [Enter] 满意 → Step 8 保存
     │
     └── [E] 直接编辑 → Step 7.2 修改

**Modification Collection Prompt (if 'E' selected):**
```
============================================================
  Step 7.2: Modify XSLT
============================================================

Current XSLT:
[显示当前XSLT]

Please describe your modification:
  - e.g., "change namespace to xxx"
  - e.g., "add condition for node /path/to/node"
  - e.g., "set default value to 10000"
  - e.g., "remove this template"

Enter modification: [等待用户输入]
```

### 7.2: Parse Feedback and Apply Modifications

**Purpose:** Parse user's modification request and apply changes to XSLT.

**Input Processing:**
1. Parse user's modification description
2. Identify modification type
3. Apply changes to XSLT content
4. Return to Step 7.1 for re-review

**Common Modification Types:**

| Modification Type | Example Input | Action |
|------------------|---------------|--------|
| Namespace change | "change namespace to xxx" | Modify xmlns declaration |
| Path modification | "change path to /path" | Update match path |
| Add condition | "add condition when x" | Add xsl:if or predicate |
| Remove template | "remove template" | Delete specified template |
| Change value | "set value to 10000" | Update value in template |
| Add default | "add default 9600" | Add default value logic |

**Modification Result:**
```
============================================================
  Modification Applied
============================================================

Change: [描述修改内容]
Status: Success

Modified XSLT:
[显示修改后的XSLT]

Press Enter to continue to review...
```

**Next Step:** Return to [Step 7.1](#step-71-display-xslt-and-prompt-for-feedback) for re-review

---

### Common Feedback Actions Reference

| User Input Pattern | Action |
|---------------------|--------|
| "add namespace xxx" | Add xmlns declaration to stylesheet |
| "change path to yyy" | Modify match path in template |
| "add condition" | Add predicate to match expression |
| "remove this template" | Delete the specified template |
| "change target value" | Modify value in template |
| "set default to xxx" | Update default value logic |
| "S" or "save" | Proceed to save prompt |

---

**Next Step:** Proceed to [Step 8: Save XSLT to File](#step-8-save-xslt-to-file) when user is satisfied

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

| Option | Action |
|--------|--------|
| `[B]` | Back to previous view |
| `[Q]` | Quit and return to main menu |
| `[S]` | **Start new XSLT generation** - Returns to Step 1 (Choose Mode UI) to begin a new workflow |

**"Start new XSLT generation" [S]:**
- Clears all current workflow state
- Displays the [Choose Mode Interface](gui.md#step-1-choose-mode) from Step 1
- User selects a new mode to begin fresh workflow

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
