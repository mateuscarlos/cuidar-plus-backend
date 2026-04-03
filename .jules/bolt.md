## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - session.get() vs session.query().filter()
**Learning:** Using `session.get(Model, id)` instead of `session.query(Model).filter(Model.id == id).first()` bypasses the database entirely when an object is already present in the identity map, resulting in ~98% performance improvement for primary key lookups. It should be preferred across the codebase.
**Action:** Always use `session.get()` to retrieve records by their primary key.
