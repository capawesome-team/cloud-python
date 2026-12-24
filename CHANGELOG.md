# Changelog

## [0.5.1](https://github.com/capawesome-team/cloud-python/compare/v0.5.0...v0.5.1) (2026-12-24)


### Features

* **build-presets:** add the build presets of an app ([#27](https://github.com/capawesome-team/cloud-python/issues/27)) ([edca250](https://github.com/capawesome-team/cloud-python/commit/edca2508d4404b13e5d7470ea49c1a4503ec143a))

## [0.5.0](https://github.com/capawesome-team/cloud-python/compare/v0.4.0...v0.5.0) (2026-12-22)


### ⚠ BREAKING CHANGES

* **webhooks:** Webhook event names have a new form, such as `job.finished` in place of `job_finished`. `webhooks.update()` returns `None` and no longer takes `enabled` and `format`. `AppWebhook.enabled` is replaced by `AppWebhook.disabled_at`.

### Features

* **audit-logs:** add the audit logs of an organization ([#25](https://github.com/capawesome-team/cloud-python/issues/25)) ([34493a7](https://github.com/capawesome-team/cloud-python/commit/34493a72a99b02904c4b76253eae3bbcbdb63ce9))
* **webhooks:** add deliveries and the enable, disable and test methods ([#24](https://github.com/capawesome-team/cloud-python/issues/24)) ([115c206](https://github.com/capawesome-team/cloud-python/commit/115c206469097fd49d1630bbe03a5faf0378b14b))

## [0.4.0](https://github.com/capawesome-team/cloud-python/compare/v0.3.2...v0.4.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* **license-keys:** `license_keys.create()` and `license_keys.update()` no longer take `package_ids`. `license_keys.list()` and `license_keys.get()` no longer take `relations`.

### Features

* **license-keys:** remove the package parameters ([#20](https://github.com/capawesome-team/cloud-python/issues/20)) ([2a40a99](https://github.com/capawesome-team/cloud-python/commit/2a40a99112e9d4216669c658e1c33b7960ce6e25))

## [0.3.2](https://github.com/capawesome-team/cloud-python/compare/v0.3.1...v0.3.2) (2026-11-23)


### Features

* **devices:** add probe ([#18](https://github.com/capawesome-team/cloud-python/issues/18)) ([3917bb5](https://github.com/capawesome-team/cloud-python/commit/3917bb5d4e3e24b29b24d9fca0b768382911a155))

## [0.3.1](https://github.com/capawesome-team/cloud-python/compare/v0.3.0...v0.3.1) (2026-11-18)


### Features

* send the X-Capawesome-Client header ([#16](https://github.com/capawesome-team/cloud-python/issues/16)) ([e0fbfc4](https://github.com/capawesome-team/cloud-python/commit/e0fbfc416322614850ee5fc1ec9f9f40ee005165))

## [0.3.0](https://github.com/capawesome-team/cloud-python/compare/v0.2.2...v0.3.0) (2026-10-23)


### ⚠ BREAKING CHANGES

* drop support for Python 3.9 ([#13](https://github.com/capawesome-team/cloud-python/issues/13))

### Miscellaneous Chores

* drop support for Python 3.9 ([#13](https://github.com/capawesome-team/cloud-python/issues/13)) ([8268978](https://github.com/capawesome-team/cloud-python/commit/826897867a9c4a270cebb6c1352a8550f6da5db7))

## [0.2.2](https://github.com/capawesome-team/cloud-python/compare/v0.2.1...v0.2.2) (2026-10-04)


### Features

* **automations:** support multiple channels ([#10](https://github.com/capawesome-team/cloud-python/issues/10)) ([2448cea](https://github.com/capawesome-team/cloud-python/commit/2448cea1ad1fd74a7cab8aaf83cfdd95da11a297))

## [0.2.1](https://github.com/capawesome-team/cloud-python/compare/v0.2.0...v0.2.1) (2026-10-01)


### Features

* **apps:** add `build_stack` to apps ([#8](https://github.com/capawesome-team/cloud-python/issues/8)) ([25b34a9](https://github.com/capawesome-team/cloud-python/commit/25b34a93a6302bf828ed6c97766a3c709f39ecc4))

## [0.2.0](https://github.com/capawesome-team/cloud-python/compare/v0.1.0...v0.2.0) (2026-10-01)


### ⚠ BREAKING CHANGES

* `jobs.logs()` returns `List[JobLog]` instead of `str`, and `apps.update()` no longer accepts `git_repository_url`.

### Features

* add organization resources ([#4](https://github.com/capawesome-team/cloud-python/issues/4)) ([17e0e7f](https://github.com/capawesome-team/cloud-python/commit/17e0e7fc3634fe7a6102e49ac3e52dab3be66ee2))
* sync app, job and user resources with the Node SDK ([#3](https://github.com/capawesome-team/cloud-python/issues/3)) ([11dcf07](https://github.com/capawesome-team/cloud-python/commit/11dcf07877c1631e0287b7a7152a52c176b7aa8c))


### Bug Fixes

* return parsed job logs and remove `git_repository_url` ([#5](https://github.com/capawesome-team/cloud-python/issues/5)) ([7306c46](https://github.com/capawesome-team/cloud-python/commit/7306c461e490a006a6fe0c15ee8d6f896b58686b))

## 0.1.0 (2026-06-02)

### Features

- add Capawesome Cloud Python SDK ([#1](https://github.com/capawesome-team/cloud-python/issues/1)) ([80d28ba](https://github.com/capawesome-team/cloud-python/commit/80d28ba519e5fcd98274410c3c76493768a581d3))
