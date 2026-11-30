"""Centralized Design Quality Gate & Cross-Phase Checkpoints.

Enforces 6 sequential quality checkpoints across the 16-phase design lifecycle:
- Checkpoint A: After Design Direction (Phase 10)
- Checkpoint B: After Design System Creation (Phase 11)
- Checkpoint C: After High-Fidelity UI Design (Phase 12)
- Checkpoint D: After Interactive Prototyping (Phase 14)
- Checkpoint E: After Design Validation (Phase 15)
- Checkpoint F: Before Design Handoff (Phase 16)

Evaluates 13 quality dimensions and scans for 28 outdated design anti-patterns.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from openclone.uiux.anti_patterns import (
    AntiPatternFinding,
    AntiPatternScanner,
    AntiPatternSeverity,
    CANONICAL_ANTI_PATTERNS,
)
from openclone.uiux.phases import DesignPhaseId


class QualityCheckpointId(str, Enum):
    CHECKPOINT_A_DIRECTION = "checkpoint-a-design-direction"
    CHECKPOINT_B_SYSTEM = "checkpoint-b-design-system"
    CHECKPOINT_C_UI_SPEC = "checkpoint-c-high-fidelity-ui"
    CHECKPOINT_D_PROTOTYPE = "checkpoint-d-interactive-prototype"
    CHECKPOINT_E_VALIDATION = "checkpoint-e-design-validation"
    CHECKPOINT_F_HANDOFF = "checkpoint-f-design-handoff"


@dataclass
class CheckpointEvaluationResult:
    checkpoint_id: QualityCheckpointId
    title: str
    target_phase: DesignPhaseId
    passed: bool
    score: float  # 0.0 - 100.0
    evaluated_dimensions: Dict[str, float]
    anti_pattern_findings: List[AntiPatternFinding] = field(default_factory=list)
    remediation_required: List[str] = field(default_factory=list)
    evidence: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "checkpoint_id": self.checkpoint_id.value,
            "title": self.title,
            "target_phase": self.target_phase.value,
            "passed": self.passed,
            "score": round(self.score, 1),
            "dimensions": {k: round(v, 1) for k, v in self.evaluated_dimensions.items()},
            "anti_patterns_count": len(self.anti_pattern_findings),
            "anti_patterns": [f.to_dict() for f in self.anti_pattern_findings],
            "remediations": self.remediation_required,
            "evidence": self.evidence,
        }


class DesignQualityGate:
    """Centralized Design Quality Gate enforcing modern standards across all phases."""

    EVALUATION_DIMENSIONS = [
        "visual_hierarchy",
        "typography_consistency",
        "color_consistency",
        "spacing_consistency",
        "component_consistency",
        "layout_quality",
        "responsive_behavior",
        "accessibility",
        "interaction_quality",
        "content_readability",
        "performance",
        "maintainability",
        "anti_pattern_presence",
    ]

    def __init__(self):
        self.scanner = AntiPatternScanner()

    def evaluate_checkpoint(
        self,
        checkpoint_id: QualityCheckpointId,
        content: str,
        location: str = "document",
    ) -> CheckpointEvaluationResult:
        findings = self.scanner.scan_content(content, location)
        dim_scores: Dict[str, float] = {d: 100.0 for d in self.EVALUATION_DIMENSIONS}
        remediations: List[str] = []
        evidence: List[str] = []

        # Deduct scores based on anti-pattern severity
        for f in findings:
            if f.severity == AntiPatternSeverity.CRITICAL:
                dim_scores["anti_pattern_presence"] -= 30.0
                dim_scores["accessibility"] -= 20.0
                remediations.append(f"[CRITICAL] {f.pattern_name}: {f.recommended_alternative}")
            elif f.severity == AntiPatternSeverity.HIGH:
                dim_scores["anti_pattern_presence"] -= 20.0
                dim_scores["layout_quality"] -= 15.0
                remediations.append(f"[HIGH] {f.pattern_name}: {f.recommended_alternative}")
            elif f.severity == AntiPatternSeverity.MEDIUM:
                dim_scores["anti_pattern_presence"] -= 10.0
                remediations.append(f"[MEDIUM] {f.pattern_name}: {f.recommended_alternative}")

        # Dimension-specific heuristics
        if checkpoint_id == QualityCheckpointId.CHECKPOINT_B_SYSTEM:
            if "contrast" not in content.lower():
                dim_scores["color_consistency"] -= 20.0
                remediations.append("Design system must explicitly document WCAG 2.2 contrast ratios.")
            if "tabular-nums" not in content.lower():
                dim_scores["typography_consistency"] -= 15.0
                remediations.append("Typography system must include tabular-nums for numeric metrics.")

        if checkpoint_id == QualityCheckpointId.CHECKPOINT_C_UI_SPEC:
            if "outline: none" in content and "focus-visible" not in content:
                dim_scores["accessibility"] -= 30.0
                remediations.append("Suppressed outline without accessible focus-visible alternative.")

        # Overall calculation
        overall_score = sum(max(0.0, score) for score in dim_scores.values()) / len(dim_scores)
        has_critical = any(f.severity == AntiPatternSeverity.CRITICAL for f in findings)
        high_severity_count = len([f for f in findings if f.severity == AntiPatternSeverity.HIGH])
        
        # Checkpoint passes only if score >= 80, no CRITICAL issues, and at most 1 HIGH severity issue
        passed = (overall_score >= 80.0) and not has_critical and (high_severity_count <= 1)

        evidence.append(f"Evaluated {len(self.EVALUATION_DIMENSIONS)} dimensions with overall score {overall_score:.1f}/100.")
        if passed:
            evidence.append(f"Checkpoint {checkpoint_id.value} APPROVED.")
        else:
            evidence.append(f"Checkpoint {checkpoint_id.value} FAILED. Remediations required.")

        target_phases = {
            QualityCheckpointId.CHECKPOINT_A_DIRECTION: DesignPhaseId.PHASE_10_DESIGN_DIRECTION,
            QualityCheckpointId.CHECKPOINT_B_SYSTEM: DesignPhaseId.PHASE_11_DESIGN_SYSTEM_CREATION,
            QualityCheckpointId.CHECKPOINT_C_UI_SPEC: DesignPhaseId.PHASE_12_HIGH_FIDELITY_UI_DESIGN,
            QualityCheckpointId.CHECKPOINT_D_PROTOTYPE: DesignPhaseId.PHASE_14_INTERACTIVE_PROTOTYPING,
            QualityCheckpointId.CHECKPOINT_E_VALIDATION: DesignPhaseId.PHASE_15_USABILITY_DESIGN_TESTING,
            QualityCheckpointId.CHECKPOINT_F_HANDOFF: DesignPhaseId.PHASE_16_DESIGN_HANDOFF,
        }

        return CheckpointEvaluationResult(
            checkpoint_id=checkpoint_id,
            title=checkpoint_id.name.replace("_", " ").title(),
            target_phase=target_phases[checkpoint_id],
            passed=passed,
            score=overall_score,
            evaluated_dimensions=dim_scores,
            anti_pattern_findings=findings,
            remediation_required=remediations,
            evidence=evidence,
        )


# Global singleton quality gate
design_quality_gate = DesignQualityGate()
