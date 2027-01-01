# Environment verification script

check_python_environment.py compares installed Python distributions with the recorded Python 3.13 verification environment. Its output is an actual check only when invoked; the version snapshot is not a hashed lockfile or evidence of an installation.

**Maintenance:** Update on an intentionally verified environment snapshot or a demonstrated validator issue, not merely because a newer dependency exists.

## Governing references

- [Pinned environment](../requirements-python313.txt)
- [Verification contract](../docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md)

## Retained contents

- [check_python_environment.py](check_python_environment.py)
