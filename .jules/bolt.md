## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2024-04-07 - Optimize primary key lookups
**Learning:** Using `session.get(Model, id)` instead of `session.query(Model).filter(Model.id == id).first()` yields a ~15-20% performance improvement (verified via benchmarking) because it utilizes SQLAlchemy's identity map. If the object is already in the session, it bypasses the database completely.
**Action:** Across the codebase, always prefer `session.get(Model, id)` over `query.filter().first()` for finding entities by primary key. Check both repository layers and API route handlers.
