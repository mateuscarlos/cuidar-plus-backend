## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Missing Index on AppointmentModel.patient_id
**Learning:** The `AppointmentModel.patient_id` column was missing an index, causing full table scans when querying appointments by patient. This is a critical query pattern for patient dashboards.
**Action:** Always ensure foreign keys used in "list by parent" queries are indexed. Benchmarking showed a ~4x improvement (13ms -> 3.5ms for 20k rows) by adding the index.
