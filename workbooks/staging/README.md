# Staging

Review-pending workbook versions only. These files are not approved production releases.

- Use immutable versioned filenames; never overwrite a binary.
- The latest verified staging or released version is the starting point for the next edit.
- After an update is validated and read back from GitHub, enforce the maximum of 10 active versions per artifact across staging and releases combined.
- Promotion requires explicit owner approval. Move the same version to releases; do not keep duplicate binaries in both directories.
- See [workbook version and retention standard](../../docs/WORKBOOK_VERSION_RETENTION.md).
