## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-14 - Significant Performance Gain from Indexing Medication Patient FK
**Learning:** Adding an index to `MedicationModel.patient_id` improved query performance by ~17.5x (from 0.028s to 0.0016s) in local benchmarks. This confirms that `ForeignKey` columns in this codebase are critical performance bottlenecks if unindexed, especially for high-cardinality relationships like medications-to-patient.
**Action:** Prioritize auditing all `ForeignKey` columns in models (especially `AppointmentModel.patient_id` which was also observed to be missing an index) and ensure `index=True` is set.
