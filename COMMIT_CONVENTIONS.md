# Commit Message Guidelines

This document defines the **standard commit message format** for the Blogify API project.

Following these rules ensures:

* Clean Git history
* Easier code reviews
* Automated changelogs
* Better collaboration across teams

---

## Commit Message Format

All commit messages **must follow this structure**:

```
<type>(<scope>): <short summary>
```

### Example

```
feat(auth): add JWT-based authentication
```

---

## Type (Required)

The **type** describes the purpose of the commit.

| Type       | When to Use                          |
| ---------- | ------------------------------------ |
| `feat`     | New feature                          |
| `fix`      | Bug fix                              |
| `chore`    | Maintenance, configs, tooling        |
| `docs`     | Documentation only changes           |
| `refactor` | Code changes with no behavior change |
| `perf`     | Performance improvements             |
| `test`     | Adding or updating tests             |
| `build`    | Build system or dependency changes   |
| `ci`       | CI/CD related changes                |
| `style`    | Formatting (no logic change)         |
| `revert`   | Reverting a previous commit          |

---

## Scope (Optional but Recommended)

The **scope** specifies *where* the change happened.

Examples:

* `auth`
* `users`
* `posts`
* `docker`
* `deps`
* `settings`
* `celery`
* `api`

### Example

```
fix(users): handle duplicate email registration
```

---

## Short Summary (Required)

Rules for the summary line:

* Use **imperative mood**

  * ✅ `add`, `fix`, `update`
  * ❌ `added`, `fixed`, `updated`
* Max **72 characters**
* No trailing period (`.`)
* Start with lowercase

### ✅ Good

```
feat(posts): add post like feature
```

### ❌ Bad

```
Added post like feature.
```

---

## Commit Message Examples

### New Feature

```
feat(blog): add comment support
```

### Bug Fix

```
fix(auth): prevent token reuse after logout
```

### Dependency Update

```
chore(deps): add django-filter and update lockfile
```

### Docker / Infrastructure

```
chore(docker): update local compose configuration
```

### Documentation

```
docs(readme): add local setup instructions
```

### Refactor

```
refactor(users): simplify user serializer logic
```

---

## Breaking Changes (Rare)

If a commit introduces a **breaking change**, add `!` after the type:

```
feat(api)!: change authentication response format
```

And describe the breaking change in the commit body.

---

## Commit Body (Optional)

Use the body for **context**, **reasoning**, or **migration steps**.

Example:

```
feat(auth): add refresh token rotation

- Improves security by invalidating old refresh tokens
- Requires frontend to update token refresh logic
```

---

## What NOT to Do

❌ Vague messages

```
update
fix bug
changes
```

❌ Multiple unrelated changes in one commit
❌ Mention file names only
❌ Mention ticket IDs without context

---

## One Commit = One Logical Change

Each commit should represent **one logical unit of work**.

Good:

* Add a feature
* Fix a bug
* Update dependencies

Bad:

* Feature + refactor + config changes together

---

## Recommended Workflow

1. Create a feature branch
2. Make small, focused commits
3. Follow commit conventions
4. Open a Pull Request
5. Squash only if required by team rules

---

## Enforcement (Recommended)

We strongly recommend enforcing these rules using:

* `pre-commit`
* `commitlint`
* GitHub PR reviews

---

## Summary

✔ Use Conventional Commits
✔ Be clear and consistent
✔ Write commits for humans
✔ Future you will thank you