# Breaking Changes

This is a comprehensive list of the breaking changes introduced in the major version releases. Until version 1.0.0, breaking changes are introduced in minor version releases.

## Versions

- [Version 0.4.x](#version-04x)
- [Version 0.3.x](#version-03x)
- [Version 0.2.x](#version-02x)

## Version 0.4.x

### Removed `package_ids` and `relations` Parameters

A license key no longer has packages of its own. It gives access to the Premium SDKs that its organization has selected on the Billing page of the Capawesome Cloud Console.

`license_keys.create()` and `license_keys.update()` no longer take `package_ids`. `license_keys.list()` and `license_keys.get()` no longer take `relations`.

```diff
- client.organizations.license_keys.create(organization_id, name="CI", package_ids=["..."])
+ client.organizations.license_keys.create(organization_id, name="CI")
```

## Version 0.3.x

### Python 3.10 Required

Support for Python 3.9 has been removed, as it reached end of life in October 2025. Python 3.10 or later is now required.

## Version 0.2.x

### Job Logs

`jobs.logs()` now returns a list of `JobLog` models (with `number`, `payload` and `timestamp`) instead of the raw response text.

```diff
- print(client.jobs.logs(job_id))
+ for log in client.jobs.logs(job_id):
+     print(log.payload)
```

### Removed `git_repository_url` Parameter

The `git_repository_url` parameter has been removed from `apps.update()` as the API no longer supports it and ignored the value. Use `apps.repository.set()` to link an app to a Git repository instead.

```diff
- client.apps.update(app_id, git_repository_url="https://github.com/owner/name")
+ client.apps.repository.set(app_id, git_connection_id=git_connection_id, path="owner/name")
```
