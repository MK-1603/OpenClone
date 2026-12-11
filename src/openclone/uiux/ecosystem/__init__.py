"""Centralized UI Intelligence System for external UI component ecosystem discovery, evaluation, preview, and integration."""

from src.openclone.uiux.ecosystem.models import (
    UIAnalysisReport,
    UIComponentEntry,
    UIEntryKind,
    UIIntegrationMethod,
    UIIntegrationPlan,
    UILibraryAvailability,
    UILibraryDescriptor,
    UILicenseType,
    UIVerifiedInterfaces,
)
from src.openclone.uiux.ecosystem.library_registry import UILibraryRegistry
from src.openclone.uiux.ecosystem.discovery import UIDiscoveryEngine
from src.openclone.uiux.ecosystem.analyzer import UIAnalysisEngine
from src.openclone.uiux.ecosystem.preview import UIPreviewEngine
from src.openclone.uiux.ecosystem.integrator import UIIntegrationEngine
from src.openclone.uiux.ecosystem.engine import UIIntelligenceSystem, get_ui_intelligence_system

__all__ = [
    "UIAnalysisReport",
    "UIComponentEntry",
    "UIEntryKind",
    "UIIntegrationMethod",
    "UIIntegrationPlan",
    "UILibraryAvailability",
    "UILibraryDescriptor",
    "UILicenseType",
    "UIVerifiedInterfaces",
    "UILibraryRegistry",
    "UIDiscoveryEngine",
    "UIAnalysisEngine",
    "UIPreviewEngine",
    "UIIntegrationEngine",
    "UIIntelligenceSystem",
    "get_ui_intelligence_system",
]
