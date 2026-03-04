## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## $(date +%Y-%m-%d) - SQLAlchemy Identity Map via session.get()
**Learning:** For primary key lookups, `session.query(Model).filter(Model.id == id).first()` bypasses the SQLAlchemy identity map entirely. It forces a database roundtrip and query execution even if the object is already cached in the active session. This can be significantly slower (by ~15% or more in bulk operations).
**Action:** Always prefer `session.get(Model, id)` for single entity lookups by Primary Key. It checks the identity map cache first, potentially avoiding database overhead completely, and is more readable.
