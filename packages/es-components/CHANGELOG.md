# Change Log

All notable changes to this project will be documented in this file.
See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.

## [21.16.2](https://github.com/WTW-IM/es-components/compare/v21.16.2-pre-prod.0...v21.16.2) (2026-12-31)

**Note:** Version bump only for package es-components

## [21.16.2-pre-prod.0](https://github.com/WTW-IM/es-components/compare/v21.16.1...v21.16.2-pre-prod.0) (2026-12-28)

**Note:** Version bump only for package es-components

## [21.16.1](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.5...v21.16.1) (2026-12-16)

**Note:** Version bump only for package es-components

## [21.16.1-pre-prod.5](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.4...v21.16.1-pre-prod.5) (2026-12-14)

### Fix

- preserve shadow-root popup styling ([53d2d64](https://github.com/WTW-IM/es-components/commit/53d2d6400d2680fb90c8d6ac95044034d8546255))

## [21.16.1-pre-prod.4](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.3...v21.16.1-pre-prod.4) (2026-12-11)

### Fix

- bundle createElement-based JSX runtime in UMD build ([031cb87](https://github.com/WTW-IM/es-components/commit/031cb8761b1bbdb6a3d1dbfd36a838b54b4a0a5b))

## [21.16.1-pre-prod.3](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.2...v21.16.1-pre-prod.3) (2026-12-11)

### Docs

- group React migration guides ([96954a8](https://github.com/WTW-IM/es-components/commit/96954a872b872239cadfaeb21d2af98dcee2b086))

### Fix

- adapt DatePicker, Tooltip, and Popup to react-datepicker v9 and floating-ui 0.27 ([c942676](https://github.com/WTW-IM/es-components/commit/c942676a5d2ebbdb2b750414bcb00c481e2ed416))
- eliminate remaining findDOMNode consumers (react-transition-group, react-overlays) ([e4a63ff](https://github.com/WTW-IM/es-components/commit/e4a63ffeb78e287fc1648cf391d397f8a42aa7d1))
- finalize React 19 upgrade changes ([116db7e](https://github.com/WTW-IM/es-components/commit/116db7e42ec368d399629624e23306acd043340c))
- make es-components lib/cjs output resolvable by strict ESM loaders ([eeab0d5](https://github.com/WTW-IM/es-components/commit/eeab0d53b0c95d78a6ca28e38f945ba90cf91fb9))
- remove defaultProps from base primitive components (batch A) ([a67d9ee](https://github.com/WTW-IM/es-components/commit/a67d9ee6ba287e919bb9026fd99c365782505390))
- remove defaultProps from containers batch B (Drawer, Fieldset, Form, Heading) ([03e54ea](https://github.com/WTW-IM/es-components/commit/03e54eaf3a926b4151a4e416a24f5e802da0d948))
- remove defaultProps from containers batch C (Table, Tab, Tooltip, misc) ([0a22d3c](https://github.com/WTW-IM/es-components/commit/0a22d3ca966420c61fc774efa2240fd975f9db1a))
- remove defaultProps from controls batch D (AdditionalHelp, Dropdown, Textbox) ([ee67fdf](https://github.com/WTW-IM/es-components/commit/ee67fdf124d2af1951d53b1057824fa4e823528f))
- remove defaultProps from patterns/navigation batch E (final defaultProps batch) ([0e0afe8](https://github.com/WTW-IM/es-components/commit/0e0afe809f5263a7ec6aa29d7327f5828fa768a7))
- remove stale react-overlays webpack transpile include in styleguide.config.js ([9d74b10](https://github.com/WTW-IM/es-components/commit/9d74b10366166af16dfd855dba958cced0ecf1a4))
- resolve ESLint errors in InputBase component ([8bdf24b](https://github.com/WTW-IM/es-components/commit/8bdf24b9c1163d713caab34533bfac30b5c55857))
- resolve pre-existing react-hooks/refs lint errors blocking CI ([c9700a2](https://github.com/WTW-IM/es-components/commit/c9700a2383466fb61bc9545dc05007ccd67cc313))
- resolve React 19 JSX.IntrinsicElements typing regression ([098bf2e](https://github.com/WTW-IM/es-components/commit/098bf2e43a9183c4a6f1dc44879b68ae8818daf1))
- resolve remaining ESLint errors in files touched by the React 19 upgrade ([9b03675](https://github.com/WTW-IM/es-components/commit/9b03675f14ba2e630683fb9abd0b904f35fc5fa5))
- resolve styled component prop type errors in InputBase ([89315a4](https://github.com/WTW-IM/es-components/commit/89315a4f2b1f534da63740b50bf7ec0c54016f1c))
- resolve TypeScript errors from React 19 upgrade ([71d5b38](https://github.com/WTW-IM/es-components/commit/71d5b38324e784b636b4b19134671dff921c7639))
- revert stale styled-components peerDependency range to ^6 ([22f7607](https://github.com/WTW-IM/es-components/commit/22f76073f652c1357e07c5e7a1c25d4724489c69)), closes [#920](https://github.com/WTW-IM/es-components/issues/920) [#920](https://github.com/WTW-IM/es-components/issues/920)
- un-skip Drawer/Popover Cypress tests, fix dev-server overlay ([8c63fa2](https://github.com/WTW-IM/es-components/commit/8c63fa2ef0f8ed056e4cf6718e507ad289db9f64))
- wrap process in parenthesis in webpack DefinePlugin ([49ec8cb](https://github.com/WTW-IM/es-components/commit/49ec8cbf35805ad3b989b29e6deee90844c2e7bb))
- wrap process in parenthesis in webpack DefinePlugin ([5e29554](https://github.com/WTW-IM/es-components/commit/5e2955471fc70efa7568e20b8ebedfb2966efeba))

### Upgrade

- bump react-datepicker 6->9 and date-fns 2->4 for React 19 ESM compat ([aa69413](https://github.com/WTW-IM/es-components/commit/aa69413d889cffa90e60936d820fd6e72e760fe8))
- upgrade to React v19 ([327f4ed](https://github.com/WTW-IM/es-components/commit/327f4ed5df1576da313f68c4f8108a09ac242ad8))

## [21.16.1-pre-prod.2](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.1...v21.16.1-pre-prod.2) (2026-11-06)

### Fix

- update yargs import to use the correct module path ([2e08169](https://github.com/WTW-IM/es-components/commit/2e081699749f0f0fc4e7f5c3062e2461a12ce881))

## [21.16.1-pre-prod.1](https://github.com/WTW-IM/es-components/compare/v21.16.1-pre-prod.0...v21.16.1-pre-prod.1) (2026-11-06)

### Fix

- add normalizeStyledGlobal to validate global.styled references in UMD wrapper ([9fa8ea1](https://github.com/WTW-IM/es-components/commit/9fa8ea1e20a6b98ae5301a8d1ba4f3676df06e0a))

## [21.16.1-pre-prod.0](https://github.com/WTW-IM/es-components/compare/v21.16.0...v21.16.1-pre-prod.0) (2026-05-21)

### Fix

- remove styled components v5 from package json (#920) ([69de641](https://github.com/WTW-IM/es-components/commit/69de6419ff9204a2bcd5af034c86d66ce890f2fe)), closes [#920](https://github.com/WTW-IM/es-components/issues/920)

# [21.16.0](https://github.com/WTW-IM/es-components/compare/v21.16.0-pre-prod.0...v21.16.0) (2026-04-14)

**Note:** Version bump only for package es-components

# [21.16.0-pre-prod.0](https://github.com/WTW-IM/es-components/compare/v21.15.2...v21.16.0-pre-prod.0) (2026-04-10)

### Fix

- updating contrast colours in sliding pane and progress tracker components ([45127c1](https://github.com/WTW-IM/es-components/commit/45127c13f7fafdcc577a27297c9f30eb84521d51))

### New

- updating star rating component to include new summary view ([128ca98](https://github.com/WTW-IM/es-components/commit/128ca989619127ca6debc3966371bab3765cca36))

## [21.15.2](https://github.com/WTW-IM/es-components/compare/v21.15.2-pre-prod.10...v21.15.2) (2026-03-02)

**Note:** Version bump only for package es-components

## [21.15.2-pre-prod.10](https://github.com/WTW-IM/es-components/compare/v21.15.2-pre-prod.9...v21.15.2-pre-prod.10) (2026-02-25)

### Fix

- ensuring npm packages have correct repository URL and casing ([2639d6d](https://github.com/WTW-IM/es-components/commit/2639d6d95b5951e4db0057748b6a72c9f94b3e0e))

## [21.15.2-pre-prod.9](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.8...v21.15.2-pre-prod.9) (2026-02-25)

### Build

- better error handling around failing icon setup ([459bb86](https://github.com/wtw-im/es-components/commit/459bb86435dd9d959b704167125517c02ed605e0))

## [21.15.2-pre-prod.8](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.8) (2026-02-25)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.3 ([bd702db](https://github.com/wtw-im/es-components/commit/bd702db975cc87673c02f0e0207ebf093cc7ad94))
- [skip ci][skip-release] v21.15.2-pre-prod.4 ([96d259e](https://github.com/wtw-im/es-components/commit/96d259e1ff574ade27fb9bed1736f9455fcfb230))
- [skip ci][skip-release] v21.15.2-pre-prod.5 ([18e57c1](https://github.com/wtw-im/es-components/commit/18e57c1684528f6c762a59ad3f19f06b4c8cb16d))
- [skip ci][skip-release] v21.15.2-pre-prod.6 ([3648ce2](https://github.com/wtw-im/es-components/commit/3648ce20a34c935837f9d80b66659d62c3db51e5))
- [skip ci][skip-release] v21.15.2-pre-prod.7 ([ffd5058](https://github.com/wtw-im/es-components/commit/ffd5058f4d0bd02457397d8b2d8d59a05c79dd11))
- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.7](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.7) (2026-02-25)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.3 ([bd702db](https://github.com/wtw-im/es-components/commit/bd702db975cc87673c02f0e0207ebf093cc7ad94))
- [skip ci][skip-release] v21.15.2-pre-prod.4 ([96d259e](https://github.com/wtw-im/es-components/commit/96d259e1ff574ade27fb9bed1736f9455fcfb230))
- [skip ci][skip-release] v21.15.2-pre-prod.5 ([18e57c1](https://github.com/wtw-im/es-components/commit/18e57c1684528f6c762a59ad3f19f06b4c8cb16d))
- [skip ci][skip-release] v21.15.2-pre-prod.6 ([3648ce2](https://github.com/wtw-im/es-components/commit/3648ce20a34c935837f9d80b66659d62c3db51e5))
- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.6](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.6) (2026-02-25)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.3 ([bd702db](https://github.com/wtw-im/es-components/commit/bd702db975cc87673c02f0e0207ebf093cc7ad94))
- [skip ci][skip-release] v21.15.2-pre-prod.4 ([96d259e](https://github.com/wtw-im/es-components/commit/96d259e1ff574ade27fb9bed1736f9455fcfb230))
- [skip ci][skip-release] v21.15.2-pre-prod.5 ([18e57c1](https://github.com/wtw-im/es-components/commit/18e57c1684528f6c762a59ad3f19f06b4c8cb16d))
- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.5](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.5) (2026-02-25)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.3 ([bd702db](https://github.com/wtw-im/es-components/commit/bd702db975cc87673c02f0e0207ebf093cc7ad94))
- [skip ci][skip-release] v21.15.2-pre-prod.4 ([96d259e](https://github.com/wtw-im/es-components/commit/96d259e1ff574ade27fb9bed1736f9455fcfb230))
- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.4](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.4) (2026-02-24)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.3 ([bd702db](https://github.com/wtw-im/es-components/commit/bd702db975cc87673c02f0e0207ebf093cc7ad94))
- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.3](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.2...v21.15.2-pre-prod.3) (2026-02-24)

### Build

- fix Cypress working-directory path in CI workflow (#901) ([2ef7284](https://github.com/wtw-im/es-components/commit/2ef7284bdff6e969cdf6b54ad62d81338c0add8e)), closes [#901](https://github.com/wtw-im/es-components/issues/901)

## [21.15.2-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.15.2-pre-prod.1...v21.15.2-pre-prod.2) (2026-02-24)

**Note:** Version bump only for package es-components

## [21.15.2-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.15.1...v21.15.2-pre-prod.1) (2025-03-27)

### Build

- [skip ci][skip-release] v21.15.2-pre-prod.0 ([7a08377](https://github.com/wtw-im/es-components/commit/7a08377e4ce718d899280260084d484add05cf29))
- fixing snapshots after dependency updates ([8569902](https://github.com/wtw-im/es-components/commit/85699023bbce1fd488c0130baca8d5f29e39bec7))

### Fix

- ensuring html type matches react expectations ([de3c697](https://github.com/wtw-im/es-components/commit/de3c697a0668b7a0969a312d6a7a876bfe0141d6))

## [21.15.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.15.1...v21.15.2-pre-prod.0) (2025-03-27)

### Build

- fixing snapshots after dependency updates ([8569902](https://github.com/wtw-im/es-components/commit/85699023bbce1fd488c0130baca8d5f29e39bec7))

## [21.15.1](https://github.com/wtw-im/es-components/compare/v21.15.1-pre-prod.0...v21.15.1) (2025-03-14)

**Note:** Version bump only for package es-components

## [21.15.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.15.0...v21.15.1-pre-prod.0) (2025-02-28)

### Fix

- clearing react warnings about forwarded props in Menu and NavigationItem ([7c6ee3a](https://github.com/wtw-im/es-components/commit/7c6ee3ab9960299a4b49859df370d109163d433c))
- clearing react warnings about forwarded props in Textbox and Datepicker ([e6f0c72](https://github.com/wtw-im/es-components/commit/e6f0c72454ed977c5094469f7c0ea7840565b637))
- clearing warnings about forwarded and defaultProps in CheckboxGroup ([e5ba910](https://github.com/wtw-im/es-components/commit/e5ba91043f387759530e2ef339ff970eb3734ed2))
- clearing warnings about forwarded and defaultProps in Popover, DropdownButton, ModalHeader ([a66c01a](https://github.com/wtw-im/es-components/commit/a66c01aa5ccc255dfe743303865c6bf3ec068b53))
- ensuring exposed types are not private in Modal ([2928592](https://github.com/wtw-im/es-components/commit/2928592a518a2da09577c0fbe01c5af91cfc9749))
- ensuring monthNames are consistent in defaultProps ([435ab8e](https://github.com/wtw-im/es-components/commit/435ab8e989c8f00cc1e7c0719fe105f0a1f220ec))
- fixing peer dependencies syntax for styled-components ([5e0b4d8](https://github.com/wtw-im/es-components/commit/5e0b4d8952ac19431c5e8166155bcf889ebc4063))

### Update

- adding support for styled-components@6 ([daedabd](https://github.com/wtw-im/es-components/commit/daedabdc772865ee62b69dd1db78775e739f1992))

# [21.15.0](https://github.com/wtw-im/es-components/compare/v21.15.0-pre-prod.2...v21.15.0) (2025-02-14)

**Note:** Version bump only for package es-components

# [21.15.0-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.15.0-pre-prod.1...v21.15.0-pre-prod.2) (2025-02-06)

### Fix

- ensuring children of DateInput retain their id attributes ([a95c3a9](https://github.com/wtw-im/es-components/commit/a95c3a9f1bb76865dcd9540d00ef73621641521c))

# [21.15.0-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.15.0-pre-prod.0...v21.15.0-pre-prod.1) (2025-02-05)

### Fix

- ensuring change doesn't trigger immediately ([4d1f051](https://github.com/wtw-im/es-components/commit/4d1f05141f72e7b5f0952c56f4b917c8f443d020))
- ensuring month has correct default value ([977b73c](https://github.com/wtw-im/es-components/commit/977b73c78cdb679626ab26dbbfb23f2ecac84da4))

# [21.15.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.14.4...v21.15.0-pre-prod.0) (2025-02-05)

### Fix

- correct defaultDay usage in day input component ([a36e336](https://github.com/wtw-im/es-components/commit/a36e336275c8cf0735fb4c500521566a470b838b))

### New

- allowing monthValues to be passed along with monthNames ([f85b733](https://github.com/wtw-im/es-components/commit/f85b7331f3ced96e3e34cc31de937a5eb1932e4e))

### Update

- changes to date input control to allow for default day functionality ([5d05809](https://github.com/wtw-im/es-components/commit/5d0580993f9cdab76b646f148d2cf3d8cfb0ec03))
- enhance date input control to support default day functionality for child components ([5793fdc](https://github.com/wtw-im/es-components/commit/5793fdc075640c28b6cfa220d1e29ab333dd1b24))
- refine event handling in Day component for improved type safety ([406794c](https://github.com/wtw-im/es-components/commit/406794cf663482bc4b971d6b120c03d21e08304b))

## [21.14.4](https://github.com/wtw-im/es-components/compare/v21.14.4-pre-prod.0...v21.14.4) (2025-01-28)

**Note:** Version bump only for package es-components

## [21.14.4-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.14.3...v21.14.4-pre-prod.0) (2025-01-27)

### Fix

- ensuring types paths are correct in exported package ([7033cd7](https://github.com/wtw-im/es-components/commit/7033cd7b0c000e02d9e0f0390f2179abb5f49320))

## [21.14.3](https://github.com/wtw-im/es-components/compare/v21.14.3-pre-prod.0...v21.14.3) (2024-12-12)

**Note:** Version bump only for package es-components

## [21.14.3-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.14.2...v21.14.3-pre-prod.0) (2024-11-22)

### Fix

- clarifying types in useMonitoringHooks ([78b4d30](https://github.com/wtw-im/es-components/commit/78b4d305926cee25891fb5f431f686e7986af5da))
- enhance DateInput component layout and improve Year input change handler ([ae334df](https://github.com/wtw-im/es-components/commit/ae334df213460724d76984efa3e5c49254437016))

### Update

- update ESLint config and improve type definitions in DateInput and Year components ([bdce10b](https://github.com/wtw-im/es-components/commit/bdce10b041432a4c444f99c9d5f9cb5505ab6517))

## [21.14.2](https://github.com/wtw-im/es-components/compare/v21.14.2-pre-prod.0...v21.14.2) (2024-11-20)

**Note:** Version bump only for package es-components

## [21.14.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.14.1...v21.14.2-pre-prod.0) (2024-11-20)

### Build

- updating eslint to latest w/ flat config ([129dc21](https://github.com/wtw-im/es-components/commit/129dc2141ea0052800fe3eac58820a0747392fb5))
- using React.createElement for JSX ([de2b7fd](https://github.com/wtw-im/es-components/commit/de2b7fd0c8b68456cb6671ed0d881e44213ff4ba))

### Fix

- ensuring we don't have warnings from withLoadingStateWhileRunning ([cffe753](https://github.com/wtw-im/es-components/commit/cffe7538edcc3b9dbcf56d53e6aff1a3970b5ab2))

## [21.14.1](https://github.com/wtw-im/es-components/compare/v21.14.1-pre-prod.2...v21.14.1) (2024-11-12)

**Note:** Version bump only for package es-components

## [21.14.1-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.14.1-pre-prod.1...v21.14.1-pre-prod.2) (2024-11-11)

### Build

- fixing json attributes ([f6e7578](https://github.com/wtw-im/es-components/commit/f6e75783daafd0d743f5e5dea8c168f5a4071ad8))

## [21.14.1-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.14.0...v21.14.1-pre-prod.1) (2024-11-11)

### Build

- [skip ci][skip-release] v21.14.1-pre-prod.0 ([87617d7](https://github.com/wtw-im/es-components/commit/87617d7ecce428100a40ec6763aefae1ea8d6e54))
- linting against files changed from base_ref ([c6c82ac](https://github.com/wtw-im/es-components/commit/c6c82ac83382ce07e49f6848a4ba537fa5b92c8d))
- removing Darrken as a CODEOWNER ([7fac1c3](https://github.com/wtw-im/es-components/commit/7fac1c356b0ea6edb04572d16274c40b4de16b4d))

### Fix

- fixing tests after TS upgrade; removing some defaultProps ([1b68968](https://github.com/wtw-im/es-components/commit/1b68968f8cd63dc9200b35497b2137229321deb8))

## [21.14.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.14.0...v21.14.1-pre-prod.0) (2024-11-11)

### Build

- linting against files changed from base_ref ([c6c82ac](https://github.com/wtw-im/es-components/commit/c6c82ac83382ce07e49f6848a4ba537fa5b92c8d))
- removing Darrken as a CODEOWNER ([7fac1c3](https://github.com/wtw-im/es-components/commit/7fac1c356b0ea6edb04572d16274c40b4de16b4d))

### Fix

- fixing tests after TS upgrade; removing some defaultProps ([1b68968](https://github.com/wtw-im/es-components/commit/1b68968f8cd63dc9200b35497b2137229321deb8))

# [21.14.0](https://github.com/wtw-im/es-components/compare/v21.14.0-pre-prod.0...v21.14.0) (2024-10-09)

**Note:** Version bump only for package es-components

# [21.14.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.5...v21.14.0-pre-prod.0) (2024-10-08)

### Docs

- add accessibility instructions around tabpanel and tablist usage ([968ef98](https://github.com/wtw-im/es-components/commit/968ef9840dbbf9f14ae85e56a6c2ee6c1d83813c))

### Fix

- add role and aria-selected attributes to Navigation items ([8a5eac6](https://github.com/wtw-im/es-components/commit/8a5eac6cff2e27f8ce1a2f90b7e6075e9d7f13b2))

### New

- add role and aria-selected attributes to Navigation items ([66616f9](https://github.com/wtw-im/es-components/commit/66616f9f138d3d481b8aefba7668ff813c5f4706))
- add role and aria-selected attributes to Navigation items for accessibility ([d17dd6b](https://github.com/wtw-im/es-components/commit/d17dd6bd34f6d0e57825ddd4bfc2fff5f1bc1448))

## [21.13.5](https://github.com/wtw-im/es-components/compare/v21.13.5-pre-prod.0...v21.13.5) (2024-09-24)

**Note:** Version bump only for package es-components

## [21.13.5-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.4...v21.13.5-pre-prod.0) (2024-09-23)

### Fix

- ensuring types are packaged in es-components ([dad1d6c](https://github.com/wtw-im/es-components/commit/dad1d6cf2bc781e45e5cae57f9795c360e59380e))

## [21.13.4](https://github.com/wtw-im/es-components/compare/v21.13.4-pre-prod.1...v21.13.4) (2024-09-13)

**Note:** Version bump only for package es-components

## [21.13.4-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.13.4-pre-prod.0...v21.13.4-pre-prod.1) (2024-09-13)

### Fix

- updating to @im-open/react-text-mask to fix issues with Web Components ([782d87a](https://github.com/wtw-im/es-components/commit/782d87abafaab13d537d156792d4c68a1de47e61))

### Update

- including MaskedInputProps in MaskedTextboxProps ([67edd64](https://github.com/wtw-im/es-components/commit/67edd64382566260089514ca1bdbc3a0aa434239))

## [21.13.4-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.3...v21.13.4-pre-prod.0) (2024-08-27)

### Fix

- removed unnecessary aria-labels from dateinputs ([83c9c90](https://github.com/wtw-im/es-components/commit/83c9c901758a1f9e977d7a758acd999fa2235bfd))

## [21.13.3](https://github.com/wtw-im/es-components/compare/v21.13.3-pre-prod.1...v21.13.3) (2024-08-14)

**Note:** Version bump only for package es-components

## [21.13.3-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.13.3-pre-prod.0...v21.13.3-pre-prod.1) (2024-08-14)

### Docs

- fix container listing for icons ([b8dacf4](https://github.com/wtw-im/es-components/commit/b8dacf4dd35c13f7de0df1d6247311d281690bc2))

## [21.13.3-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.2...v21.13.3-pre-prod.0) (2024-07-09)

**Note:** Version bump only for package es-components

## [21.13.2](https://github.com/wtw-im/es-components/compare/v21.13.1...v21.13.2) (2024-07-09)

**Note:** Version bump only for package es-components

## [21.13.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.1...v21.13.2-pre-prod.0) (2024-07-02)

### Fix

- button styles to keep format as an anchor ([b6af5b1](https://github.com/wtw-im/es-components/commit/b6af5b167d2d2119f27b91b8aad39fda15e72c0c))
- update OutlineButton to include forwardedAs prop ([d4ad207](https://github.com/wtw-im/es-components/commit/d4ad207645d565840ef257de4781c6f817d5fe72))

## [21.13.1](https://github.com/wtw-im/es-components/compare/v21.13.1-pre-prod.1...v21.13.1) (2024-06-26)

**Note:** Version bump only for package es-components

## [21.13.1-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.13.1-pre-prod.0...v21.13.1-pre-prod.1) (2024-06-25)

### Fix

- overflow in outlinebutton (#844) ([b880257](https://github.com/wtw-im/es-components/commit/b88025707cb8c521adca40d4fe2b6b68008d8db5)), closes [#844](https://github.com/wtw-im/es-components/issues/844)

## [21.13.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.13.0...v21.13.1-pre-prod.0) (2024-06-19)

### Fix

- changing outline button to a styled component of button ([92b97f5](https://github.com/wtw-im/es-components/commit/92b97f5ba867fe5646a651993a68e43c021127f7))
- removing OutlineButton non-color related styles ([7571f4b](https://github.com/wtw-im/es-components/commit/7571f4b333ba56ce823166a8720452b1d29e4b8e))

# [21.13.0](https://github.com/wtw-im/es-components/compare/v21.13.0-pre-prod.1...v21.13.0) (2024-03-20)

**Note:** Version bump only for package es-components

# [21.13.0-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.13.0-pre-prod.0...v21.13.0-pre-prod.1) (2024-03-15)

### Build

- fixing types declaration in package.json ([2b2b8cc](https://github.com/wtw-im/es-components/commit/2b2b8cc7463ad966adbbceb746ea903a296f1244))

# [21.13.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.12.0...v21.13.0-pre-prod.0) (2024-03-12)

### Build

- adding start-localtest to es-components options ([890783d](https://github.com/wtw-im/es-components/commit/890783dc42cb10b3c7323ed258a8e82a3c811934))

### New

- using icon styles from Icon in StatusTracker ([b4cbf5e](https://github.com/wtw-im/es-components/commit/b4cbf5e44a2a37baa85fa480b62268fd83fb3257))

# [21.12.0](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.7...v21.12.0) (2024-03-06)

**Note:** Version bump only for package es-components

# [21.12.0-pre-prod.7](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.6...v21.12.0-pre-prod.7) (2024-03-01)

### Fix

- alternative close button in Popover component ([3770688](https://github.com/wtw-im/es-components/commit/3770688ae34aac8f008db295777563c16676ef30))

# [21.12.0-pre-prod.6](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.5...v21.12.0-pre-prod.6) (2024-02-28)

### Fix

- ensuring StyleReset doesn't break setting base font ([d182bf0](https://github.com/wtw-im/es-components/commit/d182bf06a2af5999f97422ee655f01c1cae61085))

# [21.12.0-pre-prod.5](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.4...v21.12.0-pre-prod.5) (2024-02-28)

### Fix

- getting the theme at top css level in global button styles ([811ed85](https://github.com/wtw-im/es-components/commit/811ed853311b35c5cec3c40b3490ba471d9e6586))

# [21.12.0-pre-prod.4](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.3...v21.12.0-pre-prod.4) (2024-02-28)

### Fix

- adding a buttons escape hatch for older es-components instances ([0c03bbf](https://github.com/wtw-im/es-components/commit/0c03bbffe9413e6bd85ec72db9cc3302012295ab))
- ensuring baseFontFace has an escape hatch ([67c3c6f](https://github.com/wtw-im/es-components/commit/67c3c6fc130bcf9351dcb01c6c84a36f204cab21))

# [21.12.0-pre-prod.3](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.2...v21.12.0-pre-prod.3) (2024-02-28)

### Fix

- ensuring we never target es-components buttons with global styles ([68603f5](https://github.com/wtw-im/es-components/commit/68603f5bc3b6d40d841f75e5396bde98c83ae143))
- moving global style theme check to css call ([0297e60](https://github.com/wtw-im/es-components/commit/0297e60f3ad42c7f3accd9389dad9e4506e9154f))

# [21.12.0-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.1...v21.12.0-pre-prod.2) (2024-02-27)

### Fix

- fixing global style exports ([b20142f](https://github.com/wtw-im/es-components/commit/b20142f0b224d06d4a74faafe8f0799f8fc409f5))

# [21.12.0-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.12.0-pre-prod.0...v21.12.0-pre-prod.1) (2024-02-27)

### Fix

- ensuring we don't fail on button styles for old themes ([0348bd4](https://github.com/wtw-im/es-components/commit/0348bd4e5764be184fa32b5999ac0fd4a1edf064))

# [21.12.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.5...v21.12.0-pre-prod.0) (2024-02-26)

### Build

- ensuring all tests pass ([d699344](https://github.com/wtw-im/es-components/commit/d699344a7c5942939d1db2c01f9c93b0e01326ec))

### Fix

- ensuring we have correct path for Global styles in index ([8f6a219](https://github.com/wtw-im/es-components/commit/8f6a2196be5bf8c4806b2f4972715595a2f24fcf))

### New

- adding GlobalStyleDefaults; making them default in StyleReset ([c892427](https://github.com/wtw-im/es-components/commit/c892427552c082a50c07fa0a56a41ee4dfe0d031))
- adding Link and Heading styles in global CSS ([d4a9421](https://github.com/wtw-im/es-components/commit/d4a94213d67c5ab8d715aa0999b995fb7a23189f))
- finishing Heading styles in Global CSS ([23e4db3](https://github.com/wtw-im/es-components/commit/23e4db3ad1a8f1da10f8cf233a27e42c1a456d51))
- setting up button styles in Global Styles; adding example ([4f48877](https://github.com/wtw-im/es-components/commit/4f48877f17cec3a7cf66cea552813cd7c5ed0833))
- setting up input styles in global styles ([75060d5](https://github.com/wtw-im/es-components/commit/75060d58cd9ebd7d2348cc3ec6f2c893170f6f68))
- setting up select styles in global styles ([288ddc0](https://github.com/wtw-im/es-components/commit/288ddc0bfc8ed9f223810f88db9621ccfef842f3))

### Update

- ensuring border radii stay consistent in buttons ([a70e545](https://github.com/wtw-im/es-components/commit/a70e545331695e6a06b4fb689ce2ecf593d5f413))
- slight refactor in global styles ([2c07cdf](https://github.com/wtw-im/es-components/commit/2c07cdf7b1c39971eecd77a1ea92c70b82db541b))

### Upgrade

- upgrading to latest react-datepicker ([5007f10](https://github.com/wtw-im/es-components/commit/5007f1072303d6813accc9e04eed281b911786e1))

## [21.11.5](https://github.com/wtw-im/es-components/compare/v21.11.5-pre-prod.0...v21.11.5) (2024-02-12)

**Note:** Version bump only for package es-components

## [21.11.5-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.4...v21.11.5-pre-prod.0) (2024-02-09)

### Fix

- icon context ([5a01304](https://github.com/wtw-im/es-components/commit/5a01304452de49bcd662e9d4bd4a0ce254875549))

## [21.11.4](https://github.com/wtw-im/es-components/compare/v21.11.4-pre-prod.0...v21.11.4) (2024-01-30)

**Note:** Version bump only for package es-components

## [21.11.4-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.3...v21.11.4-pre-prod.0) (2024-01-26)

### Update

- allow modal header level alteration ([6111466](https://github.com/wtw-im/es-components/commit/611146641b50090cb7043a34933a6bbd1f3bb85b))

## [21.11.3](https://github.com/wtw-im/es-components/compare/v21.11.3-pre-prod.1...v21.11.3) (2024-01-18)

**Note:** Version bump only for package es-components

## [21.11.3-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.11.3-pre-prod.0...v21.11.3-pre-prod.1) (2024-01-09)

### Fix

- removing warning message of popover in console ([cb5be71](https://github.com/wtw-im/es-components/commit/cb5be71b8a03800529432aed0122a4f2c3d38f21))

### Update

- properly handling multiple children passed to Fade ([99f4cd1](https://github.com/wtw-im/es-components/commit/99f4cd1d98eeb607cd8dda16c7aaeebb96f9055d))

## [21.11.3-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.2...v21.11.3-pre-prod.0) (2023-11-08)

### Docs

- update docs adding new v5 grid and utils ([d5c0231](https://github.com/wtw-im/es-components/commit/d5c0231253168cac564ea1ce03bccd7962d74048))

### Fix

- utilities link ([866c602](https://github.com/wtw-im/es-components/commit/866c602fbac2f9ddd76bda3127b89677476ad212))

## [21.11.2](https://github.com/wtw-im/es-components/compare/v21.11.2-pre-prod.0...v21.11.2) (2023-11-03)

**Note:** Version bump only for package es-components

## [21.11.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.1...v21.11.2-pre-prod.0) (2023-11-02)

### Fix

- fixing AnswerGroup after RadioGroup context update ([27c0052](https://github.com/wtw-im/es-components/commit/27c0052d8437eb096b7d89b5d4d6b385cf0e222e))

## [21.11.1](https://github.com/wtw-im/es-components/compare/v21.11.1-pre-prod.0...v21.11.1) (2023-11-02)

**Note:** Version bump only for package es-components

## [21.11.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.11.0...v21.11.1-pre-prod.0) (2023-10-31)

### Fix

- adding core-js as prod dependency and ensuring process doesn't fail in browser ([763ce04](https://github.com/wtw-im/es-components/commit/763ce04511a722fac4fa9fb812075d09d5e29f95))
- ensuring process doesn't fail in browser in all cases ([389c7d0](https://github.com/wtw-im/es-components/commit/389c7d0e60ba0bd78af08b0fa19580581d858d8a))
- fixing undefined check in process banner ([93ba579](https://github.com/wtw-im/es-components/commit/93ba579088f0a864d6962da93d85aaa4c256b556))
- typechecking process lookups so we don't fail in any env ([e17fdd9](https://github.com/wtw-im/es-components/commit/e17fdd95b57821d053fbdeb149415e76d4b3fcd1))

# [21.11.0](https://github.com/wtw-im/es-components/compare/v21.11.0-pre-prod.0...v21.11.0) (2023-10-09)

**Note:** Version bump only for package es-components

# [21.11.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.10.0...v21.11.0-pre-prod.0) (2023-10-03)

### New

- added SelectionDrawer component ([0d7cde2](https://github.com/wtw-im/es-components/commit/0d7cde22d4311ebe8131f9f7403905d104a8b551))
- adding disableAll on SelectionDrawer ([080d9e5](https://github.com/wtw-im/es-components/commit/080d9e5c87eb5f7a1d70115131f2dcebcb1f5292))
- adding SelectionDrawer tests; updating SelectionDrawer.Item opener element to button ([f17549b](https://github.com/wtw-im/es-components/commit/f17549b06acf315311e6b37c1df546631a65cf0d))
- adding SelectionDrawer.Item docs ([124fa71](https://github.com/wtw-im/es-components/commit/124fa7194ceaf0c5e95cd800294c31d7813230d1))
- documenting SelectionDrawer top-level functionality ([8ec4b2b](https://github.com/wtw-im/es-components/commit/8ec4b2b163f579c592a6d7207eb60b59a7eeb0f2))
- fixing up header container styles ([6027c5d](https://github.com/wtw-im/es-components/commit/6027c5d222ba1ec62fdfc52ff1649e9f840ab0c0))
- fixing up SelectionDrawer alignment properties ([7f0bb9a](https://github.com/wtw-im/es-components/commit/7f0bb9ad2516e21ad37eddf34d9e563c9e762f9f))
- using Checkboxes and RadioButtons in SelectionDrawer ([012704d](https://github.com/wtw-im/es-components/commit/012704df26bfac5b815faec211a3a2c821c10146))
- using validationState from all levels ([19a4ce0](https://github.com/wtw-im/es-components/commit/19a4ce0ccc850126b46f1e18fcf3f33e02dc5975))
- utilizing selection colors for SelectionDrawer border ([edef7f9](https://github.com/wtw-im/es-components/commit/edef7f94e817eb557b6e40f8d0ef5bd37daa2906))

### Update

- adding 'disabled' to the colors list ([db0d038](https://github.com/wtw-im/es-components/commit/db0d03887ae90ffc6714bc6bd46341edfe641ed8))
- using the same coloration for checkboxes as radio buttons ([bc947a0](https://github.com/wtw-im/es-components/commit/bc947a03be68a82b31fa1d3243dd2fe35e90f4b7))

# [21.10.0](https://github.com/wtw-im/es-components/compare/v21.10.0-pre-prod.1...v21.10.0) (2023-09-22)

**Note:** Version bump only for package es-components

# [21.10.0-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.10.0-pre-prod.0...v21.10.0-pre-prod.1) (2023-09-15)

### Fix

- fixing Notification anchor and button colors ([47d2932](https://github.com/wtw-im/es-components/commit/47d2932b2dba1b06f9d42881eda0837b61f46be1))

# [21.10.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.9.1-pre-prod.0...v21.10.0-pre-prod.0) (2023-09-12)

### New

- add a wrapper to checkboxDisplay and radioDisplay ([31111a7](https://github.com/wtw-im/es-components/commit/31111a7e825316256da53d6cf8a5e3de33430510))

### Update

- simplifying CheckAllBox with displayClassName work ([1d94066](https://github.com/wtw-im/es-components/commit/1d94066812a13e4671aea6496dc5c094c424df57))
- simplifying checkbox input wrapping ([aeb8e47](https://github.com/wtw-im/es-components/commit/aeb8e479259bf7bbb2b2522dd18aff2c6a0912e0))
- simplifying radio button input wrapping ([625dd09](https://github.com/wtw-im/es-components/commit/625dd09836f5944af07538e04c74b181e8c03d10))

## [21.9.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.9.0...v21.9.1-pre-prod.0) (2023-09-08)

### Fix

- correcting children type on SlidingPane ([2ef72fb](https://github.com/wtw-im/es-components/commit/2ef72fba5596703b4b724db9366db1793fda887b))
- correcting overlayStyles and contentStyles types for SlidingPane ([7df2838](https://github.com/wtw-im/es-components/commit/7df28383d1e66f7af9d9804d15f3df7f1ad687bc))

# [21.9.0](https://github.com/wtw-im/es-components/compare/v21.9.0-pre-prod.4...v21.9.0) (2023-09-08)

**Note:** Version bump only for package es-components

# [21.9.0-pre-prod.4](https://github.com/wtw-im/es-components/compare/v21.9.0-pre-prod.3...v21.9.0-pre-prod.4) (2023-09-05)

### Update

- creating useMonitoringHooks to replace propsRef ([b4882a4](https://github.com/wtw-im/es-components/commit/b4882a4089a6978aad2de3abf209287d2fbb0ea3))

# [21.9.0-pre-prod.3](https://github.com/wtw-im/es-components/compare/v21.9.0-pre-prod.2...v21.9.0-pre-prod.3) (2023-08-31)

### Fix

- ensuring css prop works ([e68d019](https://github.com/wtw-im/es-components/commit/e68d01935fd1951dd273b4eb65773c3a4651d165))
- ensuring ProgressTracker steps are appropriately clickable ([b1a997b](https://github.com/wtw-im/es-components/commit/b1a997bd911f115fcd2ba1c738962cbee73c06f0))
- ensuring we don't get in render loops from passed functions ([86578c7](https://github.com/wtw-im/es-components/commit/86578c793d96dd715aa9fc87b02213425b1cd492))
- ensuring we don't jump to focus on Popover open ([07b0d8a](https://github.com/wtw-im/es-components/commit/07b0d8afedc1fca9293adbc4f095be3c5610f9bd))
- fixing Tooltip color (and handling prop types better) ([02225f7](https://github.com/wtw-im/es-components/commit/02225f73618b43142b8404fc57c9b72118229efb))
- using optional chaining to function calls instead of noop fallback ([29cf199](https://github.com/wtw-im/es-components/commit/29cf1993a3adfad9bd25c9115be3a6d2cd9571b7))

# [21.9.0-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.9.0-pre-prod.1...v21.9.0-pre-prod.2) (2023-08-24)

### Build

- correcting theme main files ([46cefc1](https://github.com/wtw-im/es-components/commit/46cefc1e24567bd24681fa0b25cc569d5997539e))
- correcting theme main files ([ff1aee6](https://github.com/wtw-im/es-components/commit/ff1aee682e13b5d71f98525c4b34087d234d71ce))
- ensuring all packages function downstream ([2e64bc5](https://github.com/wtw-im/es-components/commit/2e64bc5c7375f9397c3334e71052d37c044a3161))
- ensuring we build docs with the correct rollup config ([e261803](https://github.com/wtw-im/es-components/commit/e2618039f22a66bef045094c26cdb1fd382ebd8c))
- fix docs generation to work with tsx files ([7c8b628](https://github.com/wtw-im/es-components/commit/7c8b628165312ce7c554a24f7c71609696c5cb16))
- fixing eslint for tests ([6f191f6](https://github.com/wtw-im/es-components/commit/6f191f6f12edcf8ddef2ff7e76662a4bc6366c32))
- getting lint working again ([fd6206f](https://github.com/wtw-im/es-components/commit/fd6206fb91c758f1866b215fc95061a4b0cb858a))
- moving jest config to root folder ([777b324](https://github.com/wtw-im/es-components/commit/777b324680f8d38148d0d53eaa9e80811bc6066c))
- removing https for dev server ([731cfcb](https://github.com/wtw-im/es-components/commit/731cfcb2e4c7c983db2ccde5d23b8fd7b5622ef0))
- simple typescript output and build improvements ([9eba4ad](https://github.com/wtw-im/es-components/commit/9eba4ad5c2acc63fb392722503d45c6d574d20c6))
- solidifying referenced packages in tsconfig ([4eb52fc](https://github.com/wtw-im/es-components/commit/4eb52fc96a7f3a16d0abbc6a800a4cc489fe3b36))
- support ts files in es-components build script ([91cdef5](https://github.com/wtw-im/es-components/commit/91cdef5d1a9ce9fe9b18461bdddfd048e609ee3a))
- updating to npm workspaces ([416a3b6](https://github.com/wtw-im/es-components/commit/416a3b638037f4479818eb9f2883764ad2bdb648))
- updating types to match pre-prod ([863856f](https://github.com/wtw-im/es-components/commit/863856f2250b1f2c07729f2d6aa14a539aaad576))

### Docs

- converting SkeletonTile example to Typescript ([59a194a](https://github.com/wtw-im/es-components/commit/59a194ae783636f211d9e6fa9e953c1f90fd0335))

### Fix

- allowing for optional useMountedOnlyState initial value ([0c0fb2b](https://github.com/wtw-im/es-components/commit/0c0fb2b329eaaae4d22c8fbd7a3fd3bcfc5bd260))
- allowing ReactNode for InlineMessage text ([b47b39c](https://github.com/wtw-im/es-components/commit/b47b39c662959ebeedde36362bb5a91eafd365eb))
- better working with local deps ([e9447f2](https://github.com/wtw-im/es-components/commit/e9447f24f658c4959c15ca27650531ff1b6cc2f0))
- correct css and size prop of FullColorIcon ([a5fa2bd](https://github.com/wtw-im/es-components/commit/a5fa2bd24480a11b0115e65f258dd3678aa031a8))
- correcting onActiveKeysChanged parameter type ([5661f0a](https://github.com/wtw-im/es-components/commit/5661f0a5ddbd829bfae5f408f29127e88b9bafaf))
- ensure Styleguide playground code updates work ([ca2aca2](https://github.com/wtw-im/es-components/commit/ca2aca254d2ca26c921a8e719ee5cfbe1edaad53))
- ensuring all deps and peer deps are properly externalized ([23d718d](https://github.com/wtw-im/es-components/commit/23d718d4c551e0cd78cb4aadb6c378337cc70235))
- ensuring cjs bundle correctly handles styled-components downstream ([9de8370](https://github.com/wtw-im/es-components/commit/9de83708ea021e0806e387182672a21f67883826))
- ensuring cypress starts and runs under https ([d7c88ef](https://github.com/wtw-im/es-components/commit/d7c88ef27cc8179018161ee3954d511b263427ee))
- ensuring disabled nav elements don't click ([8d1b472](https://github.com/wtw-im/es-components/commit/8d1b4728d5f6467dbdb1eaeab4fae1877fcbb38a))
- ensuring HorizontalScrollWrapper has correct children calculations ([aec18e9](https://github.com/wtw-im/es-components/commit/aec18e971f8bd2f5f429a90ee72c53aa842d8215))
- ensuring node_modules imports work downstream ([ee008dc](https://github.com/wtw-im/es-components/commit/ee008dc52b9c7dd232e3dde460b0f612947b24c5))
- ensuring RadioGroup checked is always correctly controlled or uncontrolled ([bad8d54](https://github.com/wtw-im/es-components/commit/bad8d54b29c9c2eb0c334e838977bea97f3e3bee))
- ensuring RadioGroup children are always 'controlled' ([93cbdba](https://github.com/wtw-im/es-components/commit/93cbdba4ef27725f63c9677381393873399b6e32))
- ensuring tests pass with Button updates ([b140fec](https://github.com/wtw-im/es-components/commit/b140fec720cf305b87d1b53a4e4d5cb965887155))
- ensuring TS works in all projects ([ff18d8c](https://github.com/wtw-im/es-components/commit/ff18d8c9e871ceacd7ae6679cd77de7ba1aa209f))
- ensuring we allow react@17 dowsntream ([798702f](https://github.com/wtw-im/es-components/commit/798702f4e1c009b48c5d4c0f8e5b96fa4fae4c61))
- ensuring we don't fail on missing 'process' ([3b8c874](https://github.com/wtw-im/es-components/commit/3b8c874fab50203d352dee36951448c7cee93d88))
- ensuring we don't fail on missing 'process' in bundles ([1d082f3](https://github.com/wtw-im/es-components/commit/1d082f351ae5b59807a714e9e9ebd61015767d53))
- ensuring we don't fail on missing 'process' in tests ([2231c96](https://github.com/wtw-im/es-components/commit/2231c96536ec8c30c6c371782f718691a79aa1e9))
- ensuring we don't focus when Popover closes on scroll ([346e418](https://github.com/wtw-im/es-components/commit/346e41877082bc252f9f46f464a4a88165b2d4a9))
- ensuring we don't have typescript errors on rollup build ([b6346f7](https://github.com/wtw-im/es-components/commit/b6346f73b34573a0d7147ec15c0463e81f1f95a8))
- ensuring we have necessary global types downstream ([1bd26b7](https://github.com/wtw-im/es-components/commit/1bd26b7c6a9b967e1742202f2ae14cab214bf26d))
- fixing lint errors ([66b58fa](https://github.com/wtw-im/es-components/commit/66b58fa78c444436ee0082d8701bd818b2aedeea))
- fixing Modal styles ([0c0180b](https://github.com/wtw-im/es-components/commit/0c0180bc7659d9149751deabcb3ad77722dde0b1))
- fixing some types after package updates ([447a87e](https://github.com/wtw-im/es-components/commit/447a87e0051b39f683491a66b921c632dea7b139))
- getting tests passing after rebase ([f5b2ad9](https://github.com/wtw-im/es-components/commit/f5b2ad9f39cec8e37f66adc804958d0bd5fc358a))
- getting tests working again ([edd7092](https://github.com/wtw-im/es-components/commit/edd709223a5eb50645e265cf4323c17217ac2a37))
- making globals a real TS file (rather than a definition file) ([88ec969](https://github.com/wtw-im/es-components/commit/88ec969bc0d69ee9f501648f7c669be401f2192c))
- making scrolling buttons work with keyboard on HorizontalScrollWrapper ([6e99a7e](https://github.com/wtw-im/es-components/commit/6e99a7ed1ec581f6d0b3c6a66975f0e1068df251))
- marginally improve radio button when zooming ([78db87a](https://github.com/wtw-im/es-components/commit/78db87adbe4dd23dcac405fcda61701db509baa6)), closes [#762](https://github.com/wtw-im/es-components/issues/762)
- truly allowing for optional useMountedOnlyState initial value ([9e83d53](https://github.com/wtw-im/es-components/commit/9e83d53386fcbbffb40a5403a3ed2fb22e21f74e))
- using BaseNotification component over useNotification ([ef2a15a](https://github.com/wtw-im/es-components/commit/ef2a15a35d41ce6efdf1483dd03d95338ac5487b))
- using fieldset and legend instead of div elements ([e5c1e5a](https://github.com/wtw-im/es-components/commit/e5c1e5aee08900ec3cef6437be046743dbef111b))

### New

- adding es-components-shared-types as a local npm package ([12e7c58](https://github.com/wtw-im/es-components/commit/12e7c58a7ea40dc9376e7f559fdb92a2c092af1c))
- convert Drawer to TS ([b914833](https://github.com/wtw-im/es-components/commit/b914833f654d8512bb317f4adc55fdae4d6523a3))
- convert FullColorIcon to typescript ([a09273c](https://github.com/wtw-im/es-components/commit/a09273c90dcfb22bdbd188f13ece87a778030674))
- convert Heading to TS ([8f00968](https://github.com/wtw-im/es-components/commit/8f009682f29fc63c5ba70f40da07b9c127d32234))
- convert Icon to typescript ([7cdbf0f](https://github.com/wtw-im/es-components/commit/7cdbf0f42dca9d118b732c4b75eac6bcd96a6c55))
- convert IconContext to typescript ([f3f00e0](https://github.com/wtw-im/es-components/commit/f3f00e028bc8748aec7b39dcb76a85da996887fe))
- convert LightNotification component to typeScript ([4d57615](https://github.com/wtw-im/es-components/commit/4d5761552aed2cc2b3891c47a77e4cd4fced1204))
- convert Menu component to typeScript ([733a31a](https://github.com/wtw-im/es-components/commit/733a31ad8c491cb8f09b84bba8c24346cc8c7c9e))
- convert Message module to typeScript ([ba1ee85](https://github.com/wtw-im/es-components/commit/ba1ee856282ddc2cdd6a9e7393e95db69144857f))
- convert MessageNotification to typeScript ([952b49b](https://github.com/wtw-im/es-components/commit/952b49bba59f62fea81b65c637564594b3bfc8dc))
- convert MessageNotification to typeScript ([8972196](https://github.com/wtw-im/es-components/commit/8972196fef027530a4c6969111812ec0b9486085))
- convert Modal component to typeScript ([e4133f2](https://github.com/wtw-im/es-components/commit/e4133f27650d97f599a49ed5a03370725781130b))
- convert Prompt module to typeScript ([9db65dd](https://github.com/wtw-im/es-components/commit/9db65dd3a106c5448790b3f19b40cd2a4a0cf1f9))
- convert SlidingPane module to typeScript ([cdf16df](https://github.com/wtw-im/es-components/commit/cdf16dfbce81fb877e2467d6fa91879d692f3d9c))
- convert Spinner to typescript ([6323dfe](https://github.com/wtw-im/es-components/commit/6323dfe0f95781b5e0a45778bfa048910a610e62))
- convert StripedContainer module to typeScript ([d4c62fc](https://github.com/wtw-im/es-components/commit/d4c62fc538403741cb4a68cbddfcabe139e9bb26))
- converting ActionButton to typescript ([15f5f79](https://github.com/wtw-im/es-components/commit/15f5f79f0cf935c14c522cafe9f3f945b0a6ccea))
- converting Anchor, HorizontalNav, and SideNav to Typescript ([5262c27](https://github.com/wtw-im/es-components/commit/5262c27fa5a373114699c08452f3a96bf3e67e26))
- converting AnswerGroup to Typescript ([a22cac5](https://github.com/wtw-im/es-components/commit/a22cac5bb7ae3dcab0625f45531d25cf94f709e1))
- converting Banner to Typescript ([269aafe](https://github.com/wtw-im/es-components/commit/269aafea32d18c42681a043dc0a0c2fc943db32e))
- converting Button to typescript ([eeedac9](https://github.com/wtw-im/es-components/commit/eeedac9b408e4c798ed57d282728a04079af1911))
- converting Control to Typescript ([1d73064](https://github.com/wtw-im/es-components/commit/1d7306418a6183d41da2f5f40842156d57acec34))
- converting DropdownButton to Typescript ([7efc2a1](https://github.com/wtw-im/es-components/commit/7efc2a1a69747e97414396175c7878fa53bf0d71))
- converting Fieldset to typescript ([a57bb4b](https://github.com/wtw-im/es-components/commit/a57bb4ba5866c184d6334444f51c830dcf5ad992))
- converting HorizontalScrollWrapper to typescript ([43d2db8](https://github.com/wtw-im/es-components/commit/43d2db8f25febcd5bcbb44d9fcc1e80c7f4f8536))
- converting HorizontalScrollWrapper to using regular scrolling ([d0b1803](https://github.com/wtw-im/es-components/commit/d0b18037e8b7745550b71b14bff4e971ca19137f))
- converting IconButton to Typescript ([c2b9237](https://github.com/wtw-im/es-components/commit/c2b9237dcbdc70b5094cff3e754c3e9369fe4b50))
- converting isParseableDate to Typescript ([f0cb34e](https://github.com/wtw-im/es-components/commit/f0cb34eebffd94ddc98221e84230e69f1dd632de))
- converting isValidEmail to Typescript ([b1a94db](https://github.com/wtw-im/es-components/commit/b1a94db2464f377b183831c01bb4c2e1495b6895))
- converting OutlineButton to Typescript ([ebe6df8](https://github.com/wtw-im/es-components/commit/ebe6df828338905823ab5bf9c780d61573a8f452))
- converting Popover to typescript ([e789023](https://github.com/wtw-im/es-components/commit/e789023860a576ea3d6241d05b5a37140ed0d85d))
- converting prop-validators to Typescript ([da1753c](https://github.com/wtw-im/es-components/commit/da1753c206f7b5e6fdc4eb1d768f409ae14ca67f))
- converting Styleguide components to Typescript ([27e8728](https://github.com/wtw-im/es-components/commit/27e872867508561bfba5b4ca827bcad369f0f626))
- converting TabPanel to Typescript ([1705cfe](https://github.com/wtw-im/es-components/commit/1705cfe1efdb6b6ae9300d854b77a668fc4dcced))
- converting ToggleButton to Typescript ([da28b88](https://github.com/wtw-im/es-components/commit/da28b88d12a1c1d477d501a14beeee1833ca67cb))
- converting Tooltip to typescript ([11daa26](https://github.com/wtw-im/es-components/commit/11daa2687d7e9499345de3126900ed99eb7e6bf6))
- converting Tooltip to use floating-ui over popper ([c47d5b2](https://github.com/wtw-im/es-components/commit/c47d5b2f768071e4333e1f7af37de33fedd16e3a))
- converting useDisableBodyScroll to Typescript ([7c6b696](https://github.com/wtw-im/es-components/commit/7c6b6961eab3285b69760bb72291d253c9e9526e))
- converting withLoadingStateWhileRunning to Typescript ([09d3431](https://github.com/wtw-im/es-components/commit/09d34310c0cd0227476cf41083fa86133901cd42))
- converting withWindowSize to Typescript ([05219a5](https://github.com/wtw-im/es-components/commit/05219a52e4f554335ce942184a1fc05a1ca52363))
- forwarding ref for Form ([fcedd96](https://github.com/wtw-im/es-components/commit/fcedd96d80dd4befdd0a48f31ace51ba4bf5e9c4))
- loading IconNames on build ([bedf533](https://github.com/wtw-im/es-components/commit/bedf533c9c4670de050e68c15fcce27c3783dc30))
- update AdditionalHelp component to typeScript ([aab9cd4](https://github.com/wtw-im/es-components/commit/aab9cd4c89e62282d1316058793e2a8a65f52280))
- update CallsToAction component to typeScript ([d7f9341](https://github.com/wtw-im/es-components/commit/d7f93417c05c1f9cbc5b57d103a81bd1285f1e35))
- update RadioGroup component to typeScript ([c80663d](https://github.com/wtw-im/es-components/commit/c80663ddc7335afbe4b4274716a8b07ccd26bf8b))
- update Table component to typeScript ([5d152a5](https://github.com/wtw-im/es-components/commit/5d152a5c06a21b806e8ee03503fc140cc83c6a81))
- updating Breadcrumb to Typescript ([bbb7f98](https://github.com/wtw-im/es-components/commit/bbb7f98267cee37d9cad9b7bca54c33f20e726a9))
- updating Checkbox to Typescript ([a6090a9](https://github.com/wtw-im/es-components/commit/a6090a964239fad2a73f52c2742ee22d9160acfa))
- updating CheckboxGroup to Typescript ([6fe14fb](https://github.com/wtw-im/es-components/commit/6fe14fbb3fbd60de241183ed84776e995bd4f83e))
- updating DateInput to Typescript ([dfe86b9](https://github.com/wtw-im/es-components/commit/dfe86b96ebfb8f568f384d47dd073833a534981c))
- updating DatePicker to Typescript ([96ff25e](https://github.com/wtw-im/es-components/commit/96ff25ed57baa437b8858b38f5515843f3bcffd9))
- updating Dropdown to Typescript ([a7246af](https://github.com/wtw-im/es-components/commit/a7246afe64f431484606f5d8c2f0c2b8d6f3797f))
- updating full-color-icons page to Typescript ([d285141](https://github.com/wtw-im/es-components/commit/d28514181d0fd018262153efbc8a735fc83dfaca))
- updating Incrementer to Typescript ([177db2b](https://github.com/wtw-im/es-components/commit/177db2b27d9d1188893f57006d00757d8cd5ad93))
- updating LoadingSkeleton to Typescript ([cb6857d](https://github.com/wtw-im/es-components/commit/cb6857d4013683d45e501d9068aa264ad4d550aa))
- updating MaskedTextbox to Typescript ([f23d30a](https://github.com/wtw-im/es-components/commit/f23d30ad7270909c2758136408c627bae14adc05))
- updating ProgressTracker to Typescript ([ae01733](https://github.com/wtw-im/es-components/commit/ae017334f93f93a104f543e7ac344eaba11f7d63))
- updating screenReaderOnly to Typescript ([ed2368c](https://github.com/wtw-im/es-components/commit/ed2368caa50ddd9a87342347740dc6b258e628e0))
- updating StarRating to Typescript ([b365aa2](https://github.com/wtw-im/es-components/commit/b365aa29078bad603350b94cbebadd9da7eb2c4f))
- updating StatusTracker to Typescript ([74cfd83](https://github.com/wtw-im/es-components/commit/74cfd83e4f048b3d7c8822094769bd395cb18944))
- updating Switch to Typescript ([14cf256](https://github.com/wtw-im/es-components/commit/14cf256d7977d78587346fa7db708f2a16bb7848))
- updating Textarea to Typescript ([ce8672a](https://github.com/wtw-im/es-components/commit/ce8672af134d752c7c69dca8c3723524d23e5563))
- updating Textbox to Typescript ([c615af3](https://github.com/wtw-im/es-components/commit/c615af3f2d3970b367ec2f9fab193d90fb537219))
- updating wtw-legacy-theme to typescript ([57f6a62](https://github.com/wtw-im/es-components/commit/57f6a625e97172df24837052dcbda5a01ab643cd))

### Update

- adding used typescript types to dependencies rather than devDependencies ([7ebd652](https://github.com/wtw-im/es-components/commit/7ebd6526e0876918fbaf63fc0d14bfb45e7e4c98))
- ensuring we don't calculate icon styles too often ([dd80ce1](https://github.com/wtw-im/es-components/commit/dd80ce193559815dd4167a5ace653a8e971de2ce))
- exporting build-utils/jest to help with setting jest up downstream ([c03d253](https://github.com/wtw-im/es-components/commit/c03d253dee7867471e3b946a12d0ca5a45cbe37f))
- fixes after rebase ([d6ba3f5](https://github.com/wtw-im/es-components/commit/d6ba3f53ca52dafc680941bffc83e029f5834d52))
- forwarding refs for a few exported components ([8bad923](https://github.com/wtw-im/es-components/commit/8bad923336ac4e312bf77e6877210d45bc326874))
- forwarding refs for all Notifications ([77f9033](https://github.com/wtw-im/es-components/commit/77f9033ea633f13be13af1a595c2b2b395e8c1c2))
- forwarding refs for Drawer ([f08159b](https://github.com/wtw-im/es-components/commit/f08159bf7924931aee15c0cac74092fbb4d75206))
- forwarding refs for Menu ([b731a95](https://github.com/wtw-im/es-components/commit/b731a9522125c5c77a4e812857bc73f9fbb31c84))
- forwarding refs for Message; other fixes ([f212ceb](https://github.com/wtw-im/es-components/commit/f212ceb86cac818b3916cda5b734d70e4d323439))
- forwarding refs for Prompt ([2f12a01](https://github.com/wtw-im/es-components/commit/2f12a01ae9dea088390445ec95c0032598ecdc98))
- forwarding refs for remaining exported components ([35764d8](https://github.com/wtw-im/es-components/commit/35764d89cc74c00eb8c53bcf7dded4687bef66ce))
- forwarding refs for ResponsiveTable and HorizontalScrollWrapper ([79bd3f9](https://github.com/wtw-im/es-components/commit/79bd3f9c4b96843780aaba35f70ad54823c7edc8))
- getting all Toooltip tests to pass ([86c3518](https://github.com/wtw-im/es-components/commit/86c351816f89ddae383465772aa38cb2f5faa218))
- mocking ResizeObserver in jest helper ([8637722](https://github.com/wtw-im/es-components/commit/86377229ba218ad4ae81144e6c1e810d5d277e3c))
- simplifying StripedContainer ([1e19e0b](https://github.com/wtw-im/es-components/commit/1e19e0b29a148ea2b73cc01b3d219f37a1fec35b))
- some optimizing around useTopZIndex ([93e82b2](https://github.com/wtw-im/es-components/commit/93e82b25e4361c07d0ee1e5ba0d7294a569eefdd))
- updating generateAlphaName tests to Typescript ([f081250](https://github.com/wtw-im/es-components/commit/f08125004943abade8614b6fd309cdf990fc0e42))
- updating popper to v2 props ([3ddca5c](https://github.com/wtw-im/es-components/commit/3ddca5c47874089b3b918fa6aa2d4d42c935a38d))
- updating useWindowWidth tests to Typescript ([5561e92](https://github.com/wtw-im/es-components/commit/5561e9278ec156d419d5cbe534f214636ebb630a))
- using a naive calculation for getTopZIndex in tests ([a1cf037](https://github.com/wtw-im/es-components/commit/a1cf037bfd61f2cee619125741b51394802ad805))
- using Button props for LinkButton typescript ([846214b](https://github.com/wtw-im/es-components/commit/846214b2342a26d02052e66f51e703938606c5df))
- using floating-ui instead of Popper ([71343e5](https://github.com/wtw-im/es-components/commit/71343e5c01a36dd7da8751de676787ccd87813f5))
- using require for jest helper ([fc8f5e2](https://github.com/wtw-im/es-components/commit/fc8f5e2ca7417a561da1f51a198fea269ae0b616))
- using rewire to override useTopZIndex for tests ([d465060](https://github.com/wtw-im/es-components/commit/d4650604ede72907359cb45fd46ae5bd018e13db))
- using viabenefits.com for static assets in prod build ([da6225d](https://github.com/wtw-im/es-components/commit/da6225d57b17767f90e990024c30248f31bc33ee))

### Upgrade

- correcting all npm audit and failing dependency issues ([598ae10](https://github.com/wtw-im/es-components/commit/598ae10116e4929d7a8591d2174e5f9ad1bb225f))
- removing lodash; ensuring no errors on build ([b4a9e13](https://github.com/wtw-im/es-components/commit/b4a9e138d98f2332a2790d4115cdccb7e5a4ee2c))
- updating packages to clear security concerns ([51594c2](https://github.com/wtw-im/es-components/commit/51594c26d0c603fc4f2209faf1a63c823eec0af1))

# [21.9.0-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.9.0-pre-prod.0...v21.9.0-pre-prod.1) (2023-05-30)

### Fix

- z-index for dropdown Button ([195e035](https://github.com/wtw-im/es-components/commit/195e0352aaf9df815fb8b180313bef463cb5f924))

### New

- overlaid elements always take top z-index ([80a7b1b](https://github.com/wtw-im/es-components/commit/80a7b1bec8d0ef2b9ccc6984ba29d18fc739c78c))

# [21.9.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.8.3...v21.9.0-pre-prod.0) (2023-05-30)

### New

- using :focus-visible instead of :focus for global focus styles ([eb64e26](https://github.com/wtw-im/es-components/commit/eb64e268662eb3dd38b564d5839ebe661b1b51a9))

## [21.8.3](https://github.com/wtw-im/es-components/compare/v21.8.3-pre-prod.0...v21.8.3) (2023-05-22)

**Note:** Version bump only for package es-components

## [21.8.3-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.8.2...v21.8.3-pre-prod.0) (2023-05-19)

### Update

- focusing popover content when opened, rather than esc links ([269aae4](https://github.com/wtw-im/es-components/commit/269aae413104e5938a51db91197da7e5e045e54d))

## [21.8.2](https://github.com/wtw-im/es-components/compare/v21.8.2-pre-prod.1...v21.8.2) (2023-05-10)

**Note:** Version bump only for package es-components

## [21.8.2-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.8.2-pre-prod.0...v21.8.2-pre-prod.1) (2023-05-10)

### Fix

- fixing css for OutlineButton ([6a92faf](https://github.com/wtw-im/es-components/commit/6a92fafae7c23d5a1d107ff6474d2f2dd2c1999a))

## [21.8.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.8.1...v21.8.2-pre-prod.0) (2023-05-09)

### Fix

- ensuring all @babel/runtime dependencies are not devDependencies ([5828aab](https://github.com/wtw-im/es-components/commit/5828aab3741d67bc550ff2676d69469d66c4f3ed))

## [21.8.1](https://github.com/wtw-im/es-components/compare/v21.8.1-pre-prod.0...v21.8.1) (2023-05-09)

**Note:** Version bump only for package es-components

## [21.8.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.8.0...v21.8.1-pre-prod.0) (2023-05-09)

### Fix

- fixing Modal props spread ([279612a](https://github.com/wtw-im/es-components/commit/279612a403369d76e9f7b05fbb6cfdd38d32cdb8))

# [21.8.0](https://github.com/wtw-im/es-components/compare/v21.8.0-pre-prod.0...v21.8.0) (2023-05-08)

**Note:** Version bump only for package es-components

# [21.8.0-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.7.2-pre-prod.0...v21.8.0-pre-prod.0) (2023-05-08)

### Fix

- correcting default validation state text color - fixes #751 ([7242000](https://github.com/wtw-im/es-components/commit/72420008d287d41ef4e361b60c42dd232acb021c)), closes [#751](https://github.com/wtw-im/es-components/issues/751)
- fixing spread for Dropdown defaults ([8d26ba7](https://github.com/wtw-im/es-components/commit/8d26ba7e3becf70a1ee550a107123b8c65b3a560))
- fixing spread for Popover defaults ([193967f](https://github.com/wtw-im/es-components/commit/193967f58e66288615b36fcfaef95ca6b4097042))

### New

- adding typescript declarations for es-components ([5c404ce](https://github.com/wtw-im/es-components/commit/5c404ce6fb1f2ecb1c2fa52332a7f3cc94a400d0))
- fixing forwarded types for proper propType generation ([71dd9f5](https://github.com/wtw-im/es-components/commit/71dd9f5debb2c08ffb535cb84d9e50e505bd6740))

### Update

- adding a couple of propTypes spreads ([ec5e8ae](https://github.com/wtw-im/es-components/commit/ec5e8ae867b1ed47cad1c899d215db238774862b))
- adding basic HTML attributes to propType declarations ([f509f6a](https://github.com/wtw-im/es-components/commit/f509f6af213ee3e5ef3cda6582fe0a0a2767ee31))
- ensuring all components type declarations receive children ([1e2a389](https://github.com/wtw-im/es-components/commit/1e2a389defe9e08d436a9a00b50ad757493e47c1))
- ensuring props have appropriate types ([6d17968](https://github.com/wtw-im/es-components/commit/6d17968e621f1be5a0418290f777156ebe9bd513))
- ensuring we distribute types correctly for delivery ([3b11042](https://github.com/wtw-im/es-components/commit/3b1104206cd1538a3b11980a2b498a6ebe028ed2))
- excluding declared props from inferred props in type declarations ([978cc6d](https://github.com/wtw-im/es-components/commit/978cc6d31611e515ed07d2fc97d1c36e88521612))
- exporting type maps with types ([b460292](https://github.com/wtw-im/es-components/commit/b46029267bb4e16c300e630fbe0d907addeb639f))
- narrowing prop types declarations ([5e59785](https://github.com/wtw-im/es-components/commit/5e597859da8881185fd39484119eaa5577349efc))
- properly spreading inherited props for type declarations ([e72e0f7](https://github.com/wtw-im/es-components/commit/e72e0f78eec31c82357064c38aec3ece151900fb))
- removing unnecessary Modal prop types ([ba78a71](https://github.com/wtw-im/es-components/commit/ba78a712c86da1ae5164b859a4b2180029cd11f4))
- setting up prop types declarations for sub-components ([bf07989](https://github.com/wtw-im/es-components/commit/bf07989df6d1cb4f452a2627e027c9bdddc70cc1))
- spreading props for LinkButton declarations ([5727abf](https://github.com/wtw-im/es-components/commit/5727abfee0f3e5bc62540ea306224e5289594791))
- spreading props on input components ([5b83a92](https://github.com/wtw-im/es-components/commit/5b83a925390ded219e169cfd224f6c5c5c925fb0))
- using spread props for Popover prop type declarations ([b4ceb65](https://github.com/wtw-im/es-components/commit/b4ceb65627d7c4552aa567e575ee9732c0914117))

## [21.7.2-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.7.1...v21.7.2-pre-prod.0) (2023-04-04)

### Fix

- change LightNotification border and color (#749) ([8b00ae5](https://github.com/wtw-im/es-components/commit/8b00ae541e1d3af293ee8aaf125bc31ce901b8da)), closes [#749](https://github.com/wtw-im/es-components/issues/749)

## [21.7.1](https://github.com/wtw-im/es-components/compare/v21.7.1-pre-prod.2...v21.7.1) (2023-03-16)

**Note:** Version bump only for package es-components

## [21.7.1-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.7.1-pre-prod.1...v21.7.1-pre-prod.2) (2023-03-13)

### Build

- [skip ci][skip-release] v21.7.1-pre-prod.1 ([6c04fd0](https://github.com/wtw-im/es-components/commit/6c04fd099fa2326489359f77bfafd3f914cc36ad))

## [21.7.1-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.7.1-pre-prod.0...v21.7.1-pre-prod.1) (2023-03-13)

### Build

- ensuring pre-prod docs build works ([64ff138](https://github.com/wtw-im/es-components/commit/64ff1389428970f6e51132ccaaf202f20fba3fef))

## [21.7.1-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.7.0...v21.7.1-pre-prod.0) (2023-03-10)

### Fix

- change input fields height and hover outlinebutton ([25ca7d4](https://github.com/wtw-im/es-components/commit/25ca7d43a3e756ff1b9ec312b0f1640af913f88f))

### Update

- adding hover colors for primary outline button in wtw-theme ([a4fae01](https://github.com/wtw-im/es-components/commit/a4fae0120004e792addf8234aa8e5f231d6022b2))

# [21.7.0](https://github.com/wtw-im/es-components/compare/v21.6.97...v21.7.0) (2023-03-06)

### Upgrade

- updating wait-on package for cypress ([726a972](https://github.com/wtw-im/es-components/commit/726a972de6dd4eb3adbd580f8ff432a21e2b374f))

## [21.6.97](https://github.com/wtw-im/es-components/compare/v21.6.97-pre-prod.2...v21.6.97) (2023-02-16)

**Note:** Version bump only for package es-components

## [21.6.97-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.6.97-pre-prod.1...v21.6.97-pre-prod.2) (2023-02-07)

### Build

- updating Textbox tests with font-family corrections ([a89ebfc](https://github.com/wtw-im/es-components/commit/a89ebfcb82209603a7759c2b34029d88e2f38e14))

### Fix

- ensuring datepicker triangle is always correct ([29fb72d](https://github.com/wtw-im/es-components/commit/29fb72dbe35f0734dd5f68219a5ca14202db4fb7))
- removing width limit form datepicker inputs ([e522e2f](https://github.com/wtw-im/es-components/commit/e522e2f99e22c3fcaa7481f5dbd9ee78ec76fd39))

## [21.6.97-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.6.97-pre-prod.0...v21.6.97-pre-prod.1) (2023-02-07)

### Docs

- adding theme switch to examples ([a577ba5](https://github.com/wtw-im/es-components/commit/a577ba540a70f361bcf94e73d8f19adf60f036d4))

### Fix

- allowing Switch to take node for onText and offText ([bf62470](https://github.com/wtw-im/es-components/commit/bf62470ca49bbed3aebf3d8d06cb97e733d664ac))
- using styleguide global theme for initial render ([906ee7c](https://github.com/wtw-im/es-components/commit/906ee7cba4e8c7bbaee309215429cddfe165da41))

## [21.6.96](https://github.com/wtw-im/es-components/compare/v21.6.96-pre-prod.0...v21.6.96) (2023-01-26)

**Note:** Version bump only for package es-components

## [21.6.96-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.6.95...v21.6.96-pre-prod.0) (2023-01-26)

## [21.6.95-pre-prod.7](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.6...v21.6.95-pre-prod.7) (2023-01-26)

### Build

- [skip ci][skip-release] v21.6.95-pre-prod.7 ([21c0148](https://github.com/wtw-im/es-components/commit/21c0148dcffc65886409086621369113fd467976))
- ensuring cypress runs ([4138926](https://github.com/wtw-im/es-components/commit/41389263a3a3c1d9ed758a052ca344f5e6c4ae9a))
- fixing monorepo dependency issues ([ec817f8](https://github.com/wtw-im/es-components/commit/ec817f867a05129cc3a580502223bd2bac894e59))

## [21.6.95-pre-prod.6](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.5...v21.6.95-pre-prod.6) (2023-01-26)

### Build

- [skip ci][skip-release] v21.6.95-pre-prod.6 ([bd4f610](https://github.com/wtw-im/es-components/commit/bd4f610d5a8b2001d72083d20b27ffafcc5a58da))
- fixing lockfile issues ([6992cf3](https://github.com/wtw-im/es-components/commit/6992cf3d7a0a7340f33f13a03862784365271f9b))

## [21.6.95](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.5...v21.6.95) (2023-01-26)

**Note:** Version bump only for package es-components

## [21.6.95-pre-prod.5](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.4...v21.6.95-pre-prod.5) (2023-01-25)

### Build

- ensuring cypress runs ([4138926](https://github.com/wtw-im/es-components/commit/41389263a3a3c1d9ed758a052ca344f5e6c4ae9a))
- fixing monorepo dependency issues ([ec817f8](https://github.com/wtw-im/es-components/commit/ec817f867a05129cc3a580502223bd2bac894e59))

## [21.6.95-pre-prod.6](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.5...v21.6.95-pre-prod.6) (2023-01-26)

### Build

- fixing lockfile issues ([6992cf3](https://github.com/wtw-im/es-components/commit/6992cf3d7a0a7340f33f13a03862784365271f9b))

## [21.6.95-pre-prod.5](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.4...v21.6.95-pre-prod.5) (2023-01-25)

### Build

- ensuring styleguide can run completely ([6ba5ef3](https://github.com/wtw-im/es-components/commit/6ba5ef36adfafd42cf3c0f296da8a268abf08e4c))

## [21.6.95-pre-prod.4](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.3...v21.6.95-pre-prod.4) (2023-01-25)

### Build

- making pre-prod GH pages build verbose ([4fbf62a](https://github.com/wtw-im/es-components/commit/4fbf62ad10f61568033f22dbc1f6bca717695ecc))

## [21.6.95-pre-prod.3](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.2...v21.6.95-pre-prod.3) (2023-01-25)

### Fix

- fixing table markdown to not fail styleguide build ([f1f3cde](https://github.com/wtw-im/es-components/commit/f1f3cdee5bfc00519eeffa0a021e341bedbe8153))

## [21.6.95-pre-prod.2](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.1...v21.6.95-pre-prod.2) (2023-01-25)

### Build

- making pre-prod GH pages build verbose ([f11e31a](https://github.com/wtw-im/es-components/commit/f11e31a83d557a1d6d1835263d2df6c441af8b4d))

## [21.6.95-pre-prod.1](https://github.com/wtw-im/es-components/compare/v21.6.95-pre-prod.0...v21.6.95-pre-prod.1) (2023-01-25)

### Build

- ensuring we publish for prod and preprod appropriately ([9239c01](https://github.com/wtw-im/es-components/commit/9239c01c6c18960d328e249837ce85896b0096ed))

### Docs

- including CHANGELOG in docs ([bd97f70](https://github.com/wtw-im/es-components/commit/bd97f708bb96602724514dfa52ca333b19989064))

## [21.6.95-pre-prod.0](https://github.com/wtw-im/es-components/compare/v21.7.0-pre-prod.10...v21.6.95-pre-prod.0) (2023-01-25)

## [21.6.94](https://github.com/wtw-im/es-components/compare/v21.6.93...v21.6.94) (2022-11-09)

### Build

- [skip ci][skip-release] v21.6.94 ([188ceae](https://github.com/wtw-im/es-components/commit/188ceaed1caaafd562901dc61c9f40e8de85b853))

## [21.6.94](https://github.com/wtw-im/es-components/compare/v21.6.93...v21.6.94) (2022-11-09)

**Note:** Version bump only for package es-components

## [21.6.93](https://github.com/wtw-im/es-components/compare/v21.6.93-pre-prod.5...v21.6.93) (2022-10-19)

**Note:** Version bump only for package es-components

## [21.6.93-pre-prod.5](https://github.com/wtw-im/es-components/compare/v21.6.93-pre-prod.4...v21.6.93-pre-prod.5) (2022-10-19)

### Upgrade

- add linkProps to tooltip ([89c4b6b](https://github.com/wtw-im/es-components/commit/89c4b6b2d16b9d9f5b4bee6326a94bcabdd9de9d))

## [21.6.93-pre-prod.4](https://github.com/wtw-im/es-components/compare/v21.6.93-pre-prod.3...v21.6.93-pre-prod.4) (2022-10-17)

### Fix

- fixing prepublish script ([92f4870](https://github.com/wtw-im/es-components/commit/92f48705867ac2a3b519c120849c1c48e7b9f081))

## [21.6.93-pre-prod.3](https://github.com/wtw-im/es-components/compare/v21.6.93-pre-prod.2...v21.6.93-pre-prod.3) (2022-10-17)

### Build

- only mangling variable names in main branch ([abacbd2](https://github.com/wtw-im/es-components/commit/abacbd208d1d60d042a484df517a06195967a4b2))

## 21.6.93-pre-prod.2 (2022-10-12)

**Note:** Version bump only for package es-components

## 21.6.93-pre-prod.1 (2022-10-12)

**Note:** Version bump only for package es-components

## 21.6.93-pre-prod.0 (2022-10-11)

**Note:** Version bump only for package es-components

## [21.6.92](https://github.com/wtw-im/es-components/compare/v21.6.92-pre-prod.0...v21.6.92) (2022-09-21)

**Note:** Version bump only for package es-components

## 21.6.92-pre-prod.0 (2022-09-16)

### Build

- update changelog generator ([b8c29f5](https://github.com/wtw-im/es-components/commit/b8c29f50045c13c8fc13e66eca8a0eb972ea712a))

## <small>21.6.91 (2022-09-06)</small>

**Note:** Version bump only for package es-components

## <small>21.6.91-pre-prod.0 (2022-08-31)</small>

- Merge pull request #642 from WTW-IM/react-18 ([c076594](https://github.com/wtw-im/es-components/commit/c076594)), closes [#642](https://github.com/wtw-im/es-components/issues/642)

## <small>21.6.90 (2022-07-21)</small>

**Note:** Version bump only for package es-components

## <small>21.6.90-pre-prod.0 (2022-07-21)</small>

- Merge pull request #635 from WTW-IM/fix-full-color-icons-page ([ee3d98e](https://github.com/wtw-im/es-components/commit/ee3d98e)), closes [#635](https://github.com/wtw-im/es-components/issues/635)

## <small>21.6.89 (2022-07-19)</small>

**Note:** Version bump only for package es-components

## <small>21.6.89-pre-prod.0 (2022-07-18)</small>

- Merge pull request #628 from WTW-IM/WE-17039-add-role-to-notification ([fcddbff](https://github.com/wtw-im/es-components/commit/fcddbff)), closes [#628](https://github.com/wtw-im/es-components/issues/628)

## <small>21.6.88 (2022-07-11)</small>

**Note:** Version bump only for package es-components

## <small>21.6.88-pre-prod.1 (2022-07-07)</small>

- Merge pull request #631 from WTW-IM/prevent-fieldset-rerender ([babb501](https://github.com/wtw-im/es-components/commit/babb501)), closes [#631](https://github.com/wtw-im/es-components/issues/631)

## <small>21.6.88-pre-prod.0 (2022-07-05)</small>

- Merge pull request #629 from WTW-IM/export-useuniqueid ([7d90a4f](https://github.com/wtw-im/es-components/commit/7d90a4f)), closes [#629](https://github.com/wtw-im/es-components/issues/629)

## <small>21.6.87 (2022-06-24)</small>

**Note:** Version bump only for package es-components

## <small>21.6.87-pre-prod.0 (2022-06-17)</small>

- Merge pull request #624 from WTW-IM/switch-checked-bugfix ([d023b00](https://github.com/wtw-im/es-components/commit/d023b00)), closes [#624](https://github.com/wtw-im/es-components/issues/624)

## <small>21.6.86 (2022-05-19)</small>

**Note:** Version bump only for package es-components

## <small>21.6.86-pre-prod.0 (2022-05-17)</small>

- Merge pull request #618 from WTW-IM/WE-16644-design-consistency ([7c38006](https://github.com/wtw-im/es-components/commit/7c38006)), closes [#618](https://github.com/wtw-im/es-components/issues/618)

## <small>21.6.85 (2022-05-12)</small>

**Note:** Version bump only for package es-components

## <small>21.6.85-pre-prod.0 (2022-05-12)</small>

- Merge pull request #620 from WTW-IM/drawers-effect-fix ([2440656](https://github.com/wtw-im/es-components/commit/2440656)), closes [#620](https://github.com/wtw-im/es-components/issues/620)

## <small>21.6.84 (2022-05-12)</small>

**Note:** Version bump only for package es-components

## <small>21.6.83-pre-prod.1 (2022-05-11)</small>

- Merge pull request #616 from WTW-IM/add-drawer-item-onchange ([0b20dfe](https://github.com/wtw-im/es-components/commit/0b20dfe)), closes [#616](https://github.com/wtw-im/es-components/issues/616)

## <small>21.6.83-pre-prod.0 (2022-05-10)</small> & <small>21.6.83 (2022-05-10)</small>

- Merge remote-tracking branch 'origin/main' into pre-prod [skip-release] ([56b8bc0](https://github.com/wtw-im/es-components/commit/56b8bc0))

## <small>21.6.82 (2022-01-31)</small>

- [skip ci] v21.6.82 ([7e93406](https://github.com/wtw-im/es-components/commit/7e93406))

## <small>21.6.82 (2022-01-31)</small> & <small>21.6.82-pre-prod.1 (2022-01-31)</small>

**Note:** Version bump only for package es-components

## <small>21.6.82-pre-prod.5 (2022-05-10)</small>

- Merge pull request #614 from WTW-IM/drawers-fix ([8b99aa7](https://github.com/wtw-im/es-components/commit/8b99aa7)), closes [#614](https://github.com/wtw-im/es-components/issues/614)

## <small>21.6.82-pre-prod.4 (2022-05-09)</small>

- Merge pull request #613 from WTW-IM/drawers-fix ([54d58d8](https://github.com/wtw-im/es-components/commit/54d58d8)), closes [#613](https://github.com/wtw-im/es-components/issues/613)

## <small>21.6.82-pre-prod.3 (2022-05-06)</small>

- Merge pull request #611 from WTW-IM/replace-master-with-main ([d32a212](https://github.com/wtw-im/es-components/commit/d32a212)), closes [#611](https://github.com/wtw-im/es-components/issues/611)

## <small>21.6.82-pre-prod.2 (2022-05-05)</small>

- Merge pull request #612 from WTW-IM/more-flexible-drawers ([b3f8136](https://github.com/wtw-im/es-components/commit/b3f8136)), closes [#612](https://github.com/wtw-im/es-components/issues/612)

## <small>21.6.82-pre-prod.0 (2022-01-31)</small>

- Merge pull request #602 from WTW-IM/dependabot/npm_and_yarn/packages/es-components/follow-redirects- ([5d1291d](https://github.com/wtw-im/es-components/commit/5d1291d)), closes [#602](https://github.com/wtw-im/es-components/issues/602)

## <small>21.6.81 (2022-01-26)</small>

**Note:** Version bump only for package es-components

## <small>21.6.81-pre-prod.2 (2022-01-31)</small>

- Merge pull request #598 from WTW-IM/dependabot/npm_and_yarn/packages/es-components/follow-redirects- ([86b4b58](https://github.com/wtw-im/es-components/commit/86b4b58)), closes [#598](https://github.com/wtw-im/es-components/issues/598)

## <small>21.6.81-pre-prod.1 (2022-01-31)</small>

- Merge pull request #600 from WTW-IM/tab-panel-null-check ([fa065c8](https://github.com/wtw-im/es-components/commit/fa065c8)), closes [#600](https://github.com/wtw-im/es-components/issues/600)

## <small>21.6.81-pre-prod.0 (2022-01-26)</small>

## <small>21.6.80-pre-prod.0 (2022-01-26)</small>

- Merging master into pre-prod [skip-release] ([bfee85f](https://github.com/wtw-im/es-components/commit/bfee85f))

## <small>21.6.80-pre-prod.0 (2022-01-26)</small>

- [skip ci] v21.6.80-pre-prod.0 ([58ac744](https://github.com/wtw-im/es-components/commit/58ac744))
- Merging master into pre-prod [skip-release] ([bfee85f](https://github.com/wtw-im/es-components/commit/bfee85f))

## <small>21.6.79 (2022-01-26)</small>

- Docs: include links to UX validation patterns ([44d7252](https://github.com/wtw-im/es-components/commit/44d7252))

## <small>21.6.78 (2021-11-12)</small>

- Merge remote-tracking branch 'origin/master' into pre-prod ([db3a00e](https://github.com/wtw-im/es-components/commit/db3a00e))

## <small>21.6.78-pre-prod.7 (2022-01-26)</small>

- [skip ci] v21.6.78-pre-prod.7 ([e61ef35](https://github.com/wtw-im/es-components/commit/e61ef35))
- Merging master into pre-prod [skip-release] ([1401dc4](https://github.com/wtw-im/es-components/commit/1401dc4))

## <small>21.6.78-pre-prod.6 (2021-11-18)</small>

- [skip ci] v21.6.78-pre-prod.6 ([6e31f4e](https://github.com/wtw-im/es-components/commit/6e31f4e))
- Added disableCloseOnScroll prop to Popover ([bb387db](https://github.com/wtw-im/es-components/commit/bb387db))
- Added disbleScrollOnClose to useEffect deps ([5a6fccc](https://github.com/wtw-im/es-components/commit/5a6fccc))
- Merged in proper base branch ([e62f77f](https://github.com/wtw-im/es-components/commit/e62f77f))
- Returning noop instead of undefined when disableCloseOnScroll ([23f4a82](https://github.com/wtw-im/es-components/commit/23f4a82))

## <small>21.6.78-pre-prod.5 (2021-11-12)</small>

- [skip ci] v21.6.78-pre-prod.5 ([c719ba2](https://github.com/wtw-im/es-components/commit/c719ba2))

## <small>21.6.77 (2021-10-22)</small>

- [skip ci] v21.6.77 ([4e07bf1](https://github.com/wtw-im/es-components/commit/4e07bf1))

## <small>21.6.77-pre-prod.4 (2021-11-11)</small>

- Merge pull request #591 from WTW-IM/WE-15333-safari-sliding-pane-focus ([4962f45](https://github.com/wtw-im/es-components/commit/4962f45)), closes [#591](https://github.com/wtw-im/es-components/issues/591)

## <small>21.6.77-pre-prod.3 (2021-11-03)</small>

- Merge pull request #590 from WTW-IM/fix-focus-outline ([69d2920](https://github.com/wtw-im/es-components/commit/69d2920)), closes [#590](https://github.com/wtw-im/es-components/issues/590)

## <small>21.6.77-pre-prod.2 (2021-11-03)</small>

- Merge pull request #589 from WTW-IM/accessibility-audit-items ([d9a8579](https://github.com/wtw-im/es-components/commit/d9a8579)), closes [#589](https://github.com/wtw-im/es-components/issues/589)

## <small>21.6.77-pre-prod.1 (2021-10-22)</small>

- Merging master into pre-prod [skip-release] ([ca0b6a6](https://github.com/wtw-im/es-components/commit/ca0b6a6))

## <small>21.6.77 (2021-10-22)</small>

- Build: bumping prerelease version to unreleased minor ([33d2637](https://github.com/wtw-im/es-components/commit/33d2637))

## <small>21.6.76-pre-prod.3 (2021-10-22)</small>

**Note:** Version bump only for package es-components

## <small>21.6.76-pre-prod.2 (2021-10-22)</small>

- Build: updating to latest jest and ensuring passing tests ([be636e8](https://github.com/wtw-im/es-components/commit/be636e8))

## <small>21.6.76-pre-prod.1 (2021-10-22)</small>

- Merge pull request #587 from WTW-IM/update-semantic-colors ([f6b34b0](https://github.com/wtw-im/es-components/commit/f6b34b0)), closes [#587](https://github.com/wtw-im/es-components/issues/587)

## <small>21.6.76-pre-prod.0 (2021-09-28)</small>

- Update: added styleType and popoverWrapperClassName to popover ([126f171](https://github.com/wtw-im/es-components/commit/126f171))

## <small>21.6.76 (2021-09-28)</small>

- Update: added styleType and popoverWrapperClassName to popover ([126f171](https://github.com/wtw-im/es-components/commit/126f171))

## <small>21.6.75 (2021-08-18)</small>

**Note:** Version bump only for package es-components

## <small>21.6.74-pre-prod.0 (2021-08-17)</small>

- Merge pull request #577 from WTW-IM/WE-13501-screenreader-read-tooltip-when-opened ([8e0edbc](https://github.com/wtw-im/es-components/commit/8e0edbc)), closes [#577](https://github.com/wtw-im/es-components/issues/577)

## <small>21.6.73-pre-prod.3 (2021-08-16)</small>

- Merge remote-tracking branch 'origin/master' into pre-prod ([16b25c5](https://github.com/wtw-im/es-components/commit/16b25c5))

## <small>21.6.73 (2021-08-13)</small>

- [skip ci] v21.6.73 ([a078d03](https://github.com/wtw-im/es-components/commit/a078d03))

## <small>21.6.73-pre-prod.2 (2021-08-16)</small>

- Merge pull request #575 from WTW-IM/icons-fix ([b198dd6](https://github.com/wtw-im/es-components/commit/b198dd6)), closes [#575](https://github.com/wtw-im/es-components/issues/575)

## <small>21.6.73-pre-prod.1 (2021-08-16)</small>

- Merge pull request #573 from WTW-IM/ensure-icons-in-window ([1efa8c6](https://github.com/wtw-im/es-components/commit/1efa8c6)), closes [#573](https://github.com/wtw-im/es-components/issues/573)

## <small>21.6.73-pre-prod.0 (2021-08-13)</small>

## <small>21.6.73 (2021-08-13)</small>

- [skip-ci] [skip-release] Merge branch 'pre-prod' of github.com:WTW-IM/es-components ([600adfd](https://github.com/wtw-im/es-components/commit/600adfd))

## <small>21.6.72 (2021-06-24)</small>

- [skip ci] v21.6.72 ([c8136b7](https://github.com/wtw-im/es-components/commit/c8136b7))

## <small>21.6.72-pre-prod.1 (2021-08-10)</small>

- Merge pull request #569 from Celestios/14049-uncaught-type-error ([72cb168](https://github.com/wtw-im/es-components/commit/72cb168)), closes [#569](https://github.com/wtw-im/es-components/issues/569)

## <small>21.6.72-pre-prod.0 (2021-06-24)</small>

## <small>21.6.72 (2021-06-24)</small>

- [skip-ci] [skip-release] Merge remote-tracking branch 'origin/master' into pre-prod ([ab4ab09](https://github.com/wtw-im/es-components/commit/ab4ab09))

## <small>21.6.71 (2021-06-09)</small>

- [skip ci] v21.6.71 ([dcd5461](https://github.com/wtw-im/es-components/commit/dcd5461))

## <small>21.6.71 (2021-06-09)</small>

- Update: exporting just the Heading styled component ([a611b13](https://github.com/wtw-im/es-components/commit/a611b13))

## <small>21.6.70 (2021-06-07)</small>

- Fix: import local useTheme instead of from styled-components ([6ecb998](https://github.com/wtw-im/es-components/commit/6ecb998))

## <small>21.6.69 (2021-06-07)</small>

- Merge remote-tracking branch 'origin/pre-prod' ([68711d8](https://github.com/wtw-im/es-components/commit/68711d8))

## <small>21.6.69-pre-prod.3 (2021-06-07)</small>

- Build: checking out pre-prod in preprod checkout step ([053f30d](https://github.com/wtw-im/es-components/commit/053f30d))

## <small>21.6.69-pre-prod.2 (2021-06-07)</small>

- Build: ensuring we wait for test AND prerelease for main release ([b8c85e0](https://github.com/wtw-im/es-components/commit/b8c85e0))

## <small>21.6.69-pre-prod.1 (2021-06-07)</small>

- Build: ensuring we release pre-prod before main ([a41d587](https://github.com/wtw-im/es-components/commit/a41d587))

## <small>21.6.69-pre-prod.0 (2021-06-02)</small>

- Merge pull request #558 from WTW-IM/dependabot/npm_and_yarn/packages/es-components/dns-packet-1.3.4 ([9c54a7e](https://github.com/wtw-im/es-components/commit/9c54a7e)), closes [#558](https://github.com/wtw-im/es-components/issues/558)

## <small>21.6.68 (2021-05-21)</small>

- Merge pull request #556 from WTW-IM/pre-prod ([b72d2c3](https://github.com/wtw-im/es-components/commit/b72d2c3)), closes [#556](https://github.com/wtw-im/es-components/issues/556)

## <small>21.6.68-pre-prod.4 (2021-05-21)</small>

- Merge pull request #555 from WTW-IM/pre-prod ([8517c87](https://github.com/wtw-im/es-components/commit/8517c87)), closes [#555](https://github.com/wtw-im/es-components/issues/555)

## <small>21.6.68-pre-prod.3 (2021-05-21)</small>

- Build: ensuring our package-lock includes local dependencies ([5f51a64](https://github.com/wtw-im/es-components/commit/5f51a64))

## <small>21.6.68-pre-prod.2 (2021-05-21)</small>

- Build: remove preprod to master pr workflow ([d20638c](https://github.com/wtw-im/es-components/commit/d20638c))

## <small>21.6.68-pre-prod.1 (2021-05-20)</small>

- Build: set pr target to master ([05949e3](https://github.com/wtw-im/es-components/commit/05949e3))

## <small>21.6.68-pre-prod.0 (2021-05-20)</small>

- Build: migrate adapter to npm package ([a93e869](https://github.com/wtw-im/es-components/commit/a93e869))

<a name="21.6.67"></a>

## <small>21.6.67 (2021-05-18)</small>

- Merge pull request #551 from WTW-IM/react-update-revert ([607946b](https://github.com/wtw-im/es-components/commit/607946b)), closes [#551](https://github.com/wtw-im/es-components/issues/551) [#550](https://github.com/wtw-im/es-components/issues/550)

<a name="21.6.66"></a>

## <small>21.6.66 (2021-05-18)</small>

- Merge pull request #550 from WTW-IM/react-update ([b36f5ab](https://github.com/wtw-im/es-components/commit/b36f5ab)), closes [#550](https://github.com/wtw-im/es-components/issues/550)

<a name="21.6.65"></a>

## <small>21.6.65 (2021-05-14)</small>

- Merge pull request #549 from WTW-IM/revert-react-update ([30aa35c](https://github.com/wtw-im/es-components/commit/30aa35c)), closes [#549](https://github.com/wtw-im/es-components/issues/549) [#535](https://github.com/wtw-im/es-components/issues/535)

<a name="21.6.64"></a>

## <small>21.6.64 (2021-05-14)</small>

- Merge pull request #535 from WTW-IM/react17 ([32600da](https://github.com/wtw-im/es-components/commit/32600da)), closes [#535](https://github.com/wtw-im/es-components/issues/535)

<a name="21.6.63"></a>

## <small>21.6.63 (2021-04-29)</small>

- Merge pull request #541 from aabenoja/popover-proptypes-fix ([7be8bcb](https://github.com/wtw-im/es-components/commit/7be8bcb)), closes [#541](https://github.com/wtw-im/es-components/issues/541)

<a name="21.6.62"></a>

## <small>21.6.62 (2021-04-28)</small>

- Merge pull request #540 from WTW-IM/fix-keep-together-default ([012953d](https://github.com/wtw-im/es-components/commit/012953d)), closes [#540](https://github.com/wtw-im/es-components/issues/540)

<a name="21.6.61"></a>

## <small>21.6.61 (2021-04-28)</small>

- Merge pull request #538 from WTW-IM/sliding-pane-customization ([f147c0e](https://github.com/wtw-im/es-components/commit/f147c0e)), closes [#538](https://github.com/wtw-im/es-components/issues/538)

<a name="21.6.60"></a>

## <small>21.6.60 (2021-04-27)</small>

- Merge pull request #536 from aabenoja/popover-content-render-func ([bbc229a](https://github.com/wtw-im/es-components/commit/bbc229a)), closes [#536](https://github.com/wtw-im/es-components/issues/536)

<a name="21.6.59"></a>

## <small>21.6.59 (2021-04-27)</small>

- Build: fix broken ci syntax ([a6cd0e0](https://github.com/wtw-im/es-components/commit/a6cd0e0))

<a name="21.6.58"></a>

## <small>21.6.58 (2021-04-27)</small>

**Note:** Version bump only for package es-components

<a name="21.6.57"></a>

## <small>21.6.57 (2021-04-27)</small>

- Build: fix docs commit process ([4b9e976](https://github.com/wtw-im/es-components/commit/4b9e976))

<a name="21.6.56"></a>

## <small>21.6.56 (2021-04-27)</small>

- Build: parallize docs and npm publish and skip ci ([c801e45](https://github.com/wtw-im/es-components/commit/c801e45))

<a name="21.6.55"></a>

## <small>21.6.55 (2021-04-27)</small>

- Build: restrict branches runs to master ([b082d15](https://github.com/wtw-im/es-components/commit/b082d15))

<a name="21.6.52"></a>

## <small>21.6.52 (2021-04-27)</small>

- Fix: allow popovers to have default styling overridden ([a786d83](https://github.com/wtw-im/es-components/commit/a786d83))

<a name="21.6.51"></a>

## <small>21.6.51 (2021-03-18)</small>

- Update: allow popovers to have default styling overridden ([17d84bd](https://github.com/wtw-im/es-components/commit/17d84bd))

<a name="21.6.50"></a>

## <small>21.6.50 (2021-03-18)</small>

- Docs: adding General Styling Guidelines section ([9f3a68b](https://github.com/wtw-im/es-components/commit/9f3a68b))
- Build: updating version in package-lock files ([5d5ed3a](https://github.com/wtw-im/es-components/commit/5d5ed3a))

<a name="21.6.49"></a>

## <small>21.6.49 (2021-02-25)</small>

- Fix: set Dropdown focus values if validation context not available ([99b9add](https://github.com/wtw-im/es-components/commit/99b9add))

<a name="21.6.48"></a>

## <small>21.6.48 (2021-02-24)</small>

- Fix: ensuring we don't throw if no onClick is given ([38f7e37](https://github.com/wtw-im/es-components/commit/38f7e37))

<a name="21.6.47"></a>

## <small>21.6.47 (2021-02-24)</small>

- Fix: ensuring we don't spread over potentially undefined propTypes ([93cbfe2](https://github.com/wtw-im/es-components/commit/93cbfe2))

<a name="21.6.46"></a>

## <small>21.6.46 (2021-02-24)</small>

- Docs: adding info about Web Components and @font-face ([c644b6c](https://github.com/wtw-im/es-components/commit/c644b6c))

<a name="21.6.45"></a>

## <small>21.6.45 (2021-02-17)</small>

- Fix: correcting active styles for OutlineButton's waiting state ([a5213ec](https://github.com/wtw-im/es-components/commit/a5213ec))

<a name="21.6.44"></a>

## <small>21.6.44 (2021-02-17)</small>

- Update: (WE-10763) add isWating attribute to appear disabled ([518514c](https://github.com/wtw-im/es-components/commit/518514c))
- Update: (WE-10763) add spec test for isWaiting attribute ([c988537](https://github.com/wtw-im/es-components/commit/c988537))
- Update: (WE-10763) added aria to md demo code ([363293c](https://github.com/wtw-im/es-components/commit/363293c))
- Update: (WE-10763) better tests ([adceb90](https://github.com/wtw-im/es-components/commit/adceb90))
- Update: (WE-10763) don't disable running buttons, maintain focus ([4715a2e](https://github.com/wtw-im/es-components/commit/4715a2e))
- Update: (WE-10763) edit running-state styling ([4f311bb](https://github.com/wtw-im/es-components/commit/4f311bb))
- Update: (WE-10763) Forgot to rename the HOC feature ([481f3f9](https://github.com/wtw-im/es-components/commit/481f3f9))
- Update: (WE-10763) LinkButton styling should not change while action is in-flight ([3041950](https://github.com/wtw-im/es-components/commit/3041950))
- Update: (WE-10763) readability rename ([ef96ff0](https://github.com/wtw-im/es-components/commit/ef96ff0))
- Update: (WE-10763) remove timeout in button docs ([30148bf](https://github.com/wtw-im/es-components/commit/30148bf))
- Update: (WE-10763) seperate loader logic from button components ([9169ad3](https://github.com/wtw-im/es-components/commit/9169ad3))
- Update: show example of waiting attribute ([f9eba61](https://github.com/wtw-im/es-components/commit/f9eba61))
- Update: utilized waiting prop in withLoadingStateWhileRunning and added tests ([32faa9c](https://github.com/wtw-im/es-components/commit/32faa9c))
- Fix: fixing styling for active waiting states ([8fba207](https://github.com/wtw-im/es-components/commit/8fba207))
- Docs: adding documentation around LoaderButtons ([4a22269](https://github.com/wtw-im/es-components/commit/4a22269))
- New: (WE-10763) loading state for buttons ([a8e7a81](https://github.com/wtw-im/es-components/commit/a8e7a81))
- New: added waiting prop to Buttons and created shared BaseButton ([35c4fc8](https://github.com/wtw-im/es-components/commit/35c4fc8))
- add spinner button ([517c952](https://github.com/wtw-im/es-components/commit/517c952))
- Merge branch 'master' into WE-10763-opt-in-loading-state-buttons-no-disable ([1a1ae64](https://github.com/wtw-im/es-components/commit/1a1ae64))
- Merge branch 'master' into WE-10763-opt-in-loading-state-buttons-no-disable ([4fac121](https://github.com/wtw-im/es-components/commit/4fac121))
- Merge branch 'master' of github.com:dabraham5/es-components into WE-10763-opt-in-loading-state-butto ([2874ec9](https://github.com/wtw-im/es-components/commit/2874ec9))

<a name="21.6.43"></a>

## <small>21.6.43 (2021-02-16)</small>

- Build: removing whatwg-fetch as it's no longer needed ([1bf34bb](https://github.com/wtw-im/es-components/commit/1bf34bb))
- Update: ensuring we only load icon styles over the wire once ([da498e0](https://github.com/wtw-im/es-components/commit/da498e0))
- Update: moving styles to head instead of body ([d2203fc](https://github.com/wtw-im/es-components/commit/d2203fc))
- Update: using link tags instead of manually loading fonts ([7c9b458](https://github.com/wtw-im/es-components/commit/7c9b458))
- Merge branch 'master' into load-styles-once ([c7a54a0](https://github.com/wtw-im/es-components/commit/c7a54a0))

<a name="21.6.42"></a>

## <small>21.6.42 (2021-02-12)</small>

- Fix: ensuring we always have fetch ([2dbddba](https://github.com/wtw-im/es-components/commit/2dbddba))
- Fix: inlining dynamic imports in umd ([0ac6cf9](https://github.com/wtw-im/es-components/commit/0ac6cf9))

<a name="21.6.41"></a>

## <small>21.6.41 (2021-02-08)</small>

**Note:** Version bump only for package es-components

<a name="21.6.40"></a>

## <small>21.6.40 (2021-02-08)</small>

- Update: newest react-datepicker, updated styles ([06dc789](https://github.com/wtw-im/es-components/commit/06dc789))

<a name="21.6.39"></a>

## <small>21.6.39 (2021-02-04)</small>

- Docs: updated grid docs, added util link ([5ac392d](https://github.com/wtw-im/es-components/commit/5ac392d))

<a name="21.6.38"></a>

## <small>21.6.38 (2021-02-03)</small>

- Build: mocking fetch in jest ([a5e1bfe](https://github.com/wtw-im/es-components/commit/a5e1bfe))
- Fix: ensuring we have the correct styles for icons in the root node ([d572d09](https://github.com/wtw-im/es-components/commit/d572d09))

<a name="21.6.37"></a>

## <small>21.6.37 (2021-02-03)</small>

- Upgrade: Bump ini from 1.3.5 to 1.3.8 in /packages/es-components ([3d91c00](https://github.com/wtw-im/es-components/commit/3d91c00))

<a name="21.6.36"></a>

## <small>21.6.36 (2021-02-03)</small>

- Update: addressing PR comment ([bbd9818](https://github.com/wtw-im/es-components/commit/bbd9818))
- Update: icons allow string or number for size ([4ea75be](https://github.com/wtw-im/es-components/commit/4ea75be))
- Update: print optimization for Plan Details ([3a57a6e](https://github.com/wtw-im/es-components/commit/3a57a6e))
- Update: removed icon definitions file, now uses classes from CDN ([80e3428](https://github.com/wtw-im/es-components/commit/80e3428))
- Update: textarea readonly styling ([1e11450](https://github.com/wtw-im/es-components/commit/1e11450))
- Fix: some console warnings generated by Switch, others ([7757c71](https://github.com/wtw-im/es-components/commit/7757c71))
- Upgrade: dependency updates ([2bab9b4](https://github.com/wtw-im/es-components/commit/2bab9b4))
- Docs: added Grid documentation ([4234113](https://github.com/wtw-im/es-components/commit/4234113))

<a name="21.6.35"></a>

## <small>21.6.35 (2020-12-02)</small>

- Update: correcting accessibility on IconButton and HorizontalScrollWrapper buttons ([5d217d3](https://github.com/wtw-im/es-components/commit/5d217d3))

<a name="21.6.34"></a>

## <small>21.6.34 (2020-11-23)</small>

- Merge branch 'master' into WE-11421-dropdown-button-focus ([a1b917b](https://github.com/wtw-im/es-components/commit/a1b917b))
- Update: (WE-11421) add border to button in focus ([4ee05c3](https://github.com/wtw-im/es-components/commit/4ee05c3))

<a name="21.6.33"></a>

## <small>21.6.33 (2020-11-20)</small>

- Build: adding a postinstall to ensure all subpackages have their npm dependencies installed ([84876ca](https://github.com/wtw-im/es-components/commit/84876ca))

<a name="21.6.32"></a>

## <small>21.6.32 (2020-11-12)</small>

- Update: exporting useRootNode and useRootNodeLocator ([0415f96](https://github.com/wtw-im/es-components/commit/0415f96))

<a name="21.6.31"></a>

## <small>21.6.31 (2020-11-04)</small>

- Update: added noRatingText prop to StarRating ([2c93ebe](https://github.com/wtw-im/es-components/commit/2c93ebe))
- Update: added noRatingText prop to StarRating ([006a32c](https://github.com/wtw-im/es-components/commit/006a32c))

<a name="21.6.30"></a>

## <small>21.6.30 (2020-10-27)</small>

- Update: removing unnecessary Dropwdown wrapper ([1f1da84](https://github.com/wtw-im/es-components/commit/1f1da84))

<a name="21.6.29"></a>

## <small>21.6.29 (2020-10-23)</small>

- Merge branch 'master' into drawer-ref ([0b05ae1](https://github.com/wtw-im/es-components/commit/0b05ae1))
- Update: expose ref for Drawer header button ([2ec4618](https://github.com/wtw-im/es-components/commit/2ec4618))

<a name="21.6.28"></a>

## <small>21.6.28 (2020-10-22)</small>

- Adding definition for new paycheck icon. ([d2badab](https://github.com/wtw-im/es-components/commit/d2badab))

<a name="21.6.27"></a>

## <small>21.6.27 (2020-10-15)</small>

- Update: added rawValues to DateInput return object ([390d238](https://github.com/wtw-im/es-components/commit/390d238))

<a name="21.6.26"></a>

## <small>21.6.26 (2020-09-25)</small>

- New: statusTracker component ([cb38fa8](https://github.com/wtw-im/es-components/commit/cb38fa8))

<a name="21.6.25"></a>

## <small>21.6.25 (2020-09-23)</small>

- Fix: prevent non-numeric input for Day and Year ([4f0ff73](https://github.com/wtw-im/es-components/commit/4f0ff73))

<a name="21.6.24"></a>

## <small>21.6.24 (2020-09-18)</small>

- Fix: prevent unnecessary hook action ([fb9f146](https://github.com/wtw-im/es-components/commit/fb9f146))
- Update: extract and reuse useDisableBodyScroll ([4d0b352](https://github.com/wtw-im/es-components/commit/4d0b352))

<a name="21.6.23"></a>

## <small>21.6.23 (2020-09-15)</small>

- Fix: updated css selector in radiobutton to prevent nesting issues ([2db47bf](https://github.com/wtw-im/es-components/commit/2db47bf))

<a name="21.6.22"></a>

## <small>21.6.22 (2020-09-15)</small>

- Update: added className prop to RadioButton ([4483b22](https://github.com/wtw-im/es-components/commit/4483b22))

<a name="21.6.21"></a>

## <small>21.6.21 (2020-09-03)</small>

- New: add heading level to Drawer ([5125e28](https://github.com/wtw-im/es-components/commit/5125e28))

<a name="21.6.20"></a>

## <small>21.6.20 (2020-08-31)</small>

- Fix: ensuring you can always continue scrolling after Modal hide/close ([1adc71b](https://github.com/wtw-im/es-components/commit/1adc71b))

<a name="21.6.19"></a>

## <small>21.6.19 (2020-08-31)</small>

- Fix: ensuring we can always run without a body style ([6028817](https://github.com/wtw-im/es-components/commit/6028817))

<a name="21.6.18"></a>

## <small>21.6.18 (2020-08-28)</small>

- Merge pull request #479 from WTW-IM/modal-web-components-fix ([878d524](https://github.com/wtw-im/es-components/commit/878d524)), closes [#479](https://github.com/wtw-im/es-components/issues/479)
- Fix: really fixing modals for Web Components ([c7e6118](https://github.com/wtw-im/es-components/commit/c7e6118))

<a name="21.6.17"></a>

## <small>21.6.17 (2020-08-28)</small>

- Fix: fixing Modals for Web Components ([0470c40](https://github.com/wtw-im/es-components/commit/0470c40))

<a name="21.6.16"></a>

## <small>21.6.16 (2020-08-27)</small>

- Update: matching bda-design-system animation and mobile styles ([a30b0f1](https://github.com/wtw-im/es-components/commit/a30b0f1))

<a name="21.6.15"></a>

## <small>21.6.15 (2020-08-27)</small>

- Fix: matching bda-design modal animations ([275d5f2](https://github.com/wtw-im/es-components/commit/275d5f2))
- Fix: moving scrolling to whole modal rather than inner content ([16be25e](https://github.com/wtw-im/es-components/commit/16be25e))
- Fix: not using buttons for text addons ([0401004](https://github.com/wtw-im/es-components/commit/0401004))
- Fix: not using overflow: scroll when we're not at 100% height ([f0654bf](https://github.com/wtw-im/es-components/commit/f0654bf))
- Fix: using transform instead of top for fade-in ([0dd009b](https://github.com/wtw-im/es-components/commit/0dd009b))
- Build: updating snapshots for mobile tests ([50e0b8d](https://github.com/wtw-im/es-components/commit/50e0b8d))
- Update: reworking modals so they scroll in mobile view ([ffc16df](https://github.com/wtw-im/es-components/commit/ffc16df))

<a name="21.6.14"></a>

## <small>21.6.14 (2020-08-26)</small>

- Update: add default day prop when day input is not included ([c2989a7](https://github.com/wtw-im/es-components/commit/c2989a7))

<a name="21.6.13"></a>

## <small>21.6.13 (2020-08-26)</small>

- Fix: address state issues in some component's md files ([5652fd5](https://github.com/wtw-im/es-components/commit/5652fd5))

<a name="21.6.12"></a>

## <small>21.6.12 (2020-08-25)</small>

- Fix: use text-decoration for PopoverLink ([b6bfb2c](https://github.com/wtw-im/es-components/commit/b6bfb2c))

<a name="21.6.11"></a>

## <small>21.6.11 (2020-08-25)</small>

- Upgrade: Bump prismjs from 1.20.0 to 1.21.0 in /packages/es-components ([f9bd373](https://github.com/wtw-im/es-components/commit/f9bd373))

<a name="21.6.10"></a>

## <small>21.6.10 (2020-08-25)</small>

- perf: updating styled-components dependency range ([516c0ed](https://github.com/wtw-im/es-components/commit/516c0ed))

<a name="21.6.9"></a>

## <small>21.6.9 (2020-08-19)</small>

- Adding icon definition for reply-arrow. ([e0378ac](https://github.com/wtw-im/es-components/commit/e0378ac))

<a name="21.6.8"></a>

## <small>21.6.8 (2020-08-18)</small>

- Build: updating useWindowWidth tests ([90c8734](https://github.com/wtw-im/es-components/commit/90c8734))
- Fix: correctly calculating window width; resolves #467 ([280513a](https://github.com/wtw-im/es-components/commit/280513a)), closes [#467](https://github.com/wtw-im/es-components/issues/467)

<a name="21.6.7"></a>

## <small>21.6.7 (2020-08-17)</small>

- New: Addition of the Switch component ([37a8310](https://github.com/wtw-im/es-components/commit/37a8310))

<a name="21.6.6"></a>

## <small>21.6.6 (2020-08-11)</small>

- Update: Adding optional alwaysShowIcon to notification ([11d3763](https://github.com/wtw-im/es-components/commit/11d3763))

<a name="21.6.5"></a>

## <small>21.6.5 (2020-07-30)</small>

- Initial commit ([77516c4](https://github.com/wtw-im/es-components/commit/77516c4))
- Merge branch 'master' of https://github.com/WTW-IM/es-components into slidingpane-mobile-support ([4eef530](https://github.com/wtw-im/es-components/commit/4eef530))
- Removed some un-needed css. ([b070b71](https://github.com/wtw-im/es-components/commit/b070b71))

<a name="21.6.4"></a>

## <small>21.6.4 (2020-07-30)</small>

- Build: updating lerna version ([22e3647](https://github.com/wtw-im/es-components/commit/22e3647))
- Build: updating lerna version in lerna.config ([ddc4d27](https://github.com/wtw-im/es-components/commit/ddc4d27))
- Upgrade: upgrading packages for npm security ([3a25277](https://github.com/wtw-im/es-components/commit/3a25277))

<a name="21.6.3"></a>

## <small>21.6.3 (2020-07-30)</small>

- Build: updating lerna version in lerna.config ([ddc4d27](https://github.com/wtw-im/es-components/commit/ddc4d27))
- Upgrade: upgrading packages for npm security ([3a25277](https://github.com/wtw-im/es-components/commit/3a25277))

# Change Log

All notable changes to this project will be documented in this file.
See [Conventional Commits](https://conventionalcommits.org) for commit guidelines.

## [21.6.1](https://github.com/wtw-im/es-components/compare/v21.6.0...v21.6.1) (2020-07-30)

### Upgrade

- Bump elliptic from 6.5.0 to 6.5.3 in /packages/es-components ([562a22e883f7ca177af4e2e37b4f210b60fbf50b](https://github.com/wtw-im/es-components/commit/562a22e883f7ca177af4e2e37b4f210b60fbf50b))

# [21.6.0](https://github.com/wtw-im/es-components/compare/v21.5.4...v21.6.0) (2020-07-28)

### New

- finished skeleton tile, cleaned up dev mess ([ca0fb460dbcaeea0208d858d7356f3ac51a1a2c1](https://github.com/wtw-im/es-components/commit/ca0fb460dbcaeea0208d858d7356f3ac51a1a2c1))
- skeleton tile basic shape ([0c23a730119d272b08aa1740a067d9307fdb1dba](https://github.com/wtw-im/es-components/commit/0c23a730119d272b08aa1740a067d9307fdb1dba))

### Update

- implementing LoadingSkeleton and LoadingSkeleton.Shape ([1e7dadeabc7f0e233e39f31ed415919d70600117](https://github.com/wtw-im/es-components/commit/1e7dadeabc7f0e233e39f31ed415919d70600117))
- removing unnecessary 'children' declaration for LoadingSkeleton ([a9d4d5e572dc978ab49f6359c21c6b6b7a749d5f](https://github.com/wtw-im/es-components/commit/a9d4d5e572dc978ab49f6359c21c6b6b7a749d5f))
- renaming SkeletonTile to LoadingSkeleton ([54b4763976170fe9cbb4d77937a477d8f21f7455](https://github.com/wtw-im/es-components/commit/54b4763976170fe9cbb4d77937a477d8f21f7455))
- reordering styles, increasing animation length ([4695d6cf2054c0145a67a4aa4f8e06e8904a33d2](https://github.com/wtw-im/es-components/commit/4695d6cf2054c0145a67a4aa4f8e06e8904a33d2))

## [21.5.4](https://github.com/wtw-im/es-components/compare/v21.5.3...v21.5.4) (2020-07-24)

### Update

- adding PageHeading component ([f9f8579871785bbf13f08309fc3ddb5c7d8a1fbb](https://github.com/wtw-im/es-components/commit/f9f8579871785bbf13f08309fc3ddb5c7d8a1fbb))

## [21.5.3](https://github.com/wtw-im/es-components/compare/v21.5.2...v21.5.3) (2020-07-15)

### Update

- updating build dependencies and styled components ([55ef668997ceee5c8df830c257a705cd3ab65bd2](https://github.com/wtw-im/es-components/commit/55ef668997ceee5c8df830c257a705cd3ab65bd2))

## [21.5.2](https://github.com/wtw-im/es-components/compare/v21.5.1...v21.5.2) (2020-06-30)

### Fix

- removed sticky hover effect on mobile buttons ([0aac507a539c69098ed2b5be3d586d4b55cd8ba3](https://github.com/wtw-im/es-components/commit/0aac507a539c69098ed2b5be3d586d4b55cd8ba3))

## [21.5.1](https://github.com/wtw-im/es-components/compare/v21.5.0...v21.5.1) (2020-06-26)

### Docs

- detailed DateInput defaultValue usage ([336b6ba8c5d57419cfc66ad9cb6c347900474604](https://github.com/wtw-im/es-components/commit/336b6ba8c5d57419cfc66ad9cb6c347900474604))

### Update

- allow additional props to pass through HorizontalScrollWrapper ([0828738f989a9a0238f0097d21d9f968da15e0a6](https://github.com/wtw-im/es-components/commit/0828738f989a9a0238f0097d21d9f968da15e0a6))

### Upgrade

- Bump websocket-extensions in /packages/es-components ([422510e2ae7c84b027cce1162fed4bf7f3170df6](https://github.com/wtw-im/es-components/commit/422510e2ae7c84b027cce1162fed4bf7f3170df6))

# [21.5.0](https://github.com/wtw-im/es-components/compare/v21.4.5...v21.5.0) (2020-06-26)

### Docs

- added some padding to horizontalScrollWrapper demo ([00b33103b3e53ab891136beffac9839db348765a](https://github.com/wtw-im/es-components/commit/00b33103b3e53ab891136beffac9839db348765a))

### New

- adding a scrollable horizontal menu ([383b4a3e6a26408dfe545c865d22938e596affb5](https://github.com/wtw-im/es-components/commit/383b4a3e6a26408dfe545c865d22938e596affb5))

### Update

- added slideAmount prop to horizontalscrollmenu ([eca32f5950322d1b69f2748d20aacc7fcb5102af](https://github.com/wtw-im/es-components/commit/eca32f5950322d1b69f2748d20aacc7fcb5102af))
- export new component ([c4bef0497117eaab034646137c4f6743a280261a](https://github.com/wtw-im/es-components/commit/c4bef0497117eaab034646137c4f6743a280261a))
- handle tabbing through contents ([9fa94938e335e3967476611c8aaddb240b494c5d](https://github.com/wtw-im/es-components/commit/9fa94938e335e3967476611c8aaddb240b494c5d))
- making the scrolling when dragging smoother ([9764e7fd682141f1288420cd899bdf48f62bb370](https://github.com/wtw-im/es-components/commit/9764e7fd682141f1288420cd899bdf48f62bb370))
- moved horizontalscrollmenu to horizontalscrollwrapper ([b2658696a8d356c6ab1e99f7b4dc6d054d34ce62](https://github.com/wtw-im/es-components/commit/b2658696a8d356c6ab1e99f7b4dc6d054d34ce62))
- use styled component's css prop instead of style ([f3c8e085f30e6073dcbbf4f28ceb7ffb7732eaea](https://github.com/wtw-im/es-components/commit/f3c8e085f30e6073dcbbf4f28ceb7ffb7732eaea))

## [21.4.5](https://github.com/wtw-im/es-components/compare/v21.4.4...v21.4.5) (2020-06-23)

### Update

- minor change to iconButton to remove a Chrome effect ([d45e2e4aea0295bb64014167bdb955060d903850](https://github.com/wtw-im/es-components/commit/d45e2e4aea0295bb64014167bdb955060d903850))

## [21.4.4](https://github.com/wtw-im/es-components/compare/v21.4.3...v21.4.4) (2020-06-23)

### Fix

- pass class names through to modal ([90e8c8c2432121b12e382013930806b5a7d6adc2](https://github.com/wtw-im/es-components/commit/90e8c8c2432121b12e382013930806b5a7d6adc2))

## [21.4.3](https://github.com/wtw-im/es-components/compare/v21.4.2...v21.4.3) (2020-06-19)

### Update

- style changes to IconButton ([afb108a316040b3287fd2cbd30102a9c117b57a3](https://github.com/wtw-im/es-components/commit/afb108a316040b3287fd2cbd30102a9c117b57a3))

## [21.4.2](https://github.com/wtw-im/es-components/compare/v21.4.1...v21.4.2) (2020-06-11)

### Fix

- Progress tracker Steps mobile styling (fixes: WE-8779) ([5c6b3a6e1766eb83a7f41714c5e168929bf4a07f](https://github.com/wtw-im/es-components/commit/5c6b3a6e1766eb83a7f41714c5e168929bf4a07f))
- Progress tracker Steps mobile styling (fixes: WE-8779) ([fb32e672d17570652cdb2d7de9a0d52a2dabc4ea](https://github.com/wtw-im/es-components/commit/fb32e672d17570652cdb2d7de9a0d52a2dabc4ea))

## [21.4.1](https://github.com/wtw-im/es-components/compare/v21.4.0...v21.4.1) (2020-06-11)

### Fix

- ProgressTracker step widths too big (fixes: WE-8779) ([ae5995d616bd21ff311895bb3e889d0798f948c8](https://github.com/wtw-im/es-components/commit/ae5995d616bd21ff311895bb3e889d0798f948c8))
- ProgressTracker step widths too big (fixes: WE-8779) ([75fde9f599ef7c8c6697dfc19b23ea3349687cb3](https://github.com/wtw-im/es-components/commit/75fde9f599ef7c8c6697dfc19b23ea3349687cb3))
- ProgressTracker step widths too big (fixes: WE-8779) ([5dcf83c3a643dfdc34d1e34854150d20d8fff3e7](https://github.com/wtw-im/es-components/commit/5dcf83c3a643dfdc34d1e34854150d20d8fff3e7))

# [21.4.0](https://github.com/wtw-im/es-components/compare/v21.3.1...v21.4.0) (2020-06-10)

### New

- adding the IconButton component ([95ff055f3669cc96fa4f45665ea503f03c5e50cf](https://github.com/wtw-im/es-components/commit/95ff055f3669cc96fa4f45665ea503f03c5e50cf))

## [21.3.1](https://github.com/wtw-im/es-components/compare/v21.3.0...v21.3.1) (2020-06-10)

### Fix

- logic uses white for base only notifications ([4cac7041c8d9f11764f4950a29942f143ed74fbd](https://github.com/wtw-im/es-components/commit/4cac7041c8d9f11764f4950a29942f143ed74fbd))

# [21.3.0](https://github.com/wtw-im/es-components/compare/v21.2.2...v21.3.0) (2020-06-05)

### New

- adding tests for prompt. (refs TW-56968) ([10c81f785d036da01da0cd932968543c1c4e6110](https://github.com/wtw-im/es-components/commit/10c81f785d036da01da0cd932968543c1c4e6110))
- prompt for read aloud and do not read aloud text. (refs TW-56968) ([cc2692d8113406b1495b3b1873067272f9b62311](https://github.com/wtw-im/es-components/commit/cc2692d8113406b1495b3b1873067272f9b62311))
- remove media query and update prop (refs TW-56968) ([e02e359cd41f9d384ee8a5e7ed0cce3ba3f6e2ff](https://github.com/wtw-im/es-components/commit/e02e359cd41f9d384ee8a5e7ed0cce3ba3f6e2ff))

### Update

- format message for agent text (refs: TW-56968) ([b0e0372b78d8923bfda4bd5d350132df710cb3f6](https://github.com/wtw-im/es-components/commit/b0e0372b78d8923bfda4bd5d350132df710cb3f6))
- update Prompt colors (refs: TW-56968) ([a2e59c522b96e5c7d48b03a0ef82ea69cd27c6d6](https://github.com/wtw-im/es-components/commit/a2e59c522b96e5c7d48b03a0ef82ea69cd27c6d6))

## [19.0.121](https://github.com/wtw-im/es-components/compare/v19.0.120...v19.0.121) (2020-03-25)

## [19.0.120](https://github.com/wtw-im/es-components/compare/v19.0.119...v19.0.120) (2020-03-25)

### Fix

- stop default month from being set in DateInput ([a1a97ce82706bc708eaa9a1b13a9929b4ef03e91](https://github.com/wtw-im/es-components/commit/a1a97ce82706bc708eaa9a1b13a9929b4ef03e91))
- stop default month from being set in DateInput ([d3e978390996640da9efd06d2f9cdb8a3b54e449](https://github.com/wtw-im/es-components/commit/d3e978390996640da9efd06d2f9cdb8a3b54e449))
- stop default month from being set in DateInput ([dba240660d53c64972dfaa6579b0a0d830df7024](https://github.com/wtw-im/es-components/commit/dba240660d53c64972dfaa6579b0a0d830df7024))
- stop default month from being set in DateInput ([8b58b63dadee2e1c37410db11fc33016eae21c3b](https://github.com/wtw-im/es-components/commit/8b58b63dadee2e1c37410db11fc33016eae21c3b))

## [19.0.119](https://github.com/wtw-im/es-components/compare/v19.0.118...v19.0.119) (2020-03-24)

### Fix

- updated icon fontfamily reference ([2fa2f471df2d7d1d4bffaa28007ca79aa1ed0af3](https://github.com/wtw-im/es-components/commit/2fa2f471df2d7d1d4bffaa28007ca79aa1ed0af3))

### Update

- audit vulnerability updates ([84a550043576f5acc6443d515366ac6364d1dc45](https://github.com/wtw-im/es-components/commit/84a550043576f5acc6443d515366ac6364d1dc45))

### UPDATE

- Renaming typreface, adding 'glasses' icon to set. ([ef6033f0bd514f4c7d547d2f3b51428fd3470b87](https://github.com/wtw-im/es-components/commit/ef6033f0bd514f4c7d547d2f3b51428fd3470b87))

### Upgrade

- Bump acorn from 5.7.3 to 5.7.4 in /packages/es-components ([df4b8ef341609bd7d294b624019a7b56e2e993fc](https://github.com/wtw-im/es-components/commit/df4b8ef341609bd7d294b624019a7b56e2e993fc))

## [19.0.118](https://github.com/wtw-im/es-components/compare/v19.0.117...v19.0.118) (2020-02-27)

## [19.0.117](https://github.com/wtw-im/es-components/compare/v19.0.116...v19.0.117) (2020-02-26)

### New

- anchor component ([8b86a486d6ffde627b2ac6a540bbd2b0bc846c66](https://github.com/wtw-im/es-components/commit/8b86a486d6ffde627b2ac6a540bbd2b0bc846c66))

### UPDATE

- Adding 'clear-filters' icon. ([095b82f0ff1779878d71f1bf2d3b08d2ed4fe3b8](https://github.com/wtw-im/es-components/commit/095b82f0ff1779878d71f1bf2d3b08d2ed4fe3b8))

## [19.0.116](https://github.com/wtw-im/es-components/compare/v19.0.115...v19.0.116) (2020-02-26)

## [19.0.115](https://github.com/wtw-im/es-components/compare/v19.0.114...v19.0.115) (2020-02-21)

### Fix

- dropdownButton inline ([17c2ec43ed17e0a24c682b1e0b0506937617cfd8](https://github.com/wtw-im/es-components/commit/17c2ec43ed17e0a24c682b1e0b0506937617cfd8))
- sideNav usage of isVertical prop ([6cdf3e18a3bad1ce3dbca1b56b5cd12ded319957](https://github.com/wtw-im/es-components/commit/6cdf3e18a3bad1ce3dbca1b56b5cd12ded319957))
- various console warnings ([5dd6b6676227c4113687e70f943b5242c6676bc4](https://github.com/wtw-im/es-components/commit/5dd6b6676227c4113687e70f943b5242c6676bc4))

### Update

- sidenav padding on child element instead of li ([e5fad24599747e520aec2dc0f723ab0c5271e00b](https://github.com/wtw-im/es-components/commit/e5fad24599747e520aec2dc0f723ab0c5271e00b))

### UPDATE

- adding 'trust' icon ([fe0f494f47ae76fe87af4b487031168707a8172f](https://github.com/wtw-im/es-components/commit/fe0f494f47ae76fe87af4b487031168707a8172f))

## [19.0.114](https://github.com/wtw-im/es-components/compare/v19.0.113...v19.0.114) (2020-01-30)

### Fix

- move prepended e from new icon definitions ([d0212e31269b840082b3620fa858ff683c7dfbc8](https://github.com/wtw-im/es-components/commit/d0212e31269b840082b3620fa858ff683c7dfbc8))

## [19.0.113](https://github.com/wtw-im/es-components/compare/v19.0.112...v19.0.113) (2020-01-22)

### Update

- add icon definitions with new icons ([c2a7d7b035a62b94aa7649123696b271f20cf295](https://github.com/wtw-im/es-components/commit/c2a7d7b035a62b94aa7649123696b271f20cf295))

## [19.0.112](https://github.com/wtw-im/es-components/compare/v19.0.111...v19.0.112) (2020-01-22)

## [19.0.111](https://github.com/wtw-im/es-components/compare/v19.0.110...v19.0.111) (2020-01-17)

## [19.0.110](https://github.com/wtw-im/es-components/compare/v19.0.109...v19.0.110) (2020-01-14)

### Update

- give popover a higher z-index ([2ab194710ef0df0494a4f1c9fc75615a17500669](https://github.com/wtw-im/es-components/commit/2ab194710ef0df0494a4f1c9fc75615a17500669))

## [19.0.109](https://github.com/wtw-im/es-components/compare/v19.0.108...v19.0.109) (2020-01-10)

### New

- checkboxGroup ([bc76cb1c1714a5baf79c27d2e0694657995322ce](https://github.com/wtw-im/es-components/commit/bc76cb1c1714a5baf79c27d2e0694657995322ce))

## [19.0.108](https://github.com/wtw-im/es-components/compare/v19.0.107...v19.0.108) (2020-01-08)

## [19.0.107](https://github.com/wtw-im/es-components/compare/v19.0.106...v19.0.107) (2019-12-12)

## [19.0.106](https://github.com/wtw-im/es-components/compare/v19.0.105...v19.0.106) (2019-12-04)

### Update

- exports Star Rating Explaination component ([348ba589d2e3020f86a4abf3f30aa1bbca3ca076](https://github.com/wtw-im/es-components/commit/348ba589d2e3020f86a4abf3f30aa1bbca3ca076))

## [19.0.105](https://github.com/wtw-im/es-components/compare/v19.0.104...v19.0.105) (2019-12-02)

### Fix

- textbox append/prepend buttons no longer fire submit ([596cf55dd5b7fbc7ea892fd9528a43bf63433e0c](https://github.com/wtw-im/es-components/commit/596cf55dd5b7fbc7ea892fd9528a43bf63433e0c))

## [19.0.104](https://github.com/wtw-im/es-components/compare/v19.0.103...v19.0.104) (2019-10-29)

### New

- add StarRating component to Patterns ([b16519c8c4cdf6523c21fbbcd789d09c7f0c9962](https://github.com/wtw-im/es-components/commit/b16519c8c4cdf6523c21fbbcd789d09c7f0c9962))

## [19.0.103](https://github.com/wtw-im/es-components/compare/v19.0.102...v19.0.103) (2019-10-28)

### Update

- buttong focus outline styles ([9f7b6b4b2755232e5bfe3f4b814214f109072e28](https://github.com/wtw-im/es-components/commit/9f7b6b4b2755232e5bfe3f4b814214f109072e28))

## [19.0.102](https://github.com/wtw-im/es-components/compare/v19.0.101...v19.0.102) (2019-10-22)

### New

- add progress tracker ([83982e1ac590c6efb8d154a4c97bdb09c3a7c860](https://github.com/wtw-im/es-components/commit/83982e1ac590c6efb8d154a4c97bdb09c3a7c860))

## [19.0.101](https://github.com/wtw-im/es-components/compare/v19.0.100...v19.0.101) (2019-10-18)

### Fix

- fix SlidingPane close button accessibility ([2dcc6ee65900f47998e3fafb6ece90700a7515b9](https://github.com/wtw-im/es-components/commit/2dcc6ee65900f47998e3fafb6ece90700a7515b9))

## [19.0.100](https://github.com/wtw-im/es-components/compare/v19.0.99...v19.0.100) (2019-10-15)

### Update

- adding ability to customize styles in SlidingPane ([1306efc03d6b60270502f8d4feee365e9035e4d2](https://github.com/wtw-im/es-components/commit/1306efc03d6b60270502f8d4feee365e9035e4d2))
- sliding pane refactoring ([8f61da457f331fb0719b60db49322ae3cfe28a7f](https://github.com/wtw-im/es-components/commit/8f61da457f331fb0719b60db49322ae3cfe28a7f))

## [21.2.2](https://github.com/wtw-im/es-components/compare/v21.2.1...v21.2.2) (2020-06-03)

### Update

- Adding defs for 'play', 'pause', and 'skip-to-start' icons. ([23421d3b4406a40dca67f6590f25dbc2ad54771c](https://github.com/wtw-im/es-components/commit/23421d3b4406a40dca67f6590f25dbc2ad54771c))

## [21.2.1](https://github.com/wtw-im/es-components/compare/v21.2.0...v21.2.1) (2020-06-02)

### Fix

- classNames properly applied to ToggleButton ([414e6d0801de557027b968c25d4274d0152b8a6f](https://github.com/wtw-im/es-components/commit/414e6d0801de557027b968c25d4274d0152b8a6f))

# [21.2.0](https://github.com/wtw-im/es-components/compare/v21.1.7...v21.2.0) (2020-06-01)

### Build

- ensuring we skip creation of docs dir on build when not needed ([e38ecd13beede60ff09301095eca45966a191f2e](https://github.com/wtw-im/es-components/commit/e38ecd13beede60ff09301095eca45966a191f2e))

### Docs

- added splitbuttondropdown disclaimer ([eeadfdb14e2aef2bc473c919f5899e9520f3aadc](https://github.com/wtw-im/es-components/commit/eeadfdb14e2aef2bc473c919f5899e9520f3aadc))

### Fix

- button block property and default mobile style ([6932f0fffc931884acf8b7babd4ce5739ed6ef5d](https://github.com/wtw-im/es-components/commit/6932f0fffc931884acf8b7babd4ce5739ed6ef5d))

### New

- mobileBlock prop added to Button ([fd4e85ae9329851f8b88cb58046177c186b7fa1c](https://github.com/wtw-im/es-components/commit/fd4e85ae9329851f8b88cb58046177c186b7fa1c))

## [21.1.7](https://github.com/wtw-im/es-components/compare/v21.1.6...v21.1.7) (2020-05-29)

### UPDATE

- Adding defs for 'desktop', 'confusion', 'idea', and 'spouse' icons. ([20bc461844b8a1590638101b050365f1f48d7e11](https://github.com/wtw-im/es-components/commit/20bc461844b8a1590638101b050365f1f48d7e11))

## [21.1.6](https://github.com/wtw-im/es-components/compare/v21.1.5...v21.1.6) (2020-05-27)

### Update

- adding a default type for Textbox ([b57a8123a73f56615c02770e0905e8f1fd671975](https://github.com/wtw-im/es-components/commit/b57a8123a73f56615c02770e0905e8f1fd671975))
- using default prop over manually setting type prop in Textbox ([8be6e9281d1dbed54682a790ffe75dcde36a8a7b](https://github.com/wtw-im/es-components/commit/8be6e9281d1dbed54682a790ffe75dcde36a8a7b))

## [21.1.5](https://github.com/wtw-im/es-components/compare/v21.1.4...v21.1.5) (2020-05-15)

### Update

- allow Modals to be used in Web Components without an extra ref ([fa6bc54cdf9dda17611485679086fb3017715538](https://github.com/wtw-im/es-components/commit/fa6bc54cdf9dda17611485679086fb3017715538))
- using empty dependency array for useRootNode ref ([604ecd12103a1ceafcb41fe9ca0c5c5253e2cc40](https://github.com/wtw-im/es-components/commit/604ecd12103a1ceafcb41fe9ca0c5c5253e2cc40))

## [21.1.4](https://github.com/wtw-im/es-components/compare/v21.1.3...v21.1.4) (2020-05-15)

### Docs

- interstitial UI and markdown code blocks ([fa3304e1558d2487f1eeb37e47e1e4dd8966d945](https://github.com/wtw-im/es-components/commit/fa3304e1558d2487f1eeb37e47e1e4dd8966d945))

### Update

- used await for Promise and non-Promise values ([a32f8620505e8bb74ecf8115ac723c4735aec1c5](https://github.com/wtw-im/es-components/commit/a32f8620505e8bb74ecf8115ac723c4735aec1c5))

## [21.1.3](https://github.com/wtw-im/es-components/compare/v21.1.2...v21.1.3) (2020-05-13)

### Fix

- exporting FullColorIcon from index ([87694e040e30aafa858993163aa55e22b95203ad](https://github.com/wtw-im/es-components/commit/87694e040e30aafa858993163aa55e22b95203ad))

## [21.1.2](https://github.com/wtw-im/es-components/compare/v21.1.1...v21.1.2) (2020-05-12)

### Update

- adds ability to pass a parent node to Star Ratings ([535d61bcd843304d2ad67b64f2d88754cda40664](https://github.com/wtw-im/es-components/commit/535d61bcd843304d2ad67b64f2d88754cda40664))

## [21.1.1](https://github.com/wtw-im/es-components/compare/v21.1.0...v21.1.1) (2020-05-12)

### Build

- ensuring that the docs folder exists when styleguide build runs ([9b11c8240d71360ff6f54ab441324f727276f41d](https://github.com/wtw-im/es-components/commit/9b11c8240d71360ff6f54ab441324f727276f41d))

# [21.1.0](https://github.com/wtw-im/es-components/compare/v21.0.11...v21.1.0) (2020-05-12)

### Build

- removing full-color-icons from the base rollup config ([02d9f1de8f03338c817becb6a3a664b14d9f3a3a](https://github.com/wtw-im/es-components/commit/02d9f1de8f03338c817becb6a3a664b14d9f3a3a))
- removing unused dependencies ([dfa202c1f8fad64dceb8d0b871345b8035a41c00](https://github.com/wtw-im/es-components/commit/dfa202c1f8fad64dceb8d0b871345b8035a41c00))

### Docs

- adding filtering to the icons ([21bc657f954192ee2eb19db5d9e8ac92d696ca78](https://github.com/wtw-im/es-components/commit/21bc657f954192ee2eb19db5d9e8ac92d696ca78))
- ensuring we don't add the docs folder in git ([f1c6db34b5e7b1b00fc37cec2412be7b43a6ba0e](https://github.com/wtw-im/es-components/commit/f1c6db34b5e7b1b00fc37cec2412be7b43a6ba0e))
- finishing alphabetizing Full Color Icons page styles ([0715e51afa9735c41a01c827c6b5721d87c6e632](https://github.com/wtw-im/es-components/commit/0715e51afa9735c41a01c827c6b5721d87c6e632))
- getting rollup to work appropriately for Full Color Icons ([4c1217afbc90fdd9a79e811a64c5ecf5d9de31e9](https://github.com/wtw-im/es-components/commit/4c1217afbc90fdd9a79e811a64c5ecf5d9de31e9))

### New

- initial pass at FullColorIcon ([51e01e963de3863dbabc12ef7be3aaff05a26a96](https://github.com/wtw-im/es-components/commit/51e01e963de3863dbabc12ef7be3aaff05a26a96))

### Update

- adding a Full Color Icons page ([6ff21de5f32164782bc3d6fb8f372102b87a7659](https://github.com/wtw-im/es-components/commit/6ff21de5f32164782bc3d6fb8f372102b87a7659))
- ordering styles alphabetically in Full Color Icon ([3b915bc80902f6607f2ba1ae0131d998b361c50d](https://github.com/wtw-im/es-components/commit/3b915bc80902f6607f2ba1ae0131d998b361c50d))
- refactor around icons retrieval for simplicity ([addc6d37e290d16292a4e34d4e376b153e21fc8a](https://github.com/wtw-im/es-components/commit/addc6d37e290d16292a4e34d4e376b153e21fc8a))
- using flex for FullColorIcon ([ccb77e33ee19f1a8b358af67604c1008ed71f18e](https://github.com/wtw-im/es-components/commit/ccb77e33ee19f1a8b358af67604c1008ed71f18e))
- utilizing CDN resources for FullColorIcon ([4b00647d50d8ba5ad1f76621140e6173611c10f3](https://github.com/wtw-im/es-components/commit/4b00647d50d8ba5ad1f76621140e6173611c10f3))

## [21.0.11](https://github.com/wtw-im/es-components/compare/v21.0.10...v21.0.11) (2020-05-06)

### Update

- added flatLeftEdge & flatRightEdge to Button ([3cca3c4cdd710fb5c80e4dda11a379045b6f948e](https://github.com/wtw-im/es-components/commit/3cca3c4cdd710fb5c80e4dda11a379045b6f948e))

## [21.0.10](https://github.com/wtw-im/es-components/compare/v21.0.9...v21.0.10) (2020-04-28)

### Update

- adding restyleAnchors to allow users to stop anchor restyling ([058f4a3d09856330609442f7e7b290d27b1afcbe](https://github.com/wtw-im/es-components/commit/058f4a3d09856330609442f7e7b290d27b1afcbe))

## [21.0.9](https://github.com/wtw-im/es-components/compare/v21.0.8...v21.0.9) (2020-04-27)

### Update

- only render modal if it should show ([432933ac13803c5d83938e7c25210ddc2dfc508f](https://github.com/wtw-im/es-components/commit/432933ac13803c5d83938e7c25210ddc2dfc508f))

## [21.0.8](https://github.com/wtw-im/es-components/compare/v21.0.7...v21.0.8) (2020-04-23)

### Fix

- nest styles to prevent css collisions ([da37693dab5080cf4f3d45692515ff9fdd0b491b](https://github.com/wtw-im/es-components/commit/da37693dab5080cf4f3d45692515ff9fdd0b491b))

## [21.0.7](https://github.com/wtw-im/es-components/compare/v21.0.6...v21.0.7) (2020-04-21)

### Update

- removing PropTypes as global dependency ([7f57a29c4c03785e3447e92392456f7e392f2e8f](https://github.com/wtw-im/es-components/commit/7f57a29c4c03785e3447e92392456f7e392f2e8f))

## [21.0.6](https://github.com/wtw-im/es-components/compare/v21.0.5...v21.0.6) (2020-04-21)

### Update

- add prop to popover for enabling/disabling events ([b454550e909a1e0f570cc1189778744d5a44e782](https://github.com/wtw-im/es-components/commit/b454550e909a1e0f570cc1189778744d5a44e782))
- allow popover to be fixed position ([e4a57f31d409ccdc33b955283457b4e98108b4ed](https://github.com/wtw-im/es-components/commit/e4a57f31d409ccdc33b955283457b4e98108b4ed))

## [21.0.5](https://github.com/wtw-im/es-components/compare/v21.0.4...v21.0.5) (2020-04-20)

### Fix

- utilizing upstream styles and classes in Notifications ([c31c24deab6e4ad1bf53812b00cabb5a7b215881](https://github.com/wtw-im/es-components/commit/c31c24deab6e4ad1bf53812b00cabb5a7b215881))

### Update

- adding some tests around Notification styles and classes ([c928915db0b6c8a1f2ab9ebf8e0cca76d0623de7](https://github.com/wtw-im/es-components/commit/c928915db0b6c8a1f2ab9ebf8e0cca76d0623de7))

## [21.0.4](https://github.com/wtw-im/es-components/compare/v21.0.3...v21.0.4) (2020-04-17)

**Note:** Version bump only for package es-components

## [21.0.3](https://github.com/wtw-im/es-components/compare/v21.0.2...v21.0.3) (2020-04-15)

### Update

- switch underlying Modal implementation ([ec5e848fbab5641b4e2a3db251cf1d295790e08a](https://github.com/wtw-im/es-components/commit/ec5e848fbab5641b4e2a3db251cf1d295790e08a))

## [21.0.2](https://github.com/wtw-im/es-components/compare/v21.0.1...v21.0.2) (2020-04-15)

### Update

- making parentNode unnecessary in Popovers ([7ee1e19a6ff74b83b0c8043d87e3d667a8570227](https://github.com/wtw-im/es-components/commit/7ee1e19a6ff74b83b0c8043d87e3d667a8570227))

## [21.0.1](https://github.com/wtw-im/es-components/compare/v21.0.0...v21.0.1) (2020-04-14)

### Build

- ensuring styleguidist works in IE ([9a30821d70cad4f7d4fe95989848bea83cd21e7d](https://github.com/wtw-im/es-components/commit/9a30821d70cad4f7d4fe95989848bea83cd21e7d))

### Fix

- implementing getRootNode polyfill; resolves #414 ([6cce983969fddda386b5efe336b68fa60d82502c](https://github.com/wtw-im/es-components/commit/6cce983969fddda386b5efe336b68fa60d82502c)), closes [#414](https://github.com/wtw-im/es-components/issues/414)

# [21.0.0](https://github.com/wtw-im/es-components/compare/v20.0.0...v21.0.0) (2020-04-09)

**Note:** Version bump only for package es-components

# [20.0.0](https://github.com/wtw-im/es-components/compare/v19.1.7...v20.0.0) (2020-04-09)

### Breaking

- extensive theme color changes, renaming of brand colors ([679011e866fd793e48fe428d5fc43758c8c81bcf](https://github.com/wtw-im/es-components/commit/679011e866fd793e48fe428d5fc43758c8c81bcf))
- theme.size -> theme.font, headingSizes moved ([c7b98fef009590378649177b4620450d8efff4ae](https://github.com/wtw-im/es-components/commit/c7b98fef009590378649177b4620450d8efff4ae))

### Docs

- theme and migration updates ([57c300e73dfb7c882ce67554046bdebcbfef38ce](https://github.com/wtw-im/es-components/commit/57c300e73dfb7c882ce67554046bdebcbfef38ce))

### Fix

- dropdown passes className to button ([174d8e80fee3e7f2a1c5748385a812f8ed214e0d](https://github.com/wtw-im/es-components/commit/174d8e80fee3e7f2a1c5748385a812f8ed214e0d))

### New

- migration from v1 to v2 guide ([7c3c16b2f3769efc5b8ce847cad528f2e7c350e6](https://github.com/wtw-im/es-components/commit/7c3c16b2f3769efc5b8ce847cad528f2e7c350e6))

### Update

- answerButton to coordinate with button changes ([0b3761155900e8642da0cc034e32d2b4f783525f](https://github.com/wtw-im/es-components/commit/0b3761155900e8642da0cc034e32d2b4f783525f))
- answerGroup focus color, heading theme use ([63163943938d7486ed34e6d39c2e00906170daa2](https://github.com/wtw-im/es-components/commit/63163943938d7486ed34e6d39c2e00906170daa2))
- button color function refactor ([f26d0d9efbe3529e6815bf49c41f7cb77bdf862f](https://github.com/wtw-im/es-components/commit/f26d0d9efbe3529e6815bf49c41f7cb77bdf862f))
- disabled button styles ([42e2d258569be66e9204d0f532a0a1406ecb4eee](https://github.com/wtw-im/es-components/commit/42e2d258569be66e9204d0f532a0a1406ecb4eee))
- finishing base Button changes ([33571bbbc8902b03f6a91e5683cd037fb7254ebc](https://github.com/wtw-im/es-components/commit/33571bbbc8902b03f6a91e5683cd037fb7254ebc))
- linkButton calcs hover color, removed hover colors from theme ([07da1e1d60c459071d99efaa3223a576d40001fe](https://github.com/wtw-im/es-components/commit/07da1e1d60c459071d99efaa3223a576d40001fe))
- outlineButton styles ([ac7cbb1f5da08ec0a2f56855af25a31bed6f016b](https://github.com/wtw-im/es-components/commit/ac7cbb1f5da08ec0a2f56855af25a31bed6f016b))
- starting new button styles ([4151e7a7bc5e3f683df618953d9d07e53cb87c81](https://github.com/wtw-im/es-components/commit/4151e7a7bc5e3f683df618953d9d07e53cb87c81))
- toggleButton, dropdownButton, actionButton ([850560dd4bc6bf9bbfed683a41e7694f9ec0b52e](https://github.com/wtw-im/es-components/commit/850560dd4bc6bf9bbfed683a41e7694f9ec0b52e))

### Upgrade

- dependency vulnerability updates ([8a64db436fbaa28a81d883146741b6dbd182f7df](https://github.com/wtw-im/es-components/commit/8a64db436fbaa28a81d883146741b6dbd182f7df))

## [19.1.7](https://github.com/wtw-im/es-components/compare/v19.1.6...v19.1.7) (2020-04-08)

### Fix

- update proptypes in popover components ([936cb0e2cf8877bf237edb77d9e2083aada0396f](https://github.com/wtw-im/es-components/commit/936cb0e2cf8877bf237edb77d9e2083aada0396f))

## [19.1.6](https://github.com/wtw-im/es-components/compare/v19.1.5...v19.1.6) (2020-04-08)

### Update

- add parentNode prop to Popover ([e191bdf547f793463a3a0bbf0beb1d6f9c54555d](https://github.com/wtw-im/es-components/commit/e191bdf547f793463a3a0bbf0beb1d6f9c54555d))

## [19.1.5](https://github.com/wtw-im/es-components/compare/v19.1.4...v19.1.5) (2020-04-08)

### Docs

- updated font references in readme ([0753cfc67b22b2d12fb069c8c9f7eb10cd320483](https://github.com/wtw-im/es-components/commit/0753cfc67b22b2d12fb069c8c9f7eb10cd320483))

## [19.1.4](https://github.com/wtw-im/es-components/compare/v19.1.3...v19.1.4) (2020-04-07)

### Fix

- ensuring the ES Components UMD bundle works ([084fc3d4ce46141b1476c28c85e0d0d3c0b6ffa4](https://github.com/wtw-im/es-components/commit/084fc3d4ce46141b1476c28c85e0d0d3c0b6ffa4))

## [19.1.3](https://github.com/wtw-im/es-components/compare/v19.1.2...v19.1.3) (2020-04-02)

### Fix

- remove warnings about controlled inputs for radio buttons ([38cf5ac2e22b9f727ffc7bf0aadf0a0c0b895ac6](https://github.com/wtw-im/es-components/commit/38cf5ac2e22b9f727ffc7bf0aadf0a0c0b895ac6))

## [19.1.2](https://github.com/wtw-im/es-components/compare/v19.1.1...v19.1.2) (2020-03-30)

### Update

- allowing a parentSelector func on SlidingPane ([bcbe10dfb514a0c85c09a84ffee9cfb06008d5fd](https://github.com/wtw-im/es-components/commit/bcbe10dfb514a0c85c09a84ffee9cfb06008d5fd))
- changing useOwnerDocument to useRootNode ([391f280f0b2cb955c9c9adfc4570e7cc19f7eacb](https://github.com/wtw-im/es-components/commit/391f280f0b2cb955c9c9adfc4570e7cc19f7eacb))
- creating the useOwnerDocument hook ([2876b88090fe1c9c22dd2863466f96ab0cdad41e](https://github.com/wtw-im/es-components/commit/2876b88090fe1c9c22dd2863466f96ab0cdad41e))
- setting popover contaienr to ownerDocument when necessary ([0c3211fee7d29cbb3056efac5f8b5b7936438ee8](https://github.com/wtw-im/es-components/commit/0c3211fee7d29cbb3056efac5f8b5b7936438ee8))
- using getRootNode in DropdownButton ([b3e3b61211909cacffb8bd37e467e7c4b5c2b093](https://github.com/wtw-im/es-components/commit/b3e3b61211909cacffb8bd37e467e7c4b5c2b093))
- using rootNode in DateInput ([40a6eef270e7dbd75750d9aaf368d5d8ab6d2ea1](https://github.com/wtw-im/es-components/commit/40a6eef270e7dbd75750d9aaf368d5d8ab6d2ea1))
- using useRootNode in Tooltip ([dfe5d644712bfd0b64cf05aa617f3dfe22b88e1b](https://github.com/wtw-im/es-components/commit/dfe5d644712bfd0b64cf05aa617f3dfe22b88e1b))

## [19.1.1](https://github.com/wtw-im/es-components/compare/v19.1.0...v19.1.1) (2020-03-27)

### Fix

- pass checked attributed to input element ([64fc660ed5300bfea1505b15f8dc2d5e87e43860](https://github.com/wtw-im/es-components/commit/64fc660ed5300bfea1505b15f8dc2d5e87e43860))

# [19.1.0](https://github.com/wtw-im/es-components/compare/v19.0.121...v19.1.0) (2020-03-26)

### New

- adding tests for prompt. (refs TW-56968) ([10c81f785d036da01da0cd932968543c1c4e6110](https://github.com/wtw-im/es-components/commit/10c81f785d036da01da0cd932968543c1c4e6110))
- prompt for read aloud and do not read aloud text. (refs TW-56968) ([cc2692d8113406b1495b3b1873067272f9b62311](https://github.com/wtw-im/es-components/commit/cc2692d8113406b1495b3b1873067272f9b62311))
- remove media query and update prop (refs TW-56968) ([e02e359cd41f9d384ee8a5e7ed0cce3ba3f6e2ff](https://github.com/wtw-im/es-components/commit/e02e359cd41f9d384ee8a5e7ed0cce3ba3f6e2ff))

## [19.0.121](https://github.com/wtw-im/es-components/compare/v19.0.120...v19.0.121) (2020-03-25)

### UPDATE

- Renaming typreface, adding 'glasses' icon to set. ([ef6033f0bd514f4c7d547d2f3b51428fd3470b87](https://github.com/wtw-im/es-components/commit/ef6033f0bd514f4c7d547d2f3b51428fd3470b87))

## [19.0.120](https://github.com/wtw-im/es-components/compare/v19.0.119...v19.0.120) (2020-03-25)

### Fix

- stop default month from being set in DateInput ([a1a97ce82706bc708eaa9a1b13a9929b4ef03e91](https://github.com/wtw-im/es-components/commit/a1a97ce82706bc708eaa9a1b13a9929b4ef03e91))
- stop default month from being set in DateInput ([d3e978390996640da9efd06d2f9cdb8a3b54e449](https://github.com/wtw-im/es-components/commit/d3e978390996640da9efd06d2f9cdb8a3b54e449))
- stop default month from being set in DateInput ([dba240660d53c64972dfaa6579b0a0d830df7024](https://github.com/wtw-im/es-components/commit/dba240660d53c64972dfaa6579b0a0d830df7024))
- stop default month from being set in DateInput ([8b58b63dadee2e1c37410db11fc33016eae21c3b](https://github.com/wtw-im/es-components/commit/8b58b63dadee2e1c37410db11fc33016eae21c3b))

## [19.0.119](https://github.com/wtw-im/es-components/compare/v19.0.118...v19.0.119) (2020-03-24)

### Fix

- updated icon fontfamily reference ([2fa2f471df2d7d1d4bffaa28007ca79aa1ed0af3](https://github.com/wtw-im/es-components/commit/2fa2f471df2d7d1d4bffaa28007ca79aa1ed0af3))

### Update

- audit vulnerability updates ([84a550043576f5acc6443d515366ac6364d1dc45](https://github.com/wtw-im/es-components/commit/84a550043576f5acc6443d515366ac6364d1dc45))

### Upgrade

- Bump acorn from 5.7.3 to 5.7.4 in /packages/es-components ([df4b8ef341609bd7d294b624019a7b56e2e993fc](https://github.com/wtw-im/es-components/commit/df4b8ef341609bd7d294b624019a7b56e2e993fc))

## <small>19.0.118 (2020-02-27)</small>

- Merge branch 'master' into add-clear-filters ([c189d37](https://github.com/wtw-im/es-components/commit/c189d37))
- Merge branch 'master' into add-clear-filters ([9cfcf95](https://github.com/wtw-im/es-components/commit/9cfcf95))
- Update icon-definitions.js ([1092a11](https://github.com/wtw-im/es-components/commit/1092a11))
- UPDATE: Adding 'clear-filters' icon. ([095b82f](https://github.com/wtw-im/es-components/commit/095b82f))

## <small>19.0.117 (2020-02-26)</small>

- New: anchor component ([8b86a48](https://github.com/wtw-im/es-components/commit/8b86a48))

## <small>19.0.116 (2020-02-26)</small>

- Merge branch 'master' into add-trust-icon ([43cdf7d](https://github.com/wtw-im/es-components/commit/43cdf7d))
- UPDATE: adding 'trust' icon ([fe0f494](https://github.com/wtw-im/es-components/commit/fe0f494))

## <small>19.0.115 (2020-02-21)</small>

- Update: sidenav padding on child element instead of li ([e5fad24](https://github.com/wtw-im/es-components/commit/e5fad24))
- Fix: dropdownButton inline ([17c2ec4](https://github.com/wtw-im/es-components/commit/17c2ec4))
- Fix: sideNav usage of isVertical prop ([6cdf3e1](https://github.com/wtw-im/es-components/commit/6cdf3e1))
- Fix: various console warnings ([5dd6b66](https://github.com/wtw-im/es-components/commit/5dd6b66))

## <small>19.0.114 (2020-01-30)</small>

- Fix: move prepended e from new icon definitions ([d0212e3](https://github.com/wtw-im/es-components/commit/d0212e3))

## <small>19.0.113 (2020-01-22)</small>

- Update: add icon definitions with new icons ([c2a7d7b](https://github.com/wtw-im/es-components/commit/c2a7d7b))

## <small>19.0.112 (2020-01-22)</small>

- WE-4504 Add option to ProgressTracker to disable nav styles. ([75b4765](https://github.com/wtw-im/es-components/commit/75b4765))
- WE-4505 Add script for interactive test mode to package.json. Update failing snapshots. ([fee26ea](https://github.com/wtw-im/es-components/commit/fee26ea))

## <small>19.0.111 (2020-01-17)</small>

- pass additional props to Notification components ([4840a64](https://github.com/wtw-im/es-components/commit/4840a64))

## <small>19.0.110 (2020-01-14)</small>

- Update: give popover a higher z-index ([2ab1947](https://github.com/wtw-im/es-components/commit/2ab1947))

## <small>19.0.109 (2020-01-10)</small>

- New: checkboxGroup ([bc76cb1](https://github.com/wtw-im/es-components/commit/bc76cb1))

## <small>19.0.108 (2020-01-08)</small>

- Code cleanup ([546635f](https://github.com/wtw-im/es-components/commit/546635f))
- Updated react-overlays to 2.1.0 ([53723e0](https://github.com/wtw-im/es-components/commit/53723e0))

## <small>19.0.107 (2019-12-12)</small>

**Note:** Version bump only for package es-components

## <small>19.0.106 (2019-12-04)</small>

- Update: exports Star Rating Explaination component ([348ba58](https://github.com/wtw-im/es-components/commit/348ba58))

## <small>19.0.105 (2019-12-02)</small>

- Fix: textbox append/prepend buttons no longer fire submit ([596cf55](https://github.com/wtw-im/es-components/commit/596cf55))

## <small>19.0.104 (2019-10-29)</small>

- New: add StarRating component to Patterns ([b16519c](https://github.com/wtw-im/es-components/commit/b16519c))

## <small>19.0.103 (2019-10-28)</small>

- Update: buttong focus outline styles ([9f7b6b4](https://github.com/wtw-im/es-components/commit/9f7b6b4))

## <small>19.0.102 (2019-10-22)</small>

- Merge branch 'master' into progress-tracker ([28cc1bd](https://github.com/wtw-im/es-components/commit/28cc1bd))
- New: add progress tracker ([83982e1](https://github.com/wtw-im/es-components/commit/83982e1))

## <small>19.0.101 (2019-10-18)</small>

- Fix: fix SlidingPane close button accessibility ([2dcc6ee](https://github.com/wtw-im/es-components/commit/2dcc6ee))

## <small>19.0.100 (2019-10-15)</small>

- Update: adding ability to customize styles in SlidingPane ([1306efc](https://github.com/wtw-im/es-components/commit/1306efc))
- Update: sliding pane refactoring ([8f61da4](https://github.com/wtw-im/es-components/commit/8f61da4))

## <small>19.0.99 (2019-10-14)</small>

- Update: converted some slidingPane styles to styled components ([46c92bb](https://github.com/wtw-im/es-components/commit/46c92bb))

## <small>19.0.98 (2019-10-14)</small>

- New: moving the SlidingPane component from internal repo ([676e1e0](https://github.com/wtw-im/es-components/commit/676e1e0))

## <small>19.0.97 (2019-10-08)</small>

- Update: popovers created on body element ([060fafc](https://github.com/wtw-im/es-components/commit/060fafc))

## <small>19.0.96 (2019-10-08)</small>

- Build: cleaning up some unused dependencies ([e195b30](https://github.com/wtw-im/es-components/commit/e195b30))
- Upgrade: date-fns & react-datepicker ([498610f](https://github.com/wtw-im/es-components/commit/498610f))

## <small>19.0.95 (2019-10-03)</small>

- Update: fixes dateInput clearing itself ([061d804](https://github.com/wtw-im/es-components/commit/061d804))

## <small>19.0.94 (2019-10-03)</small>

- Update: allow inline DropdownButton components ([507ab6a](https://github.com/wtw-im/es-components/commit/507ab6a))

## <small>19.0.93 (2019-10-01)</small>

- Fix: IE11 spinner ([f896e2f](https://github.com/wtw-im/es-components/commit/f896e2f))

## <small>19.0.92 (2019-09-30)</small>

- added inputmode and pattern to Day and Year input components ([84174ad](https://github.com/wtw-im/es-components/commit/84174ad))
- Updated DateInput snapshot ([648588d](https://github.com/wtw-im/es-components/commit/648588d))

## <small>19.0.91 (2019-09-24)</small>

- Update: restrict resize event firing ([a3a1abc](https://github.com/wtw-im/es-components/commit/a3a1abc))

## <small>19.0.90 (2019-09-18)</small>

- Fix: moves RootCloseWrapper in Popover ([dec7f21](https://github.com/wtw-im/es-components/commit/dec7f21))

## <small>19.0.89 (2019-09-17)</small>

- Update: tooltips attach to doc body instead of sibling element ([1001c7f](https://github.com/wtw-im/es-components/commit/1001c7f))

## <small>19.0.88 (2019-09-11)</small>

- Fix: set text-decoration on Button ([8441da8](https://github.com/wtw-im/es-components/commit/8441da8))

## <small>19.0.87 (2019-09-10)</small>

- Build: removed browser field in package.json ([3380c07](https://github.com/wtw-im/es-components/commit/3380c07))

## <small>19.0.86 (2019-09-06)</small>

- Fix: allow null to be used for Drawer children ([5c72a9b](https://github.com/wtw-im/es-components/commit/5c72a9b))

## <small>19.0.85 (2019-08-29)</small>

- Fix: source sans pro family from CDN ([67ec14b](https://github.com/wtw-im/es-components/commit/67ec14b))

## <small>19.0.84 (2019-08-26)</small>

- Fix: sidenav test ([5d6cbcf](https://github.com/wtw-im/es-components/commit/5d6cbcf))
- Fix: styles - firefox double-bold, ie sidenav ([36f4cf8](https://github.com/wtw-im/es-components/commit/36f4cf8))

## <small>19.0.83 (2019-08-21)</small>

- Fix: checkbox/radio label weight ([5857d68](https://github.com/wtw-im/es-components/commit/5857d68))

## <small>19.0.82 (2019-08-21)</small>

- Update: providing fallback to sourcesanspro font ([1d22f0a](https://github.com/wtw-im/es-components/commit/1d22f0a))

## <small>19.0.81 (2019-08-20)</small>

- Update: adds ability to suppress datepicker with prop ([ddf4d21](https://github.com/wtw-im/es-components/commit/ddf4d21))
- Update: minor fix to datepicker markdown and css ([56f1503](https://github.com/wtw-im/es-components/commit/56f1503))

## <small>19.0.80 (2019-08-20)</small>

- Fix: dateInput month/day check logic ([7d41875](https://github.com/wtw-im/es-components/commit/7d41875))

## <small>19.0.79 (2019-08-19)</small>

- Merge remote-tracking branch 'origin/validation-updates' ([0a8dd7a](https://github.com/wtw-im/es-components/commit/0a8dd7a))
- Update: answerGroup button validation styles ([2fbeee9](https://github.com/wtw-im/es-components/commit/2fbeee9))
- Update: CDN links, font references ([7ae51b4](https://github.com/wtw-im/es-components/commit/7ae51b4))
- Update: checkbox/radio validation styles ([ecf83de](https://github.com/wtw-im/es-components/commit/ecf83de))
- Update: textbox validation style ([a7387de](https://github.com/wtw-im/es-components/commit/a7387de))
- New: isValidEmail validator function ([1846b04](https://github.com/wtw-im/es-components/commit/1846b04))

## <small>19.0.78 (2019-08-13)</small>

- Fix: dateInput properly validates empty Day ([c3e66f2](https://github.com/wtw-im/es-components/commit/c3e66f2))

## <small>19.0.77 (2019-08-13)</small>

- Build: include estree-walker in webpack config ([4f09b9f](https://github.com/wtw-im/es-components/commit/4f09b9f))
- Build: removed duplicate babel packages ([e89e28e](https://github.com/wtw-im/es-components/commit/e89e28e))
- Build: switched back to babel-preset-wtw-im ([9295a4f](https://github.com/wtw-im/es-components/commit/9295a4f))
- Build: using rollup for all builds, styleguide working in IE11 ([25d27ad](https://github.com/wtw-im/es-components/commit/25d27ad))
- Fix: newer eslint version errors ([029f839](https://github.com/wtw-im/es-components/commit/029f839))
- Docs: updated require statements to import ([3dee6a5](https://github.com/wtw-im/es-components/commit/3dee6a5))

## <small>19.0.76 (2019-08-08)</small>

- Fix: incrementer issue when thresholds were set to 0 ([13e5d3c](https://github.com/wtw-im/es-components/commit/13e5d3c))

## <small>19.0.75 (2019-08-08)</small>

- Fix: incrementer useEffect only runs on state change ([1e8d082](https://github.com/wtw-im/es-components/commit/1e8d082))

## <small>19.0.74 (2019-08-08)</small>

- Fix: incrementer no onValueUpdated first render, mobile styles ([f298149](https://github.com/wtw-im/es-components/commit/f298149))

## <small>19.0.73 (2019-08-05)</small>

- Update: update packages to clear out vulnerability warnings ([f029b85](https://github.com/wtw-im/es-components/commit/f029b85))

## <small>19.0.72 (2019-07-29)</small>

- New: textarea component ([012f530](https://github.com/wtw-im/es-components/commit/012f530))

## <small>19.0.71 (2019-07-29)</small>

- Update: incrementer supports null startingValue ([57bef2a](https://github.com/wtw-im/es-components/commit/57bef2a))

## <small>19.0.70 (2019-07-26)</small>

- Update: responsiveTable style changes (card treatment) ([a97f7dc](https://github.com/wtw-im/es-components/commit/a97f7dc))

## <small>19.0.69 (2019-07-25)</small>

- Update: added selectOptionText prop to DateInput ([089499e](https://github.com/wtw-im/es-components/commit/089499e))

## <small>19.0.68 (2019-07-24)</small>

- Fix: added missing ActionButton from exports ([c3591d3](https://github.com/wtw-im/es-components/commit/c3591d3))

## <small>19.0.67 (2019-07-19)</small>

- Update: maskedTextbox supports more input types ([80011df](https://github.com/wtw-im/es-components/commit/80011df))
- Fix: popover link shouldn't hog focus ([5dbec39](https://github.com/wtw-im/es-components/commit/5dbec39))

## <small>19.0.66 (2019-07-19)</small>

- New: actionButton component ([b151bac](https://github.com/wtw-im/es-components/commit/b151bac))

## <small>19.0.65 (2019-07-16)</small>

- Update: responsiveTable row th styling ([fcbc197](https://github.com/wtw-im/es-components/commit/fcbc197))

## <small>19.0.64 (2019-07-11)</small>

- Fix: minor popover focus issue ([41087df](https://github.com/wtw-im/es-components/commit/41087df))

## <small>19.0.63 (2019-07-11)</small>

- Fix: fieldset firefox layout issue ([28f7fa1](https://github.com/wtw-im/es-components/commit/28f7fa1))
- Fix: ie flexbox issues in fieldset ([1279c10](https://github.com/wtw-im/es-components/commit/1279c10))
- Update: fieldset can be wrapped with Control for more flexibility ([5a9f57b](https://github.com/wtw-im/es-components/commit/5a9f57b))
- Update: moved validation icons to AdditionalHelp ([702877c](https://github.com/wtw-im/es-components/commit/702877c))
- New: borderOffset added to Control for custom padding ([ce441ca](https://github.com/wtw-im/es-components/commit/ce441ca))
- New: legend exported, control hasDangerBorder ([5813bc9](https://github.com/wtw-im/es-components/commit/5813bc9))

## <small>19.0.62 (2019-07-09)</small>

- Update: responsiveTable handles larger amounts of text ([2244cd0](https://github.com/wtw-im/es-components/commit/2244cd0))

## <small>19.0.61 (2019-07-01)</small>

- Update: spinner uses theme for colors ([d7c7bbe](https://github.com/wtw-im/es-components/commit/d7c7bbe))

## <small>19.0.60 (2019-06-28)</small>

- Update: table supports row-based headings ([dc9903e](https://github.com/wtw-im/es-components/commit/dc9903e))

## <small>19.0.59 (2019-06-26)</small>

- New: responsiveTable and table options ([dd5cc7e](https://github.com/wtw-im/es-components/commit/dd5cc7e))
- Update: table responsive option ([d75b60d](https://github.com/wtw-im/es-components/commit/d75b60d))

## <small>19.0.58 (2019-06-18)</small>

- Fix: notification dismiss utilizes state instead of DOM ([87ea356](https://github.com/wtw-im/es-components/commit/87ea356))

## <small>19.0.57 (2019-06-13)</small>

- Update: adds ability to check if the tab panel can switch tabs ([dc1fb5e](https://github.com/wtw-im/es-components/commit/dc1fb5e))

## <small>19.0.56 (2019-06-11)</small>

- Docs: re-add datepicker docs ([5ec85a7](https://github.com/wtw-im/es-components/commit/5ec85a7))

## <small>19.0.55 (2019-06-11)</small>

- Fix: make sure dateOrEvent is not falsy ([33b1c66](https://github.com/wtw-im/es-components/commit/33b1c66))

## <small>19.0.54 (2019-06-10)</small>

- Fix: parse date properly ([65bceea](https://github.com/wtw-im/es-components/commit/65bceea))

## <small>19.0.53 (2019-06-10)</small>

- Fix: update proptypes ([0256512](https://github.com/wtw-im/es-components/commit/0256512))

## <small>19.0.52 (2019-06-10)</small>

- Merge branch 'master' into datepicker-update-date-fns ([ed180cf](https://github.com/wtw-im/es-components/commit/ed180cf))
- Upgrade: use date-fns@next in DatePicker ([ba798fc](https://github.com/wtw-im/es-components/commit/ba798fc))

## <small>19.0.51 (2019-06-06)</small>

- New: add styleType to tooltip ([3115f05](https://github.com/wtw-im/es-components/commit/3115f05))

## <small>19.0.50 (2019-06-06)</small>

- Merge branch 'master' into add-link-button-to-theme ([afcc521](https://github.com/wtw-im/es-components/commit/afcc521))
- New: create a new button style object for link buttons ([adbaf13](https://github.com/wtw-im/es-components/commit/adbaf13))

## <small>19.0.49 (2019-06-06)</small>

- Fix: use yyyy instead of YYYY ([0df056a](https://github.com/wtw-im/es-components/commit/0df056a))

## <small>19.0.48 (2019-06-05)</small>

- Fix: add missing semi-colon ([6de4fbe](https://github.com/wtw-im/es-components/commit/6de4fbe))

## <small>19.0.47 (2019-06-05)</small>

- Fix: set border-color separate from style ([e96c73f](https://github.com/wtw-im/es-components/commit/e96c73f))

## <small>19.0.46 (2019-06-05)</small>

- Update: added word break to notifications to handle long text ([b530650](https://github.com/wtw-im/es-components/commit/b530650))
- Fix: dateinput widths in mobile/desktop ([4f1daa2](https://github.com/wtw-im/es-components/commit/4f1daa2))

## <small>19.0.45 (2019-06-05)</small>

- New: add inherited button style type ([19e33c2](https://github.com/wtw-im/es-components/commit/19e33c2))

## <small>19.0.44 (2019-06-04)</small>

- Update: popover uses Fade for transition ([6d00475](https://github.com/wtw-im/es-components/commit/6d00475))
- Update: tooltip uses popper, modal transitions, react-overlay version ([50f4db9](https://github.com/wtw-im/es-components/commit/50f4db9))

## <small>19.0.43 (2019-05-30)</small>

- Fix: modal buttons should expand the width of the modal on mobile ([c97de85](https://github.com/wtw-im/es-components/commit/c97de85))

## <small>19.0.42 (2019-05-22)</small>

- Fix: dateInput allows 0x for day ([d944a79](https://github.com/wtw-im/es-components/commit/d944a79))

## <small>19.0.41 (2019-05-17)</small>

- Fix: answerGroup media query update ([78da8f9](https://github.com/wtw-im/es-components/commit/78da8f9))

## <small>19.0.40 (2019-05-14)</small>

- Fix: dropdown not full width ([8c8ca72](https://github.com/wtw-im/es-components/commit/8c8ca72))

## <small>19.0.39 (2019-05-14)</small>

- Update: added aria roles to tabPanel ([dd41373](https://github.com/wtw-im/es-components/commit/dd41373))
- Update: added some default list styles ([acfa1d4](https://github.com/wtw-im/es-components/commit/acfa1d4))
- Update: fieldset bottom margin, ul/ol removed from StyleReset ([6687f5f](https://github.com/wtw-im/es-components/commit/6687f5f))
- Update: minWidth set on buttons, added font to portal components ([1997f61](https://github.com/wtw-im/es-components/commit/1997f61))
- Update: modal and drawer minor code cleanup ([bb7687c](https://github.com/wtw-im/es-components/commit/bb7687c))
- Update: swapped control media queries to mobile-first ([e481829](https://github.com/wtw-im/es-components/commit/e481829))
- New: hasMinWidth prop to Button and OutlineButton ([73a2bb0](https://github.com/wtw-im/es-components/commit/73a2bb0))
- Fix: dropdown validation inner glow and icon missing ([af675a7](https://github.com/wtw-im/es-components/commit/af675a7))
- Fix: popoverLink underline style ([335be4b](https://github.com/wtw-im/es-components/commit/335be4b))

## <small>19.0.38 (2019-05-13)</small>

- Fix: fixes popover close behavior after clicking inside element ([ef84868](https://github.com/wtw-im/es-components/commit/ef84868))

## <small>19.0.37 (2019-05-09)</small>

- Update: refactors scrolling event and adds ref to DismissButton ([0118a79](https://github.com/wtw-im/es-components/commit/0118a79))
- Update: upgrades react-popper to latest and fixes Popovers ([849170d](https://github.com/wtw-im/es-components/commit/849170d))

## <small>19.0.36 (2019-05-08)</small>

- Fix: really fixing the radio this time ([4886af5](https://github.com/wtw-im/es-components/commit/4886af5))

## <small>19.0.35 (2019-05-08)</small>

- Fix: radio button margin on desktop ([db974df](https://github.com/wtw-im/es-components/commit/db974df))

## <small>19.0.34 (2019-05-08)</small>

- Fix: outlineButton IE width fix (initial to auto) ([54b8f52](https://github.com/wtw-im/es-components/commit/54b8f52))
- Update: dismissButton styles, Popover title not required ([432aa8e](https://github.com/wtw-im/es-components/commit/432aa8e))

## <small>19.0.33 (2019-05-06)</small>

- Update: dateInput split into subcomponents ([0bc3ea8](https://github.com/wtw-im/es-components/commit/0bc3ea8))
- New: dateInput component ([2af5af7](https://github.com/wtw-im/es-components/commit/2af5af7))

## <small>19.0.32 (2019-05-03)</small>

- Update: textbox appends focus on click, MaskedTextbox cleanup ([d24871c](https://github.com/wtw-im/es-components/commit/d24871c))

## <small>19.0.31 (2019-04-30)</small>

- Fix: Add react-datepicker propTypes manually ([a5fb670](https://github.com/wtw-im/es-components/commit/a5fb670))

## <small>19.0.30 (2019-04-26)</small>

- Fix: ensuring all layout spacing takes effect for labels ([d69d79b](https://github.com/wtw-im/es-components/commit/d69d79b))

## <small>19.0.29 (2019-04-17)</small>

- Fix: modal display to better match BDA toolkit, safari fix again ([fbd7e87](https://github.com/wtw-im/es-components/commit/fbd7e87))

## <small>19.0.28 (2019-04-17)</small>

- Fix: (chpink) Change danger icon; fix icon centering ([6c19230](https://github.com/wtw-im/es-components/commit/6c19230))
- Fix: Move line-height property to correct location ([376759e](https://github.com/wtw-im/es-components/commit/376759e))

## <small>19.0.27 (2019-04-16)</small>

- Update: heading styles, added isKnockoutStyle and underlineColor props ([c5b7654](https://github.com/wtw-im/es-components/commit/c5b7654))

## <small>19.0.26 (2019-04-15)</small>

- Fix: modal close button in Safari ([0f52501](https://github.com/wtw-im/es-components/commit/0f52501))

## <small>19.0.25 (2019-04-10)</small>

- Fix: modal scrolling ([aa80fbe](https://github.com/wtw-im/es-components/commit/aa80fbe))
- Fix: popovers in labels should properly activate cross-browsers ([8784195](https://github.com/wtw-im/es-components/commit/8784195))
- Fix: removed unused flex from Label ([f72e709](https://github.com/wtw-im/es-components/commit/f72e709))

## <small>19.0.24 (2019-04-08)</small>

- Fix: button box shadows cut off in IE11 ([55b60ea](https://github.com/wtw-im/es-components/commit/55b60ea))

## <small>19.0.23 (2019-04-08)</small>

- Merge branch 'master' into navigation-tweak ([6853c45](https://github.com/wtw-im/es-components/commit/6853c45))
- Fix: adds missed border to inactive nav items ([9e7ba43](https://github.com/wtw-im/es-components/commit/9e7ba43))
- Fix: tweaks nagivationItem styling to align with design ([5c03e7d](https://github.com/wtw-im/es-components/commit/5c03e7d))

## <small>19.0.22 (2019-04-05)</small>

- Fix: ie11 doesn't like the initial display value ([5e9da22](https://github.com/wtw-im/es-components/commit/5e9da22))

## <small>19.0.21 (2019-04-02)</small>

- Update: changes Tooltip/Popover links to use text-decoration-style ([a044cbd](https://github.com/wtw-im/es-components/commit/a044cbd))

## <small>19.0.20 (2019-03-29)</small>

- Update: lightNotification icon color, control spacing ([e161c30](https://github.com/wtw-im/es-components/commit/e161c30))

## <small>19.0.19 (2019-03-28)</small>

- Update: get rid of vulnerable packages ([9173e16](https://github.com/wtw-im/es-components/commit/9173e16))

## <small>19.0.18 (2019-03-27)</small>

- Merge branch 'pr/318' ([30fea90](https://github.com/wtw-im/es-components/commit/30fea90))
- Fix: adds min width to incrementer text box for IE ([1c9000e](https://github.com/wtw-im/es-components/commit/1c9000e))
- Update: added role spinbutton to incrementer, shortcut keys ([59c2adb](https://github.com/wtw-im/es-components/commit/59c2adb))
- Update: incrememter allows manual input ([fcdda47](https://github.com/wtw-im/es-components/commit/fcdda47))

## <small>19.0.17 (2019-03-26)</small>

- Fix: modal header level accessibility ([53c21b9](https://github.com/wtw-im/es-components/commit/53c21b9))

## <small>19.0.16 (2019-03-25)</small>

- New: expose Fade component ([9d186c1](https://github.com/wtw-im/es-components/commit/9d186c1))

## <small>19.0.15 (2019-03-20)</small>

- Merge pull request #312 from Darrken/security-icons ([591bfa6](https://github.com/wtw-im/es-components/commit/591bfa6)), closes [#312](https://github.com/wtw-im/es-components/issues/312)
- Update: allows for alternate button styling in incrementer ([114b773](https://github.com/wtw-im/es-components/commit/114b773))
- New: security icons ([015f4bb](https://github.com/wtw-im/es-components/commit/015f4bb))

## <small>19.0.14 (2019-03-19)</small>

- Fix: tooltip underlines and close behavior ([2a1efd5](https://github.com/wtw-im/es-components/commit/2a1efd5))

## <small>19.0.13 (2019-03-18)</small>

- Update: wrap DatePicker in React.memo ([22a3a98](https://github.com/wtw-im/es-components/commit/22a3a98))

## <small>19.0.12 (2019-03-18)</small>

- Merge pull request #308 from Darrken/answergroup-validationstate ([0f06c6b](https://github.com/wtw-im/es-components/commit/0f06c6b)), closes [#308](https://github.com/wtw-im/es-components/issues/308)
- Update: add validationState to AnswerGroup ([bbb3db2](https://github.com/wtw-im/es-components/commit/bbb3db2))

## <small>19.0.11 (2019-03-15)</small>

- Fix: set spacing for labels properly ([ee1b325](https://github.com/wtw-im/es-components/commit/ee1b325))

## <small>19.0.10 (2019-03-15)</small>

- Fix: prevent dropdownbutton auto focus on initial render ([39effdb](https://github.com/wtw-im/es-components/commit/39effdb))
- Update: attempt to use id from props using useUniqueId ([6fbe00b](https://github.com/wtw-im/es-components/commit/6fbe00b))

## <small>19.0.9 (2019-03-15)</small>

- Fix: set spacing according to UX guidelines ([2035b9f](https://github.com/wtw-im/es-components/commit/2035b9f))

## <small>19.0.8 (2019-03-14)</small>

- Fix: remove bottom margin on Control in mobile ([6f55eaa](https://github.com/wtw-im/es-components/commit/6f55eaa))

## <small>19.0.7 (2019-03-13)</small>

- Update: notification mobile style improvements ([f2e0eaa](https://github.com/wtw-im/es-components/commit/f2e0eaa))

## <small>19.0.6 (2019-03-08)</small>

- Fix: turns out auto does not work for display ([68c6e85](https://github.com/wtw-im/es-components/commit/68c6e85))

## <small>19.0.5 (2019-03-08)</small>

- Merge pull request #303 from jrios/fix-popover-button-pos ([cd1f926](https://github.com/wtw-im/es-components/commit/cd1f926)), closes [#303](https://github.com/wtw-im/es-components/issues/303)
- Fix: set popover buttons to display: auto ([8a52292](https://github.com/wtw-im/es-components/commit/8a52292))

## <small>19.0.4 (2019-03-08)</small>

- Fix: update packages with vulnerabilities ([f83594d](https://github.com/wtw-im/es-components/commit/f83594d))
- Update: use "as" for navigation items ([0799029](https://github.com/wtw-im/es-components/commit/0799029))

## <small>19.0.3 (2019-03-08)</small>

- Update: refactored common textbox and maskedtextbox elements ([fa53104](https://github.com/wtw-im/es-components/commit/fa53104))
- Fix: datepicker working with maskedtextbox ([8ccfd38](https://github.com/wtw-im/es-components/commit/8ccfd38))

## <small>19.0.2 (2019-03-07)</small>

- Merge branch 'master' into master ([e9630c5](https://github.com/wtw-im/es-components/commit/e9630c5))
- Fix: reset for sub and sup tags ([f00a3f5](https://github.com/wtw-im/es-components/commit/f00a3f5))

## <small>19.0.1 (2019-03-07)</small>

- Build: reduce use of defineProperty for performance ([37ffd2c](https://github.com/wtw-im/es-components/commit/37ffd2c))
- Build: update jest-util to work with latest node ([7070d3d](https://github.com/wtw-im/es-components/commit/7070d3d))
- Build: use latest react-testing-library ([c4567c9](https://github.com/wtw-im/es-components/commit/c4567c9))
- Upgrade: address security vulnerabilities from github/npm audit ([da1a4b5](https://github.com/wtw-im/es-components/commit/da1a4b5))

## 19.0.0 (2019-03-06)

- Merge branch 'master' into next ([1e72337](https://github.com/wtw-im/es-components/commit/1e72337))
- Merge branch 'next' ([dcfb2e9](https://github.com/wtw-im/es-components/commit/dcfb2e9))
- Merge branch 'next' into cjs-redux ([fb850aa](https://github.com/wtw-im/es-components/commit/fb850aa))
- Merge branch 'next' into global-reset ([3b8b093](https://github.com/wtw-im/es-components/commit/3b8b093))
- Merge branch 'next' into masked-textbox ([0c6d223](https://github.com/wtw-im/es-components/commit/0c6d223))
- Merge branch 'pr/298' into next ([8fc3dcf](https://github.com/wtw-im/es-components/commit/8fc3dcf))
- Merge pull request #289 from jswaldon/WE-3096 ([8586367](https://github.com/wtw-im/es-components/commit/8586367)), closes [#289](https://github.com/wtw-im/es-components/issues/289)
- Merge pull request #293 from sbartlett/next ([d89a5a0](https://github.com/wtw-im/es-components/commit/d89a5a0)), closes [#293](https://github.com/wtw-im/es-components/issues/293)
- Merge pull request #295 from aabenoja/use-window-width-hook ([f11c436](https://github.com/wtw-im/es-components/commit/f11c436)), closes [#295](https://github.com/wtw-im/es-components/issues/295)
- v19.0.10-alpha ([fe9dbd6](https://github.com/wtw-im/es-components/commit/fe9dbd6))
- v19.0.11-alpha ([d985677](https://github.com/wtw-im/es-components/commit/d985677))
- v19.0.31-alpha ([ade5feb](https://github.com/wtw-im/es-components/commit/ade5feb))
- v19.0.32-alpha ([5a4eb38](https://github.com/wtw-im/es-components/commit/5a4eb38))
- v19.0.4-alpha ([9081ea7](https://github.com/wtw-im/es-components/commit/9081ea7))
- v19.0.5-alpha ([fd22b2b](https://github.com/wtw-im/es-components/commit/fd22b2b))
- New: add ModalButtonContainer ([e7bd720](https://github.com/wtw-im/es-components/commit/e7bd720))
- New: add withWindowSize back ([44568f6](https://github.com/wtw-im/es-components/commit/44568f6))
- New: added AnswerGroup component ([52aa274](https://github.com/wtw-im/es-components/commit/52aa274))
- New: added AnswerGroup component ([0eed27f](https://github.com/wtw-im/es-components/commit/0eed27f))
- New: added documenation for props ([d479678](https://github.com/wtw-im/es-components/commit/d479678))
- New: added isOutline prop and components to provide more styling options ([a723ff9](https://github.com/wtw-im/es-components/commit/a723ff9))
- New: removed duplicate export and added to components to index.js ([20aeea3](https://github.com/wtw-im/es-components/commit/20aeea3))
- New: removed unused import ([c50558f](https://github.com/wtw-im/es-components/commit/c50558f))
- New: removed unused styles, added additonal isOutline styling ([9fabaf4](https://github.com/wtw-im/es-components/commit/9fabaf4))
- New: style reset and docs ([60bad6a](https://github.com/wtw-im/es-components/commit/60bad6a))
- New: updated AnswerGroup component ([100a584](https://github.com/wtw-im/es-components/commit/100a584))
- Fix: add 15px margin between radio buttons ([e112ee8](https://github.com/wtw-im/es-components/commit/e112ee8))
- Fix: add cursor:pointer to all buttons ([9146e12](https://github.com/wtw-im/es-components/commit/9146e12))
- Fix: add wait for Incrementer specs ([68d345a](https://github.com/wtw-im/es-components/commit/68d345a))
- Fix: added focus state to AnswerButton for accessibility ([f4d3227](https://github.com/wtw-im/es-components/commit/f4d3227))
- Fix: attempt to reintroduce cjs builds ([24109b4](https://github.com/wtw-im/es-components/commit/24109b4))
- Fix: change modal snapshot ([5bf403d](https://github.com/wtw-im/es-components/commit/5bf403d))
- Fix: datepicker focus on select works again ([1be111a](https://github.com/wtw-im/es-components/commit/1be111a))
- Fix: example props in AnswerGroup ([9e5d19f](https://github.com/wtw-im/es-components/commit/9e5d19f))
- Fix: IE11 bug with button widths ([242b651](https://github.com/wtw-im/es-components/commit/242b651))
- Fix: increment/decrement thresholds button error ([ac78349](https://github.com/wtw-im/es-components/commit/ac78349))
- Fix: make AdditionalHelp 100% width ([f97ec87](https://github.com/wtw-im/es-components/commit/f97ec87))
- Fix: make popover close buttons width auto ([d24088f](https://github.com/wtw-im/es-components/commit/d24088f))
- Fix: make sure dropdowns have correct color ([8be4c80](https://github.com/wtw-im/es-components/commit/8be4c80))
- Fix: make sure modal button container is 100% ([c1b1e02](https://github.com/wtw-im/es-components/commit/c1b1e02))
- Fix: popover arrows ([dabd9e5](https://github.com/wtw-im/es-components/commit/dabd9e5))
- Fix: radioGroup uses defaultChecked on child radios ([f752c8c](https://github.com/wtw-im/es-components/commit/f752c8c))
- Fix: remove console.log from Control.js ([d178c1b](https://github.com/wtw-im/es-components/commit/d178c1b))
- Fix: remove duplicate theme definition ([3ef22ff](https://github.com/wtw-im/es-components/commit/3ef22ff))
- Fix: remove flexBasis from RadioButton labels ([12c09ab](https://github.com/wtw-im/es-components/commit/12c09ab))
- Fix: remove media query in RadioButton ([5facd0c](https://github.com/wtw-im/es-components/commit/5facd0c))
- Fix: styleguidist warnings ([5edcf9a](https://github.com/wtw-im/es-components/commit/5edcf9a))
- Fix: update Control to do inline/stacked correctly ([aebdbe5](https://github.com/wtw-im/es-components/commit/aebdbe5))
- Fix: update dropdown styling for IE ([4d7c297](https://github.com/wtw-im/es-components/commit/4d7c297))
- Fix: update legend font size ([07719cf](https://github.com/wtw-im/es-components/commit/07719cf))
- Fix: update media query for FlexControl ([777de8e](https://github.com/wtw-im/es-components/commit/777de8e))
- Fix: update media query for InlineControl ([9962b95](https://github.com/wtw-im/es-components/commit/9962b95))
- Fix: update Modal snapshot ([6ceb7d1](https://github.com/wtw-im/es-components/commit/6ceb7d1))
- Fix: update snapshots ([8f55c95](https://github.com/wtw-im/es-components/commit/8f55c95))
- Fix: update styling for buttons in modal footer ([a60eefb](https://github.com/wtw-im/es-components/commit/a60eefb))
- Fix: year dropdown contrast in Datepicker ([64fe8cd](https://github.com/wtw-im/es-components/commit/64fe8cd))
- Update: added aria-pressed to toggleButton, minor code refactoring ([787de8b](https://github.com/wtw-im/es-components/commit/787de8b))
- Update: added size prop to AnswerGroup, minor fixes ([4f92e47](https://github.com/wtw-im/es-components/commit/4f92e47))
- Update: adding useUniqueId hook ([6cbdd51](https://github.com/wtw-im/es-components/commit/6cbdd51))
- Update: allow controls to override styles ([34d500e](https://github.com/wtw-im/es-components/commit/34d500e))
- Update: button forwardRefs properly utilized ([42570ba](https://github.com/wtw-im/es-components/commit/42570ba))
- Update: change Incrementer to useReducer ([4469511](https://github.com/wtw-im/es-components/commit/4469511))
- Update: changed some styling to match UX guide ([4017385](https://github.com/wtw-im/es-components/commit/4017385))
- Update: expose useTheme hook ([ae9f8af](https://github.com/wtw-im/es-components/commit/ae9f8af))
- Update: not using useUniqueId after a condition in RadioButton ([c64dc53](https://github.com/wtw-im/es-components/commit/c64dc53))
- Update: package version ([4f859e3](https://github.com/wtw-im/es-components/commit/4f859e3))
- Update: refactored AnswerGroup styles ([ec2779c](https://github.com/wtw-im/es-components/commit/ec2779c))
- Update: remove only from several tests ([0103fc8](https://github.com/wtw-im/es-components/commit/0103fc8))
- Update: removed unused classnames dependency ([ea75f3b](https://github.com/wtw-im/es-components/commit/ea75f3b))
- Update: use useUniqueId in AnswerButton ([ce37fd9](https://github.com/wtw-im/es-components/commit/ce37fd9))
- Update: use useUniqueId in Breadcrumb ([32d373d](https://github.com/wtw-im/es-components/commit/32d373d))
- Update: use useUniqueId in DrawerPanel ([31ead1d](https://github.com/wtw-im/es-components/commit/31ead1d))
- Update: use useUniqueId in DropdownButton ([b723b87](https://github.com/wtw-im/es-components/commit/b723b87))
- Update: use useUniqueId in Modal ([ad3f1a9](https://github.com/wtw-im/es-components/commit/ad3f1a9))
- Update: use useUniqueId in RadioButton ([9871c4c](https://github.com/wtw-im/es-components/commit/9871c4c))
- Update: use useUniqueId in Spinner ([91b9f00](https://github.com/wtw-im/es-components/commit/91b9f00))
- Update: use useUniqueId in Tooltip ([b95a1cd](https://github.com/wtw-im/es-components/commit/b95a1cd))
- Update: using RadioGroup directly in AnswerGroup ([0c2c23b](https://github.com/wtw-im/es-components/commit/0c2c23b))
- Breaking: namespaced Table element components ([e17696b](https://github.com/wtw-im/es-components/commit/e17696b))
- Breaking: replace withWindowSize with hook ([c4209a0](https://github.com/wtw-im/es-components/commit/c4209a0))
- Breaking: split MaskedTextbox out from Textbox ([2773eda](https://github.com/wtw-im/es-components/commit/2773eda))

## <small>18.0.29 (2019-03-01)</small>

- Fix: year dropdown contrast in Datepicker ([e3b1e84](https://github.com/wtw-im/es-components/commit/e3b1e84))

## <small>18.0.28 (2019-02-22)</small>

- Fix: Icon on Notification Type Danger ([f6d7ef5](https://github.com/wtw-im/es-components/commit/f6d7ef5))

## <small>18.0.27 (2019-02-19)</small>

- Update: tooltip tests accounting for screen reader changes ([de8956e](https://github.com/wtw-im/es-components/commit/de8956e))
- Update: using a static element to describe Tooltips ([2b35f1c](https://github.com/wtw-im/es-components/commit/2b35f1c))
- Update: using string reference to get to screen reader only div ([d402193](https://github.com/wtw-im/es-components/commit/d402193))

## <small>18.0.26 (2019-02-11)</small>

- New: add table component ([0f03823](https://github.com/wtw-im/es-components/commit/0f03823))

## <small>18.0.25 (2019-02-08)</small>

- Update: accounting for partial string dates in DatePicker ([0ae1c22](https://github.com/wtw-im/es-components/commit/0ae1c22))
- Update: ensuring Native and React datepickers work with partial dates ([9796543](https://github.com/wtw-im/es-components/commit/9796543))
- Update: removing unnecessary onChangeRaw on native datepicker ([f91515a](https://github.com/wtw-im/es-components/commit/f91515a))
- Update: renaming wrappers and reducing complexity in DatePicker ([faeec89](https://github.com/wtw-im/es-components/commit/faeec89))

## <small>18.0.24 (2019-02-06)</small>

- Update: handle the onBlur event in the native datepickers ([0fc941c](https://github.com/wtw-im/es-components/commit/0fc941c))
- Update: prevent browsers from adding custom styling to textboxes ([198d33e](https://github.com/wtw-im/es-components/commit/198d33e))

## <small>18.0.23 (2019-02-01)</small>

- Update: add test coverage for withWindowSize and Datepicker ([a7325c0](https://github.com/wtw-im/es-components/commit/a7325c0))
- Update: allow the native date picker to be used on mobile devices ([340fc54](https://github.com/wtw-im/es-components/commit/340fc54))

## <small>18.0.22 (2019-01-31)</small>

**Note:** Version bump only for package es-components

## <small>18.0.21 (2019-01-26)</small>

- Fix: giving Popover triggers/closes type='button' ([1497f9a](https://github.com/wtw-im/es-components/commit/1497f9a))

## <small>18.0.20 (2019-01-25)</small>

- Fix: ensuring Tooltips have type='button' ([ab7f95a](https://github.com/wtw-im/es-components/commit/ab7f95a))

## <small>18.0.19 (2019-01-18)</small>

- Fix: updates tooltips to read with aria-live ([c20106e](https://github.com/wtw-im/es-components/commit/c20106e))

## <small>18.0.18 (2019-01-16)</small>

- Fix: allow additional props to pass to radio buttons from RadioGroup ([4bd4fd0](https://github.com/wtw-im/es-components/commit/4bd4fd0))

## <small>18.0.17 (2019-01-16)</small>

- Fix: textbox padding for consistency with or without validation icon ([7dd8778](https://github.com/wtw-im/es-components/commit/7dd8778))

## <small>18.0.16 (2019-01-16)</small>

- Update: adding aria-live to AdditionalHelpContent for when it loads dynamically. ([4959c3e](https://github.com/wtw-im/es-components/commit/4959c3e))

## <small>18.0.15 (2019-01-15)</small>

- Update: adds disableFocus for tooltips ([4b103f0](https://github.com/wtw-im/es-components/commit/4b103f0))

## <small>18.0.14 (2019-01-15)</small>

- Fix: simplifies target attribute on HorizontalNav ([8922ab5](https://github.com/wtw-im/es-components/commit/8922ab5))

## <small>18.0.13 (2019-01-02)</small>

- Fix: move checkboxLabel ([30f433b](https://github.com/wtw-im/es-components/commit/30f433b))
- Update: Separate checkboxLabel to its own component ([17a1b34](https://github.com/wtw-im/es-components/commit/17a1b34))

## <small>18.0.12 (2018-12-24)</small>

- New: adds HorizontalNav component ([d3f46d2](https://github.com/wtw-im/es-components/commit/d3f46d2))

## <small>18.0.11 (2018-12-19)</small>

- Fix: modal content now left-aligned ([23019c6](https://github.com/wtw-im/es-components/commit/23019c6))

## <small>18.0.10 (2018-12-18)</small>

- Fix: Fix mobile modals and overflow on tab panel ([d3fb15c](https://github.com/wtw-im/es-components/commit/d3fb15c))
- Fix: remove comment style ([a742797](https://github.com/wtw-im/es-components/commit/a742797))
- New: control displayed tab directly with selectedKey prop ([aa8e106](https://github.com/wtw-im/es-components/commit/aa8e106))

## <small>18.0.9 (2018-12-06)</small>

- Merge branch 'master' into boxsize-fix ([5f9339d](https://github.com/wtw-im/es-components/commit/5f9339d))
- Fix: box-sizing on textbox prepend/append ([1b4c542](https://github.com/wtw-im/es-components/commit/1b4c542))

## <small>18.0.8 (2018-12-05)</small>

- Fix: textbox append/prepend height matches input height cross-browser ([543c352](https://github.com/wtw-im/es-components/commit/543c352))

## <small>18.0.7 (2018-12-03)</small>

- Merge pull request #241 from jrios/ie11-compat-fixes ([31ada3e](https://github.com/wtw-im/es-components/commit/31ada3e)), closes [#241](https://github.com/wtw-im/es-components/issues/241)
- Fix: add babel-polyfill to head ([2b31435](https://github.com/wtw-im/es-components/commit/2b31435))

## <small>18.0.6 (2018-11-30)</small>

- Fix: Adjusts the legend spacing so that the legendContent will be in-line ([2662cb6](https://github.com/wtw-im/es-components/commit/2662cb6))

## <small>18.0.5 (2018-11-19)</small>

- Update: Checkbox and RadioGroup styles, styleguide styles ([fcb194f](https://github.com/wtw-im/es-components/commit/fcb194f))

## <small>18.0.4 (2018-11-15)</small>

- Update: Add helper function to wrap render ([5c6369e](https://github.com/wtw-im/es-components/commit/5c6369e))
- Update: Add tests to Spinner component ([bb471dc](https://github.com/wtw-im/es-components/commit/bb471dc))
- Update: Change Breadcrumb to use react-testing-library ([e3b239a](https://github.com/wtw-im/es-components/commit/e3b239a))
- Update: Change Checkbox to react-testing-library ([90834f2](https://github.com/wtw-im/es-components/commit/90834f2))
- Update: Change Datepicker to use react-testing-library ([a68ac5c](https://github.com/wtw-im/es-components/commit/a68ac5c))
- Update: Change Drawer to use react-testing-library ([e1af925](https://github.com/wtw-im/es-components/commit/e1af925))
- Update: Change DropDown to use react-testing-library ([6ea6296](https://github.com/wtw-im/es-components/commit/6ea6296))
- Update: Change FieldSet tests to react-testing-library ([23edd8c](https://github.com/wtw-im/es-components/commit/23edd8c))
- Update: Change Icon to use react-testing-library ([1324807](https://github.com/wtw-im/es-components/commit/1324807))
- Update: Change Incrementer to use react-testing-library ([58ebcc2](https://github.com/wtw-im/es-components/commit/58ebcc2))
- Update: Change Menu to use react-testing-library ([239d9f4](https://github.com/wtw-im/es-components/commit/239d9f4))
- Update: Change Modal to use react-testing-library ([d6a17fd](https://github.com/wtw-im/es-components/commit/d6a17fd))
- Update: Change Notification tests to use react-testing-library ([b03b439](https://github.com/wtw-im/es-components/commit/b03b439))
- Update: Change Popover to use react-testing-library ([60c490c](https://github.com/wtw-im/es-components/commit/60c490c))
- Update: Change RadioGroup to use react-testing-library ([afbd42f](https://github.com/wtw-im/es-components/commit/afbd42f))
- Update: Change SideNav to use react-testing-library ([dbba3cf](https://github.com/wtw-im/es-components/commit/dbba3cf))
- Update: Change TabPanel to use react-testing-library ([7e43c6a](https://github.com/wtw-im/es-components/commit/7e43c6a))
- Update: Change Textbox to use react-testing-library ([0c3dadc](https://github.com/wtw-im/es-components/commit/0c3dadc))
- Update: Change Tooltip to use react-testing-library ([884dfc1](https://github.com/wtw-im/es-components/commit/884dfc1))
- Update: Remove enzyme from project ([48e342e](https://github.com/wtw-im/es-components/commit/48e342e))

## <small>18.0.3 (2018-11-09)</small>

- Merge remote-tracking branch 'darrken/popover-outline' ([c73feb8](https://github.com/wtw-im/es-components/commit/c73feb8))
- Fix: Popover corner outline on focus removed (fixes #223) ([1982bb4](https://github.com/wtw-im/es-components/commit/1982bb4)), closes [#223](https://github.com/wtw-im/es-components/issues/223)

## <small>18.0.2 (2018-11-09)</small>

- Docs: move developer-related docs to root ([804e3df](https://github.com/wtw-im/es-components/commit/804e3df))
- Build: run lerna publish on master builds ([1461142](https://github.com/wtw-im/es-components/commit/1461142))
