## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2024-11-20 - session.get() vs session.query().filter().first()
**Learning:** For retrieving an entity by its primary key, `session.get(Model, id)` is vastly more efficient than `session.query(Model).filter(Model.id == id).first()`. Using a local benchmark with SQLite memory, `session.get()` showed a ~98% performance improvement compared to the `query` method.
**Action:** Always prefer `session.get()` to find records by their primary key.
