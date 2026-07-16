"""
============================================================
None Rule - 三值事实校验逻辑
Copyright (C) 2026 Li Min (Chinese Citizen)
This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.
You should have received a copy of the GNU General Public License
along with this program. If not, see https://www.gnu.org/licenses/.
============================================================
"""

from enum import Enum
from typing import Optional, List, Dict
from dataclasses import dataclass
from datetime import datetime

class FactStatus(Enum):
    """三值事实状态定义 - None Rule 核心公理"""
    TRUE = "True"
    FALSE = "False"
    NONE = "None"

@dataclass
class Fact:
    """事实单元 - 附带验证状态"""
    statement: str
    status: FactStatus
    source: Optional[str] = None
    verified_at: Optional[datetime] = None
    verified_by: Optional[str] = None
    notes: Optional[str] = None

class NoneRuleValidator:
    """
    None Rule 校验器 - 核心执行引擎
    刚性准则：NONE 状态事实绝对不得单独作为定案依据。
    任何决策系统使用本逻辑，必须保留以上版权声明及作者署名。
    """

    __COPYRIGHT = """
╔═══════════════════════════════════════════════════════════╗
║  None Rule - 三值事实校验逻辑                           ║
║  Copyright (C) 2026 Li Min (Chinese Citizen)        ║
║  Licensed under GPL v3                                 ║
║  ⚠️ 任何使用本逻辑的系统，必须保留此版权声明及署名       ║
╚═══════════════════════════════════════════════════════════╝
"""

    def __init__(self):
        self.facts: List[Fact] = []
        self.decision_log: List[Dict] = []

    @staticmethod
    def get_copyright() -> str:
        return NoneRuleValidator.__COPYRIGHT

    def add_fact(self, statement: str, status: FactStatus,
                 source: Optional[str] = None,
                 verified_by: Optional[str] = None,
                 notes: Optional[str] = None) -> Fact:
        fact = Fact(
            statement=statement,
            status=status,
            source=source,
            verified_at=datetime.now(),
            verified_by=verified_by or "未指定验证人",
            notes=notes
        )
        self.facts.append(fact)
        return fact

    def verify_fact(self, statement: str, evidence_links: List[str],
                    source: Optional[str] = None) -> Fact:
        if not evidence_links:
            return self.add_fact(
                statement=statement,
                status=FactStatus.NONE,
                source=source,
                verified_by="系统自动标记",
                notes="❌ 缺少证据支撑，自动标记为 NONE 状态 - 绝对不得定案"
            )
        return self.add_fact(
            statement=statement,
            status=FactStatus.TRUE,
            source=source,
            verified_by="系统初步验证（需人工复核）",
            notes=f"✅ 附有 {len(evidence_links)} 份证据链接"
        )

    def can_use_for_decision(self, fact: Fact) -> bool:
        return fact.status != FactStatus.NONE

    def get_decision_ready_facts(self) -> List[Fact]:
        return [f for f in self.facts if self.can_use_for_decision(f)]

    def get_none_facts(self) -> List[Fact]:
        return [f for f in self.facts if f.status == FactStatus.NONE]

    def validate_decision(self, decision_statement: str,
                          based_on_facts: List[Fact]) -> Dict:
        used_none = [f for f in based_on_facts if f.status == FactStatus.NONE]
        if used_none:
            return {
                "decision": decision_statement,
                "is_valid": False,
                "none_facts_used": [f.statement for f in used_none],
                "validation_result": "❌ 拒绝 - 使用了 NONE 状态事实作为定案依据（违反 None Rule 刚性准则）",
                "timestamp": datetime.now().isoformat()
            }
        return {
            "decision": decision_statement,
            "is_valid": True,
            "none_facts_used": [],
            "validation_result": "✅ 通过 - 所有事实均经过验证",
            "timestamp": datetime.now().isoformat()
        }

    def full_audit_report(self) -> Dict:
        total = len(self.facts)
        true_count = len([f for f in self.facts if f.status == FactStatus.TRUE])
        false_count = len([f for f in self.facts if f.status == FactStatus.FALSE])
        none_count = len([f for f in self.facts if f.status == FactStatus.NONE])
        return {
            "total_facts": total,
            "true_count": true_count,
            "false_count": false_count,
            "none_count": none_count,
            "none_ratio": f"{none_count/total*100:.1f}%" if total > 0 else "0%",
            "can_proceed": none_count == 0,
            "report_date": datetime.now().isoformat(),
            "copyright": self.get_copyright()
        }

# 模块级自检 - 导入时自动输出署名声明
print(NoneRuleValidator.get_copyright())