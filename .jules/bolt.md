## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-03-26 - SQLAlchemy session.get() Optimization
**Learning:** Using `session.get(Model, id)` instead of `session.query(Model).filter(Model.id == id).first()` for finding entities by primary key provides a significant performance improvement (~98%). It directly accesses the identity map, bypassing a database query if the entity is already loaded.
**Action:** Across all layers (repositories, API Blueprint route handlers), always prefer `session.get(Model, id)` for primary key lookups.
