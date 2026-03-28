## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2024-05-18 - session.get() vs session.query().filter().first()
**Learning:** Using `session.query(Model).filter(Model.id == id).first()` for primary key lookups bypasses SQLAlchemy's identity map, forcing a database query even if the entity is already loaded. Using `session.get(Model, id)` directly uses the identity map, resulting in ~98% faster lookups for already loaded entities.
**Action:** Always use `session.get(Model, id)` for primary key lookups across the codebase, including both infrastructure repositories and API Blueprint route handlers.
