---
name: leangres-release
description: Release a leangres module to the Bazel registry, or move one module's pin to a new release of another. Use when a version bump, tag or registry entry is involved.
---

# Release a leangres module

Pushing a tag and publishing a registry entry cannot be undone. Prepare everything, then get the
maintainer's go-ahead before step 4.

## Order

Release from the bottom of the graph up. A module pins only published versions.

```
sqlast, pgcatalog  →  pgast, pgquery  →  pgmigrate
```

## Steps

1. Raise `version` in `MODULE.bazel`. Use `<pg_major>.<pg_minor>.<patch>`, and plain semver for `sqlast`. Most changes move only the patch number.
2. Add a `CHANGELOG.md` entry that says what changed, what breaks, and which limits remain.
3. Merge the pull request with CI green.
4. Tag the merge commit `v<version>` and push the tag.
5. In a checkout of `tomato-bazel/bazel-registry`:

   ```sh
   bazel run //tools/rels:rels -- release --repo leangres/<module> --version <version> --registry-root "$PWD"
   bazel run //:readme.write
   bazel test //...
   ```

6. Open a pull request there. It should only add files under `modules/<module>/<version>/`, extend that module's `metadata.json`, and update the generated README.
7. After it merges, move the pin in each dependent module in its own pull request.

## Rules

- Never edit or reformat an existing registry entry. Its checksum is in consumers' lockfiles.
- If a release is wrong, publish the next patch version.
- A change that breaks an exhaustive match in a consumer is a breaking change. Name the constructor in the changelog.
