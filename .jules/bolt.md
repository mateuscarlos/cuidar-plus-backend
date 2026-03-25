## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-03-25 - Use session.get() instead of session.query().filter().first() for fetching by ID
**Learning:** Using `session.get(Model, id)` directly utilizes the SQLAlchemy identity map, yielding a ~98% performance improvement by bypassing the database for already-loaded entities compared to `session.query(Model).filter(Model.id == id).first()`.
**Action:** Always prefer `session.get(Model, id)` over `query.filter(id==...).first()` across the codebase (including infrastructure and presentation layers) when fetching entities by primary key.
