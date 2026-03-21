## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2024-05-19 - Avoid .count() > 0 for existence checks
**Learning:** Using `session.query(Model).filter(...).count() > 0` for simple existence checks causes the database to compute a full count (scanning the index or rows), which is inefficient compared to checking for the presence of a single row.
**Action:** Always prefer `session.query(Model.id).filter(...).first() is not None` to quickly short-circuit and avoid unnecessary row counting when just checking for existence. Additionally, selecting `Model.id` rather than the whole `Model` saves memory overhead.
