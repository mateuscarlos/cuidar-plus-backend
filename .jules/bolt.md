## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-14 - Schema Drift in Development Environments
**Learning:** Environments initialized via `Base.metadata.create_all()` (e.g., tests, local dev) rely solely on SQLAlchemy Model definitions, ignoring Alembic migrations. If Models lack `index=True` (even if migrations add them), these environments suffer from severe performance degradation on FK lookups (e.g., ~15x slower max query time for `find_by_caregiver`).
**Action:** Ensure Model definitions are the source of truth for indexes, not just migrations, to guarantee consistent performance across all environments (test, dev, prod).
