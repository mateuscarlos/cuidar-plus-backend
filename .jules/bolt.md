## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-14 - Patient.caregiver_id Missing Index
**Learning:** `PatientModel.caregiver_id` was missing a database index, causing `find_by_caregiver` queries to be significantly slower (~20.85ms vs ~2.73ms in local benchmark). This query is fundamental for the caregiver workflow. Adding `index=True` resulted in an ~87% performance improvement.
**Action:** Systematically review all `ForeignKey` columns in models to ensure they are indexed, especially those used in core filtering queries like `find_by_parent`.
