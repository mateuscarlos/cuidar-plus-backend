## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2025-03-03 - Identity Map Optimized Lookups
**Learning:** Checking the Identity Map via `session.get(Model, id)` before going to the database is a powerful performance optimization compared to `session.query(Model).filter(Model.id == id).first()`. It prevents unnecessary round-trips to the DB when looking up entities by primary key.
**Action:** Default to using `session.get(Model, id)` for all primary key lookups instead of explicitly constructing queries with `.filter()`.
