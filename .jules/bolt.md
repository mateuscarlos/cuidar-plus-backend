## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Inefficient SQLAlchemy Count Queries
**Learning:** `query.count() > 0` and `query.count()` execute inefficient full table scans or subqueries. Using `query.first() is not None` for existence checks leverages a `LIMIT 1` to stop processing after finding the first row, yielding a ~28% performance improvement. For total counts, `session.query(func.count(Model.id)).scalar()` avoids the overhead of wrapping the main query in a subquery wrapper, yielding a ~24% improvement.
**Action:** Always prefer `session.query(Model.id).filter(...).first() is not None` for existence checks and `session.query(func.count(Model.id)).scalar()` for counting total records over the less efficient `query.count()` equivalents.
