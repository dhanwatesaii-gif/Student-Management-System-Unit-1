# Unit 1 — Technical documentation

## Architecture

`main.py` owns an in-memory list of student dictionaries and a small console menu; `validation.py` contains reusable numeric/grade rules.

## API/source map

Signatures below are extracted from the delivered source. Read the small named functions in the indicated file for the full implementation; source files themselves are included, not pasted as potentially stale copies.

### `main.py`

- `add_student(students, roll, name, department, semester, marks, present, total)` — See implementation and tests.
- `search_student(students, roll)` — See implementation and tests.
- `display_records(students, output=print)` — See implementation and tests.
- `main(input_fn=input, output=print)` — See implementation and tests.

### `validation.py`

- `text(value, label)` — See implementation and tests.
- `number(value, label, lower=0, upper=100)` — See implementation and tests.
- `integer(value, label, lower=0, upper=1000000)` — See implementation and tests.
- `calculate_average(marks)` — See implementation and tests.
- `calculate_grade(average)` — See implementation and tests.
- `attendance_percentage(present, total)` — See implementation and tests.
- `validate_date(value)` — See implementation and tests.

## Storage and data contracts

Units 1/2 keep data only in memory. Units 3–5 use `{"schema_version":1,"students":[...]}` with normalized roll keys reconstructed on load. Marks are a nonempty subject-to-number mapping; attendance is `{present,total}`. Text and CSV reports are exports, not the source of truth. Unit 2 has a distinct educational collection schema and is not automatically migrated into later snapshots.

## Developer workflow

Run tests from the repository root. Add a failing regression test before changing a validation or persistence rule. Avoid real student records in commits. Keep sample fixtures synthetic. The supplied GitHub Actions workflow runs unit tests on Python 3.11; it has not been executed remotely.

## Future enhancements

Institutional subject/credit policies, attendance dates, schema migration, database persistence, authentication/authorization, protected backups, multi-user transactions, import reconciliation, longitudinal analysis, and broader platform CI. No concurrency or production security guarantees are made.
