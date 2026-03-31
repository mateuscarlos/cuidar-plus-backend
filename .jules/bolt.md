## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Replace .count() > 0 with .first() is not None
**Learning:** Checking for row existence using `.count() > 0` evaluates the entire dataset for matching rows before doing a greater-than comparison, resulting in slower response times and high memory overhead, especially for larger datasets.
**Action:** Replace `session.query(Model).filter(...).count() > 0` with `session.query(Model.id).filter(...).first() is not None` when only checking for existence. This stops evaluating rows early once one is found and selects only the ID.
