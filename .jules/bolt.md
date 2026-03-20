## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Existence Check Optimizations
**Learning:** Checking for row existence using SQLAlchemy's `query.count() > 0` causes a slow subquery that scans potentially many rows, which is inefficient.
**Action:** Replace `query.count() > 0` with `session.query(Model.id).filter(...).first() is not None` to leverage a fast `LIMIT 1` query when checking for existence.
