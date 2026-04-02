## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2025-02-14 - SQLAlchemy session.get() vs query().first() by ID
**Learning:** Using `session.query(Model).filter(Model.id == id).first()` for finding entities by primary key forces SQLAlchemy to emit a database query and compile the query, bypassing the identity map. This is incredibly slow compared to `session.get(Model, id)`, which checks the identity map directly and falls back to a much simpler load process. Benchmarks show a ~99% performance improvement (4.19s vs 0.04s for 10k iterations).
**Action:** Across the codebase (including SQLAlchemy repositories and API Blueprint route handlers), always prefer `session.get(Model, id)` over `session.query(Model).filter(...).first()` for finding entities by primary key.
