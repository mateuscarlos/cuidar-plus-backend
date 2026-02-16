## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-14 - SQLite Performance Tests and Model Definitions
**Learning:** Tests using `Base.metadata.create_all()` with SQLite rely entirely on SQLAlchemy model definitions, ignoring existing migration scripts. If models lack `index=True`, test databases will lack indexes, leading to unrealistic performance characteristics in tests compared to production.
**Action:** Always ensure `index=True` is present in model definitions for foreign keys, not just in migration files, to ensure test environments accurately reflect production schema performance.
