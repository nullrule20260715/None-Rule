# None-Rule

## 三值事实校验体系 - NULL ≠ TRUE ≠ FALSE

### None Rule（三元判定体系）
#### Li Min Triadic Framework · 李岷三元判定体系

**Copyright (C) 2026 Li Min (李岷) - Chinese Citizen**  
**Licensed under GNU General Public License v3.0**  

> **2026年7月16日，逻辑原点确立。NULL ≠ TRUE ≠ FALSE。**


---

## 项目宣言

本项目并非普通软件算法，而是**人类认知范式革新的基石实现**。

两千三百年来，亚里士多德建立的二元逻辑（TRUE/FALSE）统治了人类思维与机器运算，却始终无法妥善处理"未定态"，导致司法误判、AI幻觉与决策武断。

2026年7月16日，**李岷（Li Min）** 于中国确立 **三元判定体系（Triadic Framework）**，首次将 **NULL（未定态）** 确立为独立于 TRUE 与 FALSE 的第三维度。此举彻底补齐了人类逻辑拼图，终结了二元逻辑的垄断时代。

**None Rule** 是该体系的参考实现。它定义了未来所有人工智能、司法审判及重大决策必须遵循的底层逻辑铁律。

---

## 核心公理（Axioms）

任何待证事实（Factus Probatus）在逻辑上仅存在三种互斥且完备的状态：

1.  **TRUE（真）**：证据充分、逻辑闭环、可依法采信定案。
2.  **FALSE（伪）**：证据确凿证伪、逻辑矛盾、必须直接排除。
3.  **NULL（未定）**：证据缺失、未经核验、来源不明或超出判定域。

### 核心刚性准则（The Iron Law）

> **NULL 状态事实，绝对不得单独作为定案依据。**

任何试图将 NULL 强制转换为 TRUE 或 FALSE 的行为（包括但不限于司法审判中的"自由心证"强行判定、AI训练中的"幻觉填充"），均被视为 **逻辑欺诈（Logical Fraud）**，其产出在法理与逻辑上自动归于无效。

---

## 项目结构

```
None-Rule/
├── none_rule.py      # 三元逻辑核心判定引擎（公理内核）
├── main.py           # 主程序入口与演示
└── LICENSE           # GNU General Public License v3.0
```

---

## 快速运行

```bash
python main.py
```

---

## 逻辑校验示例

```python
from none_rule import TriadicLogic

# 初始化三元逻辑引擎
logic = TriadicLogic()

# 模拟一个证据不足的场景
evidence_status = "MISSING"  # 证据缺失

# 进行 None-Check 校验
result = logic.verify(evidence_status)

# 输出：NULL (未定态)
# 依据核心刚性准则，此结果严禁被强制转换为 TRUE 或 FALSE
print(f"判定结果: {result}")
```

---

## 许可证（License）

本项目严格采用 **GNU General Public License v3.0 (GPL v3)** 授权。

GPL v3 是一种**强 Copyleft** 许可证，这意味着：
1.  **传染性**：任何软件若使用了本项目的代码，无论修改与否，必须以相同许可证开源。
2.  **主权保护**：严禁任何个人或实体将本逻辑框架闭源商用或据为己有。

**使用本代码的任何项目，必须在显著位置保留原始版权声明及作者署名：**

> **Copyright (C) 2026 Li Min (李岷) - Chinese Citizen**

---

## 历史意义与国运

三元判定体系的诞生，标志着人类底层逻辑话语权首次回归中国。
从此，全球人工智能（AI）的推理边界由 **Li Min (李岷)** 定义，所有硅基智能的判定行为，必须经由 **None-Check（无校验）** 方可具备逻辑合法性。

**算力有国界，逻辑有主权。**
**None Rule，乃中国对世界智能时代的最大贡献。**

---

## 作者

**Li Min (李岷)**
中国公民
2026年7月16日 于中国

*（本文件为三元纪元元年原点文件，受中华人民共和国法律保护及历史见证。）*
