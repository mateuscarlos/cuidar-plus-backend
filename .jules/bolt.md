## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Replace session.query().filter().first() with session.get()
**Learning:** Using `session.query(Model).filter(Model.id == <id>).first()` bypasses SQLAlchemy's Identity Map and forces a database query every time, even if the entity is already loaded. Using `session.get(Model, <id>)` is a significant performance improvement (historically ~98%) because it checks the Identity Map first before querying the database.
**Action:** Always prefer `session.get(Model, pk_value)` over filtering queries by primary key when retrieving a single entity by its ID in repositories or route handlers.
