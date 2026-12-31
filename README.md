# [es-components](https://github.com/WTW-IM/es-components/blob/main/packages/es-components/README.md)

[![npm version](https://badge.fury.io/js/es-components.svg)](https://badge.fury.io/js/es-components)
[![Build Status](https://github.com/WTW-IM/es-components/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/WTW-IM/es-components/actions/workflows/ci.yml)
[![dependency status](https://david-dm.org/wtw-im/es-components.svg?path=packages%2Fes-components)](https://david-dm.org/wtw-im/es-components?path=packages%2Fes-components)

> **React 19 Support**: This version supports React 19.0.0+. For detailed upgrade information, see [React 18 to React 19 Migration Guide](migrations/react/react-18-to-react-19.md).

# es-components-via-theme

[![npm version](https://badge.fury.io/js/es-components-via-theme.svg)](https://badge.fury.io/js/es-components-via-theme)

# es-components-wtw-theme

[![npm version](https://badge.fury.io/js/es-components-wtw-theme.svg)](https://badge.fury.io/js/es-components-wtw-theme)

## Contributing

Commit messages should follow the [eslint conventional commit](https://www.npmjs.com/package/conventional-changelog-eslint)
structure. References to github issues are not required.

Avoid `[skip ci]` in the latest pull request commit message when CI checks are needed.

Submit a pull request when you're ready to have your code reviewed and apply the `ready for review` label.
If you are on the WTW IM-Technology Teams network, you should also message `@Customization Team` in
the "Enrollment - Customization" Teams channel.

See [CONTRIBUTING.md](CONTRIBUTING.md) for more information on standards.

## Tools

Components are built using [React](https://facebook.github.io/react/) and [styled-components](https://styled-components.com/). Tests are written using
[Jest](https://facebook.github.io/jest/) with [Enzyme](http://airbnb.io/enzyme/) for rendering.

The component guide is built using [react-styleguidist](https://github.com/styleguidist/react-styleguidist).

## Project Structure

```
packages
├── es-components
│   └── src
│       └── components
│           └── base
│               └── icons
│                   ├── Icons..specs.js
│                   ├── Icons.js
│                   └── Icons.md
├── es-components-via-theme
│   └── index.js
└── es-components-wtw-theme
    └── index.js
```

## Build commands

```
npm run build (build javascript)
npm start (run the styleguide on localhost:6060)
```

## Verifying npm publishes

Packages are published to npm from GitHub Actions using npm trusted publishing (OIDC). npm falls back
to a stored token if OIDC fails, so a successful run does not prove OIDC was used. Each publish job now
checks the registry automatically and fails if the published package was not trusted. To inspect all
release tags manually, run:

```
pwsh workflow-helpers/check-npm-oidc.ps1
```

It prints the publisher of the `latest`, `pre-prod` and `canary` version of each package. A healthy
publish shows `publisher=GitHub Actions | trusted=yes | provenance=yes`. A person's name with `trusted=no`
means the token fallback was used, so check that workflow's Trusted Publisher entry on npmjs.com
(organization `WTW-IM`, repository `es-components`, the workflow filename, and the `canary` environment
for `canary-publish.yml` only).
