"""Comprehensive tests for OpenClone 3.1 Database, Auth, Storage, Email/Cache/Jobs, and Infrastructure Intelligence."""
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.infra import (
    AuthenticationManager,
    AuthenticationTestEngine,
    AuthProviderRegistry,
    BackgroundJobManager,
    BackupManager,
    BudgetPolicyManager,
    CacheService,
    DatabaseHealthMonitor,
    DatabaseProviderRegistry,
    DatabaseSchemaEngine,
    EmailService,
    FileUploadManager,
    FreeTierRegistry,
    ImageTransformationEngine,
    InfrastructureCompatibilityEngine,
    InfrastructurePlanner,
    MigrationEngine,
    RecoveryManager,
    SignedUploadManager,
    StorageProviderRegistry,
    generate_database_docs,
)


def test_database_intelligence_migrations_backup_restore_and_docs(tmp_path: Path):
    assert len(DatabaseProviderRegistry().list_all()) >= 7
    rec = DatabaseSchemaEngine.recommend_default("SaaS web application")
    assert rec["provider"] == "neon"
    assert rec["orm"] == "drizzle"

    db_path = tmp_path / "app.sqlite"
    mig = MigrationEngine(db_path)
    assert mig.apply_sqlite_migration("001_init", "CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT);")["ok"] is True

    # Destructive production migration blocked without approval
    blocked = mig.apply_sqlite_migration("002_drop", "DROP TABLE users;", environment="production", approved=False)
    assert blocked["blocked"] is True

    assert DatabaseHealthMonitor.check_sqlite(db_path)["status"] == "HEALTHY"
    bak = BackupManager.backup_sqlite(db_path, tmp_path / "backups")
    assert bak["ok"] is True

    # Restore blocked without approval, succeeds with approval
    assert RecoveryManager.restore_sqlite(Path(bak["backup_path"]), db_path, approved=False)["blocked"] is True
    assert RecoveryManager.restore_sqlite(Path(bak["backup_path"]), db_path, approved=True)["ok"] is True

    docs_res = generate_database_docs(tmp_path / "docs" / "database", "DemoApp")
    assert docs_res["files_written"] == 9


def test_auth_intelligence_rbac_escalation_and_rate_limit():
    assert AuthProviderRegistry().recommend(self_hosted=True) == "better-auth"
    esc = AuthenticationTestEngine.run_escalation_checks()
    assert esc["passed"] is True
    assert esc["vertical_blocked"] is True
    assert esc["horizontal_blocked"] is True
    assert esc["cross_tenant_blocked"] is True

    auth = AuthenticationManager()
    auth.register_user("alice@example.com", "StrongPass!123", org_id="org-1", role="admin")
    ok = auth.login("alice@example.com", "StrongPass!123")
    assert ok["ok"] is True
    assert auth.sessions.validate(ok["session"]["session_id"])["valid"] is True

    for _ in range(5):
        auth.login("alice@example.com", "wrong")
    locked = auth.login("alice@example.com", "StrongPass!123")
    assert "RATE_LIMITED" in locked["error"]


def test_storage_email_cache_jobs_and_infra_budget(tmp_path: Path):
    assert any(p["id"] == "cloudinary" for p in StorageProviderRegistry().list_all())
    uploader = FileUploadManager(tmp_path)
    bad = uploader.upload_local("evil.exe", b"mz", "application/x-msdownload", "user-1")
    assert bad["ok"] is False

    good = uploader.upload_local("avatar.png", b"pngbytes", "image/png", "user-1")
    assert good["ok"] is True
    assert uploader.metadata.delete("avatar.png", "other-user")["ok"] is False
    assert uploader.metadata.delete("avatar.png", "user-1")["ok"] is True

    url = ImageTransformationEngine.build_cloudinary_url("demo", "hero")
    assert "res.cloudinary.com/demo" in url
    assert len(SignedUploadManager.sign_upload("hero", 1700000000, "test-secret")) == 64

    cache = CacheService()
    cache.set("k1", "v1", ttl_seconds=60)
    assert cache.get("k1") == "v1"
    assert cache.check_rate_limit("api", limit=2, window_seconds=60) is True
    assert cache.check_rate_limit("api", limit=2, window_seconds=60) is True
    assert cache.check_rate_limit("api", limit=2, window_seconds=60) is False

    jobs = BackgroundJobManager()
    j = jobs.submit("send-welcome", idempotency_key="idem-1", max_retries=1)
    assert j["status"] == "QUEUED"
    ran = jobs.run_job(j["job_id"], lambda: "sent")
    assert ran["status"] == "COMPLETED"

    plans = FreeTierRegistry().list_all()
    assert len(plans) >= 6
    assert BudgetPolicyManager().check_action(20.0, approved=False)["blocked"] is True
    assert BudgetPolicyManager().check_action(20.0, approved=True)["allowed"] is True

    prof = InfrastructurePlanner().recommend_profile("school-erp")
    assert InfrastructureCompatibilityEngine.validate_profile(prof)["valid"] is True

