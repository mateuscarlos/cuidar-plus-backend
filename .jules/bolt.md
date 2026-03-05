## 2026-02-13 - Missing Indexes on Foreign Keys
**Learning:** SQLAlchemy models often lacked `index=True` on ForeignKey columns, even if the database migration (Alembic) created the index. This creates a potential for schema drift if models are used to generate migrations in the future. Additionally, some Foreign Keys (like `ReportModel.generated_by`) were missing indexes entirely in both code and DB.
**Action:** When adding or reviewing models, always verify that `ForeignKey` columns have `index=True` unless there is a specific reason not to index them. Check both the model definition and the migration file.

## 2026-02-13 - Value Object String Cleaning Overhead
**Learning:** For short strings like CPFs and Phone numbers, using `re.sub(r'\D', '', value)` incurs significant overhead compared to `''.join(filter(str.isdecimal, value))`. Benchmarking showed `filter` is ~3x faster for these specific lengths.
**Action:** When extracting digits from short strings (like identifiers, phone numbers, zip codes) in frequently instantiated Value Objects, prefer `filter(str.isdecimal, ...)` over regex substitutions to minimize instantiation overhead. `str.isdecimal` should be used instead of `str.isdigit` because the latter matches superscript digits like `²` which are not decimal numbers and can cause errors during parsing.
