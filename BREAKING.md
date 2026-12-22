# Breaking Changes

This is a comprehensive list of the breaking changes introduced in the major version releases. Until version 1.0.0, breaking changes are introduced in minor version releases.

## Versions

- [Version 0.5.x](#version-05x)
- [Version 0.4.x](#version-04x)
- [Version 0.3.x](#version-03x)
- [Version 0.2.x](#version-02x)

## Version 0.5.x

### Webhook Event Names

The event names of a webhook have a new form. The API no longer takes the old names.

| Before                   | Now                      |
| ------------------------ | ------------------------ |
| `app_build_created`      | `app_build.created`      |
| `app_deployment_created` | `app_deployment.created` |
| `job_created`            | `job.created`            |
| `job_finished`           | `job.finished`           |

```diff
- client.apps.webhooks.create(app_id, name="CI", url="https://example.com/webhook", events=["job_finished"])
+ client.apps.webhooks.create(app_id, name="CI", url="https://example.com/webhook", events=["job.finished"])
```

### Removed `enabled` and `format` Parameters

`webhooks.update()` no longer takes `enabled` and `format`. Use `webhooks.enable()` and `webhooks.disable()` to turn a webhook on and off. The format of a webhook cannot change after the webhook is created.

`AppWebhook.enabled` has been removed. `AppWebhook.disabled_at` holds the date on which a webhook was disabled, and it is `None` while the webhook is enabled.

```diff
- client.apps.webhooks.update(app_id, webhook_id, enabled=False)
+ client.apps.webhooks.disable(app_id, webhook_id)
```

### `webhooks.update()` Returns `None`

`webhooks.update()` now returns `None`, because the API answers an update without a body. Use `webhooks.get()` to read the webhook after an update.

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
