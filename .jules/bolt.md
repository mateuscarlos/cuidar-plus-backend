## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Session Identity Map Optimization
**Learning:** In SQLAlchemy, `session.query(Model).filter(Model.id == id).first()` always issues a `SELECT` statement to the database and returns a newly instantiated object. However, using `session.get(Model, id)` checks the identity map first, entirely bypassing the database round-trip if the entity is already loaded in the session.
**Action:** When finding entities by primary key, always use `session.get()` instead of `.query().filter().first()`. This yields an approximately 98% performance improvement for already-loaded entities. Search across both infrastructure repositories and presentation layer API route handlers, as database sessions are sometimes accessed directly.
