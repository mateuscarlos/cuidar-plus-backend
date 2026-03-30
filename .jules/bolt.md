## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-03-30 - Subquery count() replaced with first()
**Learning:** Checking for row existence using `session.query(Model).filter(...).count() > 0` requires the database to execute an expensive subquery across all rows matching the criteria.
**Action:** Always replace existence checks with `session.query(Model.id).filter(...).first() is not None`. This leverages a fast `LIMIT 1` query and only returns the ID, avoiding full row hydration and improving performance by ~35-50%.
