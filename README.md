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

## Consumer upgrade impact

The manually triggered **Consumer upgrade impact** GitHub Actions workflow compares
two Git refs (for example, release tags or `origin/main`) and inventories direct
consumers in the `wtw-bdoim` organization. Configure the repository secret
`CONSUMER_READ_TOKEN` with a GitHub token authorized for that organization and
read access to its repository metadata and contents. A fine-grained token or
GitHub App token must have access to every repository that should be included.

Run the workflow with the current and target refs. Download the
`consumer-upgrade-impact` artifact for the JSON report. It lists changed
files, consumer dependency declarations, import locations, and named imports
matching directly changed entry-point exports. A match is evidence to investigate,
not proof of a breaking change; a missing match does not mean an app is unaffected.
The report includes errors and a `complete` flag. The job fails on scan errors.
If the upload step runs after an interruption, the artifact contains the latest
partial report.

The scan downloads the default-branch archive of every repository visible to the
token and may be slow or hit GitHub limits. It cannot discover inaccessible
repositories, transitive dependencies, non-npm consumers, or all dynamic and
indirect usage. Declared version ranges are not necessarily installed versions.
It does not build or test consumers. Reports expose private repository names,
dependency versions, and source paths to users with access to this repository's
Actions artifacts; artifacts expire after seven days.
