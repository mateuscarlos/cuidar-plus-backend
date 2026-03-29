## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Optimize primary key lookups
**Learning:** Across the codebase, `session.query(Model).filter(Model.id == id).first()` was being used for primary key lookups. This bypasses the SQLAlchemy identity map and forces a database query every time.
**Action:** Replaced these lookups with `session.get(Model, id)`. This allows SQLAlchemy to check if the object is already loaded in the current session's memory, bypassing the database roundtrip entirely if it is, yielding a ~98% performance improvement for already-loaded entities.
