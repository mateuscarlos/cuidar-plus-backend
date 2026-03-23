## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Existence Check Performance
**Learning:** Using `query.count() > 0` for existence checks is inefficient because it requires the database to scan and count all matching rows. Replacing it with `query.first() is not None` on a specific column (like ID) is significantly faster (benchmarked at nearly 50% faster in SQLite) because the database can stop execution after finding the first matching row and uses a `LIMIT 1` query.
**Action:** Always replace `query.count() > 0` with `session.query(Model.id).filter(...).first() is not None` when checking for existence.
