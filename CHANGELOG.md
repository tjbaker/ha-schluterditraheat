# Changelog

## [2.4.0](https://github.com/tjbaker/ha-schluterditraheat/compare/2.3.0...2.4.0) (2026-12-14)


### Features

* add a temperature sensor with long-term statistics ([#30](https://github.com/tjbaker/ha-schluterditraheat/issues/30)) ([1869541](https://github.com/tjbaker/ha-schluterditraheat/commit/18695415102338f447824dc77056ca787a3c381e))

## [2.3.0](https://github.com/tjbaker/ha-schluterditraheat/compare/2.2.1...2.3.0) (2026-12-04)


### Features

* require Home Assistant 2026.12 or later ([9e9bca6](https://github.com/tjbaker/ha-schluterditraheat/commit/9e9bca6c60caedc41b91547668de6581a0b3d608))


### Bug Fixes

* build config flow schemas with probatio ([9e9bca6](https://github.com/tjbaker/ha-schluterditraheat/commit/9e9bca6c60caedc41b91547668de6581a0b3d608))
* build DeviceInfo in one call instead of setting keys on it ([9e9bca6](https://github.com/tjbaker/ha-schluterditraheat/commit/9e9bca6c60caedc41b91547668de6581a0b3d608))
* register the refresh button through the shared entity base ([9e9bca6](https://github.com/tjbaker/ha-schluterditraheat/commit/9e9bca6c60caedc41b91547668de6581a0b3d608))
* share one re-login between requests that expire together ([29ad797](https://github.com/tjbaker/ha-schluterditraheat/commit/29ad7971484531cdd4ae48b8cb9090eeaf61a52c))
* stop transient re-login failures asking for a password ([29ad797](https://github.com/tjbaker/ha-schluterditraheat/commit/29ad7971484531cdd4ae48b8cb9090eeaf61a52c))
* treat USRBADLOGIN as rejected credentials ([29ad797](https://github.com/tjbaker/ha-schluterditraheat/commit/29ad7971484531cdd4ae48b8cb9090eeaf61a52c))
* use the native climate temperature members from Home Assistant 2026.12 ([9e9bca6](https://github.com/tjbaker/ha-schluterditraheat/commit/9e9bca6c60caedc41b91547668de6581a0b3d608))

## [2.2.1](https://github.com/tjbaker/ha-schluterditraheat/compare/2.2.0...2.2.1) (2026-10-02)


### Bug Fixes

* create the Home/Away select even if its first read fails ([141334d](https://github.com/tjbaker/ha-schluterditraheat/commit/141334dea03c51b50e1bebe1f6cd2bd6bb4ee10c))
* keep a poll's data when the Home/Away read hits a rate limit ([38ce4dd](https://github.com/tjbaker/ha-schluterditraheat/commit/38ce4dd99cb8e362e3ed8354f7e5fde72d295a82))
* re-read the thermostat when a preset change partly fails ([7a3e185](https://github.com/tjbaker/ha-schluterditraheat/commit/7a3e18564ade430956049ce5cffac435195e8863))

## [2.2.0](https://github.com/tjbaker/ha-schluterditraheat/compare/2.1.0...2.2.0) (2026-10-01)

### Upgrade notes

* **The thermostat entity no longer exposes `identifier`, `location_name` or `device_id` attributes.** They leaked the serial number and often a street address into history. The serial number is still on the device page. Templates reading these attributes will now get nothing ([#18](https://github.com/tjbaker/ha-schluterditraheat/issues/18)).
* **Choosing the *None* preset no longer turns heating on.** It used to switch an Off or Auto thermostat to Heat. Now it only clears an active preset ([#21](https://github.com/tjbaker/ha-schluterditraheat/issues/21)).
* **A new device appears for each home (location)**, holding its Home/Away setting and electricity price.
* Entity names now follow Home Assistant's language. Existing entity IDs don't change.

### Features

* **Away preset** on the thermostat, using the away setpoint from the Schluter app ([#21](https://github.com/tjbaker/ha-schluterditraheat/issues/21))
* **Home/Away for the whole home:** switch every thermostat at a location at once, like the Schluter app ([#22](https://github.com/tjbaker/ha-schluterditraheat/issues/22))
* **Thermostat settings, named as in the Schluter app:** Keypad, Backlight, Early start and Away setpoint ([#20](https://github.com/tjbaker/ha-schluterditraheat/issues/20), [#24](https://github.com/tjbaker/ha-schluterditraheat/issues/24))
* **Fault sensor** that turns on when the thermostat reports a fault code ([#22](https://github.com/tjbaker/ha-schluterditraheat/issues/22))
* **Energy dashboard:** about a month of history on first setup, and an **Electricity price** sensor from the Schluter app for cost tracking ([#19](https://github.com/tjbaker/ha-schluterditraheat/issues/19))
* **Repairs notice** when the Schluter account has too many active sessions ([#17](https://github.com/tjbaker/ha-schluterditraheat/issues/17))
* **Spanish and French** translations ([#23](https://github.com/tjbaker/ha-schluterditraheat/issues/23))

### Bug Fixes

* Preset changes rejected by Schluter now show a clear error instead of an unexpected one ([#18](https://github.com/tjbaker/ha-schluterditraheat/issues/18))

## [2.1.0](https://github.com/tjbaker/ha-schluterditraheat/compare/2.0.0...2.1.0) (2026-10-01)

### Features

* **Reconfigure:** update the saved Schluter password from **Settings → Devices & Services → Schluter DITRA-HEAT → ⋮ → Reconfigure**, without removing the integration ([#13](https://github.com/tjbaker/ha-schluterditraheat/issues/13))

### Bug Fixes

* **The setup dialog shows its text again:** it had no title, field labels or readable error messages because the integration shipped without translations ([#13](https://github.com/tjbaker/ha-schluterditraheat/issues/13))
* **Setup retries after an outage:** if Schluter's cloud or your network is unreachable when Home Assistant starts, the integration retries automatically instead of staying failed until reloaded ([#13](https://github.com/tjbaker/ha-schluterditraheat/issues/13))
* **The setpoint range comes from the thermostat:** setpoints above 32 °C now work on thermostats configured for warmer floors (upstream [#7](https://github.com/KevinFarrell/ha-schluterditraheat/issues/7)) ([#8](https://github.com/tjbaker/ha-schluterditraheat/issues/8))
* Re-entering your password names the account it's for, and adding an account that's already set up no longer signs in to Schluter ([#13](https://github.com/tjbaker/ha-schluterditraheat/issues/13))

## [2.0.0](https://github.com/tjbaker/ha-schluterditraheat/compare/8646962...2.0.0) (2026-10-01)

First release of the maintained fork of [KevinFarrell/ha-schluterditraheat](https://github.com/KevinFarrell/ha-schluterditraheat). It brings in the community pull requests that were waiting upstream, plus fixes found by testing on a DITRA-HEAT-E-RS1.

### Upgrade notes

* **Home Assistant 2026.9 or later is required.** HACS won't offer this update on older versions.
* **Switching from the upstream repo:** in HACS, replace the custom repository with `https://github.com/tjbaker/ha-schluterditraheat` and update. The integration domain and existing entity IDs are unchanged, so your automations and history carry over.
* **The default poll interval is now 5 minutes**, up from 60 seconds, at the cloud operator's (Sinopé's) request. Use the new **Refresh** button when you want current state immediately.

### Features

* **Energy dashboard:** hourly consumption is imported into long-term statistics, plus a **Power** sensor for live draw ([#4](https://github.com/KevinFarrell/ha-schluterditraheat/pull/4), @deviantintegral)
* **Refresh** button, and rate limiting driven by the cloud's response headers and error codes, including a pause when the daily request cap is reached ([#5](https://github.com/KevinFarrell/ha-schluterditraheat/pull/5), @deviantintegral)
* **Wi-Fi signal** sensor, plus model, firmware and hardware version on the device page ([#6](https://github.com/KevinFarrell/ha-schluterditraheat/pull/6), @deviantintegral)
* **Frost protection** preset ([#3](https://github.com/KevinFarrell/ha-schluterditraheat/pull/3), @mszilagyi)
* **Diagnostics** download with a health check that flags rate limits, session-limit errors, weak Wi-Fi, GFCI faults and offline thermostats ([#4](https://github.com/tjbaker/ha-schluterditraheat/issues/4)) ([26826d6](https://github.com/tjbaker/ha-schluterditraheat/commit/26826d6a27145595523e348abaa387353820a6f2))

### Bug Fixes

* **Heat mode turns the floor on again:** manual mode now sends `manual` instead of `autoBypass` (upstream issues [#2](https://github.com/KevinFarrell/ha-schluterditraheat/issues/2) and [#8](https://github.com/KevinFarrell/ha-schluterditraheat/issues/8); [#3](https://github.com/KevinFarrell/ha-schluterditraheat/pull/3), @mszilagyi)
* **No more "Too many active sessions" after restarts:** sessions are now logged out on shutdown, reload and failed setup, and hitting the session cap retries instead of asking for your password again ([#7](https://github.com/tjbaker/ha-schluterditraheat/issues/7)) ([584ed31](https://github.com/tjbaker/ha-schluterditraheat/commit/584ed3177428635fe17182ddd965d73d991b695f))
* The energy import pauses while the daily request cap is in force ([feb3baf](https://github.com/tjbaker/ha-schluterditraheat/commit/feb3bafd2e0bfa17bd0691781c6784727622f23b), @deviantintegral)
* The Power sensor reports the full load while heating rather than load × percentage, which matches how the heating cable actually switches ([b56c326](https://github.com/tjbaker/ha-schluterditraheat/commit/b56c326b56987b13b6746c5c0542087418f08a15), @deviantintegral)
* Energy statistics declare `mean_type` and `unit_class`, as Home Assistant requires from 2026.11 ([83be346](https://github.com/tjbaker/ha-schluterditraheat/commit/83be346a7a064ef8a2f73ad9dcc9461a80db7eb1), [35519b9](https://github.com/tjbaker/ha-schluterditraheat/commit/35519b9735655ee902ce54bdd578d9e0bd9a1a7a), @deviantintegral)
* Removed the deprecated `async-timeout` dependency
