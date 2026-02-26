## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-26 - Patient Caregiver Index Performance
**Learning:** Verified that adding an index to `PatientModel.caregiver_id` improved simple lookup performance by ~38% in SQLite benchmarks (10k records). This confirms the critical need for explicit indexes on foreign keys used in filtering.
**Action:** Prioritize adding indexes to `MedicationModel.patient_id` and other similar relationships.
