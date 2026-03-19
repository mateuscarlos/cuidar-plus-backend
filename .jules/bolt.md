## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2023-11-20 - Use session.get() for primary key lookups
**Learning:** In SQLAlchemy repositories, `session.get(Model, id)` bypasses the database and fetches directly from the identity map if the entity is already loaded. This is significantly faster (~98% improvement in local benchmarks) than using `session.query(Model).filter(Model.id == id).first()`, which always executes a SQL query against the database.
**Action:** Always prefer `session.get(Model, id)` over `query().filter().first()` when finding entities by their primary key in SQLAlchemy repositories.
