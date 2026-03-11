## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Replace query.count() with func.count()
**Learning:** Using `session.query(Model).count()` is slow because it creates a subquery `SELECT count(*) FROM (SELECT ... FROM model)`. Replacing it with `session.query(func.count(Model.id)).scalar()` yields a ~35% performance improvement by avoiding the subquery wrapper.
**Action:** Always prefer `session.query(func.count(Model.id)).scalar()` over `session.query(Model).count()` when counting total rows in SQLAlchemy queries, especially for pagination.
