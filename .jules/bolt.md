## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-24 - Unindexed Caregiver ID in Patients Table
**Learning:** `PatientModel.caregiver_id` was not indexed, causing `find_by_caregiver` queries (a frequent operation) to perform full table scans. Adding an index improved query time by ~78% (from ~58.65ms to ~12.74ms for 50k records in SQLite).
**Action:** Ensure frequently filtered columns like `caregiver_id` in `PatientModel` (and `patient_id` in `MedicationModel` and `AppointmentModel`) are indexed.
