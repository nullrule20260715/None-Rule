#!/usr/bin/env python3
"""
============================================================
None Rule Validator - 命令行主程序
Copyright (C) 2026 Li Min (Chinese Citizen)
任何使用本程序者，须保留以上版权声明及作者署名
============================================================
"""

from none_rule import NoneRuleValidator, FactStatus

def main():
    print("\n" + "=" * 60)
    print("None Rule Validator v1.0")
    print("Copyright (C) 2026 Li Min (Chinese Citizen)")
    print("Licensed under GPL v3")
    print("=" * 60 + "\n")

    validator = NoneRuleValidator()

    print("📋 开始事实审查...\n")

    fact1 = validator.add_fact(
        statement="被告于 2026 年 1 月 1 日签署了合同",
        status=FactStatus.TRUE,
        source="合同原件扫描件，编号 CT-2026-001",
        verified_by="原告律师",
        notes="合同双方签名一致，已做笔迹鉴定"
    )

    fact2 = validator.add_fact(
        statement="被告于 2026 年 1 月 1 日不在现场",
        status=FactStatus.FALSE,
        source="现场监控录像，时间戳匹配",
        verified_by="技术鉴定组",
        notes="监控清晰显示被告在场"
    )

    fact3 = validator.add_fact(
        statement="被告曾口头承诺赔偿 100 万元",
        status=FactStatus.NULL,
        source="原告单方陈述，无录音、无书面记录",
        verified_by="初步审查",
        notes="⚠️ 缺乏客观证据支持，标记为 NULL 状态"
    )

    print("📌 已记录事实清单：")
    for f in [fact1, fact2, fact3]:
        print(f"[{f.status.value}] {f.statement}")
        print(f"来源: {f.source}")
        print(f"备注: {f.notes}\n")

    print("\n🔍 决策可用性检查：")
    for f in [fact1, fact2, fact3]:
        can_use = validator.can_use_for_decision(f)
        status_symbol = "✅" if can_use else "❌"
        print(f"{status_symbol} [{f.status.value}] {f.statement[:30]}... -> {'可用' if can_use else '拒绝（NULL 状态）'}")

    print("\n⚖️ 模拟决策校验：")
    valid_decision = validator.validate_decision(
        decision_statement="判决被告赔偿原告损失",
        based_on_facts=[fact1, fact2]
    )
    print(f"决策 1: {valid_decision['decision']}")
    print(f"结果: {valid_decision['validation_result']}")

    invalid_decision = validator.validate_decision(
        decision_statement="依据被告口头承诺，判决赔偿 100 万元",
        based_on_facts=[fact1, fact2, fact3]
    )
    print(f"\n决策 2: {invalid_decision['decision']}")
    print(f"结果: {invalid_decision['validation_result']}")
    if invalid_decision['none_facts_used']:
        print(f"⚠️ 使用的 NULL 状态事实: {invalid_decision['none_facts_used']}")

    print("\n📊 审计报告：")
    report = validator.full_audit_report()
    print(f"事实总数: {report['total_facts']}")
    print(f"TRUE 状态: {report['true_count']}")
    print(f"FALSE 状态: {report['false_count']}")
    print(f"NULL 状态: {report['none_count']} ({report['none_ratio']})")
    print(f"是否可以推进决策: {'✅ 是' if report['can_proceed'] else '❌ 否（存在 NULL 事实）'}")

    print("\n" + "=" * 60)
    print("本程序基于 None Rule 逻辑运行")
    print("Copyright (C) 2026 Li Min (Chinese Citizen)")
    print("任何使用本逻辑的系统必须保留此声明")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()