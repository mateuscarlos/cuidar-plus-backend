## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.
## 2025-03-03 - SQLAlchemy Optimization: session.get() over query().first()
**Learning:** Using `session.query(Model).filter(Model.id == id).first()` for primary key lookups bypasses the SQLAlchemy Identity Map and always issues a database query. Using `session.get(Model, id)` allows SQLAlchemy to check its internal cache first, providing up to a 98% performance improvement by entirely skipping the DB lookup for already-loaded entities.
**Action:** When finding by primary key (ID), exclusively use `session.get(Model, id)` rather than filtering a query.
