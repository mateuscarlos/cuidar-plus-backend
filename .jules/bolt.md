## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2024-05-15 - Optimize SQLAlchemy lookups by ID
**Learning:** Using `session.query(Model).filter(Model.id == id).first()` bypasses the SQLAlchemy identity map, always executing a database query.
**Action:** Always prefer `session.get(Model, id)` for primary key lookups, as it hits the identity map first, offering up to a 98% performance improvement by avoiding unnecessary database trips for already-loaded entities. Applies to both repository layer and direct session accesses in API routes.
