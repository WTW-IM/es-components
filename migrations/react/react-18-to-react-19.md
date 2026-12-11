# React 18 to React 19 Upgrade Guide

## Overview

This PR updates the React version used to develop and test ES Components from
18.3.1 to the 19.x range. The package still declares support for React 17 and
later. React 19 has breaking changes, so consuming applications should review
the [official upgrade guide](https://react.dev/blog/2024/04/25/react-19-upgrade-guide)
and test their own usage.

## What's New in React 19

- **Modern JSX Transform**: Required by React 19; introduced before React 19
- **useFormStatus Hook**: Better form handling without additional state management
- **useActionState Hook**: Enhanced action-based form updates
- **useOptimistic Hook**: Optimistic UI updates
- **Improved Server Component Support**: Better integration with server-side rendering

## Required Changes

### 1. Babel Configuration

Babel was updated to support React 19's automatic JSX transform. The `@babel/preset-react` preset now includes `{ runtime: 'automatic' }`:

```javascript
['@babel/preset-react', { runtime: 'automatic' }];
```

This is handled in the ES Components build. Consuming applications should also
use the modern JSX transform required by React 19.

### 2. InputBase Component Fix

`InputBase` was updated to pass validation styles to the styled input while
preventing style-only props from being forwarded to the DOM.

### 3. Dependency Updates

The following dependencies were updated for React 19 compatibility:

- `react` and `react-dom`: `^18.3.1` → `^19.0.0` for development and tests
- `@types/react` and `@types/react-dom`: 18.x → `^19.0.0`
- `react-datepicker`: `^6.1.0` → `^9.1.0` (see "ESM `findDOMNode` SyntaxError" below)
- `date-fns`: 2.x → 4.x (required by `react-datepicker` 9.x)
- `date-fns-tz`: added as an explicit dependency (an optional peer of `react-datepicker` 9.x's IANA timezone support)
- `@floating-ui/react`: bumped to 0.27.x (used internally by `react-datepicker` 9.x, and directly by `Tooltip`/`Popup` - see "`@floating-ui/react` 0.27 ref API change" below)

The direct `react-is` dependency remains `^18.2.0`; this PR does not upgrade it.
ES Components does not import it directly. Version 18 does not recognize React
19 elements, so consumers should test any tooling that relies on it. Other
dependencies, including `prop-types`, may use their own copies.

### 4. Package Exports

The package now declares explicit entry points for the main package,
`es-components/build-utils/jest`, and `es-components/package.json`. Imports of
other internal paths may no longer work with tools that enforce package
exports. Replace deep imports with supported entry points where possible and
test the consuming application's build.

## Known Incompatibilities

### Dev-server error overlay blocking Cypress clicks (RESOLVED)

The dev-server warning overlay blocked Cypress interactions. The previously
skipped Drawer and Popover suites have been re-enabled.

**Background**:

- The previous `react-datepicker` version depended on `react-onclickoutside`,
  which calls React's `findDOMNode` API.
- React 19 removed `findDOMNode`, so code that depends on it can fail.
- `webpack-dev-server` can show warnings in a full-page overlay that blocks
  interactions with the styleguide. The current configuration also notes a
  webpack warning about an optional `date-fns-tz` dependency.
- The overlay itself affects the local dev server. The underlying dependency
  also caused the separate ESM loading issue described below.

**Fix applied** (`styleguide.config.js`):

```javascript
devServer: {
  client: {
    overlay: { errors: true, warnings: false }
  }
}
```

This keeps the overlay for errors but stops warnings from covering the page
during development and Cypress runs. It does not fix the underlying warning.

**Follow-up**: `react-datepicker` v9+ has since dropped the `react-onclickoutside` dependency entirely,
which removes the underlying `findDOMNode` warning (and the more serious ESM `SyntaxError` below) at the
source. This repo has completed that upgrade (`react-datepicker` 6.1.0 → 9.1.0) - see "ESM `findDOMNode`
SyntaxError (RESOLVED)" below.

### ESM `findDOMNode` SyntaxError (RESOLVED)

**Discovered after the initial React 19 upgrade**: the dev-server overlay issue above was
originally treated as a cosmetic, dev-only warning. A downstream consumer testing real ESM module
delivery (static `import` resolution, not CommonJS/webpack bundling) found that it is actually a **hard,
unrecoverable runtime failure** under that loading model:

```
SyntaxError: The requested module '.../react-dom/19.2.5/index.js' does not provide an export named 'findDOMNode'
```

**Root cause**: the ESM build of `react-onclickoutside` (a dependency of the
previous `react-datepicker`) imports `findDOMNode` by name from `react-dom`.
When an ESM loader cannot find that export, it raises a module-load-time
`SyntaxError`, even if the function is never called. Other loading methods can
fail when code actually attempts to call the removed API.

**Fix**: upgrade `react-datepicker` to v9.1.0, which replaces `react-onclickoutside` (and Popper.js)
internally with `@floating-ui/react` and its own click-outside handling. Confirmed via
`npm ls react-onclickoutside` that the dependency is now completely absent from the tree.

**Required follow-on changes for the v9 upgrade**:

- `date-fns` 2.x → 4.x, and `date-fns-tz` added as an explicit dependency (react-datepicker 9.x's own
  peer/optional requirements).
- `src/components/util/isParseableDate.ts`: updated to date-fns v4's named-export shape.
- `DatePicker.tsx` / `ReactDatePickerPropTypes.ts`: react-datepicker 9.x's `DatePickerProps` type is no
  longer generic - it's a discriminated union keyed on `selectsRange`/`selectsMultiple`. This codebase's
  own `OurReactDatePickerProps`, `ReactDatePickerPropTypes`, and the `DatePicker` component's internal
  generic type helpers (`OnChangeDate<T>`, `DatePickerOnChange<T>`, etc.) were reworked to match. The
  previous `declare module 'react-datepicker' { ... }` augmentation block was removed entirely, since all
  of the custom fields it added (`form`, `selectsDisabledDaysInRange`, `renderMonthContent`,
  `renderQuarterContent`, `renderYearContent`, `onYearMouseEnter`, `onYearMouseLeave`) are now natively
  present on the v9 type.
- `@floating-ui/react` 0.27 ref API change - see next section.

### ESM `findDOMNode` in `react-transition-group`/`react-overlays` (RESOLVED)

**Discovered via a downstream consumer's real ESM load** of a published canary: `react-onclickoutside`
(above) was not the only `findDOMNode` consumer left in the dependency graph. `react-transition-group`
(used internally by `Fade`) and `react-overlays` (used internally by `RootCloseWrapper`) both do
`import ReactDOM from 'react-dom'; ReactDOM.findDOMNode(...)`. These default
imports differ from the named import above: whether they load depends on the
module loader's CommonJS interop, but calling the removed API can still fail.
Both dependencies were removed to eliminate the references from the shipped
dependency graph.

**Fix**: removed both dependencies entirely rather than patching them:

- `src/components/util/Fade.tsx`: reimplemented as a dependency-free, hooks-based CSS-transition
  component (function components + `useState`/`useEffect`/`requestAnimationFrame`, no
  `react-transition-group`, no class components). `Fade` remains a public
  export with props including `in`, `appear`, `mountOnEnter`, `unmountOnExit`,
  `duration`, `timeout`, `opacity`, and the transition callbacks.
  - The enter transition uses two animation frames before `onEntering`, followed
    by `onEntered` after the transition duration. On exit, `onExiting` runs
    before the timer and `onExited` runs after it.
- `src/components/util/RootCloseWrapper.tsx`: reimplemented click-outside/escape-to-close detection with
  native `document` `click`/`keyup` listeners and the wrapper's own ref, instead of `react-overlays`'s
  `useRootClose`. `RootCloseWrapper` is internal-only (not a public export), so no prop-surface
  compatibility constraints applied here.
- Removed `react-transition-group`, `react-overlays`, and `@types/react-transition-group` from
  `package.json`, and dropped `react-transition-group` from rollup's `ALWAYS_BUNDLED_DEPS` force-bundle
  list (see `config/getPackageExternals.mjs`) since it is no longer a dependency at all.

The lockfile no longer includes `react-transition-group` or `react-overlays`.

### `@floating-ui/react` 0.27 ref API change (RESOLVED)

`react-datepicker` 9.x's internal dependency bump to `@floating-ui/react` 0.27 required bumping this
repo's own direct dependency on it too (used by `Tooltip` and `Popup`). That version moved
`useFloating()`'s callback refs from top-level `reference`/`floating` properties into a nested
`refs: { setReference, setFloating }` object. `Tooltip.tsx` and `Popup.tsx` were updated accordingly, and
each setter is wrapped in a memoized local callback (rather than passed by bare reference) to satisfy
`@typescript-eslint/unbound-method`. Tooltip and popover positioning and open/close behavior should be
checked in consuming applications.

### TypeScript build errors (RESOLVED)

React 19's updated type definitions (`@types/react@19`) surfaced TypeScript errors that CI did not catch,
because the test pipeline only runs Jest, not `tsc`/`npm run build`. These have all been fixed:

- `React.WeakValidationMap` was removed from `@types/react`; `prop-types`' own `WeakValidationMap` is used
  instead where a `propTypes` export needs an explicit type.
- New DOM/HTML attributes introduced in React 19 (`onScrollEnd`, `onToggle`, `onBeforeToggle`,
  `onTransitionRun`/`Start`/`Cancel`, `popover`, `popoverTarget`, `popoverTargetAction`, `inert`) were
  added to this codebase's hand-maintained `PropTypesOf<T>` mirror types in `src/components/util/htmlProps/`.
- `InputBase`/`BasicTextbox` prop types now correctly mark validation-style props as optional
  (`Partial<ValidationStyleProps>`), since `useValidationStyleProps` always computes them internally -
  this was a gap left by the original `defaultProps` removal.
- A handful of `any`-typed `Component.propTypes` lookups (reaching into another component's `propTypes`
  static, which React types as `any`) were replaced with typed inline validators or explicit casts to
  satisfy `@typescript-eslint/no-unsafe-assignment`/`no-unsafe-member-access`.

## Testing

From the repository root, run the unit tests and the ES Components build:

```bash
npm test
npm run build --workspace es-components
```

To run Cypress locally, start the styleguide from `packages/es-components` with
`npm start`, wait for it to be available, then run in a second terminal:

```bash
cd packages/es-components
npx cypress run
```

A downstream application was tested with an earlier canary build without
reported errors. This does not verify every application or usage.

## Migration Path for Downstream Projects

If you're using ES Components in your project:

1. Update ES Components to a release that includes this PR once one is available.
2. Update React and React DOM to compatible React 19 versions, including their
   types if your application uses TypeScript.
3. Review the [React 19 upgrade guide](https://react.dev/blog/2024/04/25/react-19-upgrade-guide),
   check for affected deep imports, and test your application.

### Breaking Changes

- React 19 removes APIs including `findDOMNode`, function-component
  `defaultProps`, and React's automatic `propTypes` checks.
- ES Components now restricts package subpath imports through its `exports`
  field. Existing deep imports may need to change.

## Support & Troubleshooting

For issues upgrading to React 19:

1. **Official React 19 Documentation**: https://react.dev/blog/2024/12/05/react-19
2. **React 19 Migration Guide**: https://react.dev/blog/2024/04/25/react-19-upgrade-guide
3. **Check React 19 Compatibility**: https://react19.codethon.io/ (community compatibility tracker)
4. **Review component usage**: Ensure no deprecated React patterns are used
5. **Test thoroughly**: Run full test suite before deploying
6. **File issues**: Report any incompatibilities with specific components

### Known Ecosystem Issues

- **react-datepicker's `react-onclickoutside` dependency**: resolved - see "ESM `findDOMNode` SyntaxError
  (RESOLVED)" above. `react-datepicker` was upgraded to v9.1.0, which drops `react-onclickoutside`
  entirely.
- **Check before upgrade**: https://react19.codethon.io/ for full compatibility matrix

### Contributing Issues

If you encounter React 19 compatibility issues:

1. **ES Components**: Report in https://github.com/WTW-IM/es-components/issues
2. **React Core**: Report in https://github.com/facebook/react/issues
3. **Dependencies**: Report in the respective package's GitHub repository

## References

- **React Official Site**: https://react.dev
- **React 19 Release**: https://github.com/facebook/react/releases/tag/v19.0.0
- **NPM Package Registry**: https://www.npmjs.com (search package@version for official info)

## Timeline

- **Completed in this PR**: React 19 compatibility changes, including `defaultProps` removal,
  TypeScript fixes, and the Drawer/Popover Cypress overlay fix.
- **Completed**: `react-datepicker` upgraded 6.1.0 → 9.1.0 (with `date-fns` 2.x → 4.x and
  `@floating-ui/react` bumped to 0.27.x), closing the ESM `findDOMNode` `SyntaxError` gap described above.
  This was initially deferred as a "future" item but was escalated to required scope after a downstream
  consumer's real ESM-delivery testing confirmed it is a hard runtime failure, not just a dev-only
  warning.
- **Future**: Monitor for additional React 19 incompatibilities in the ecosystem as other dependencies
  catch up.

## QA Focus Areas

Reviewers and QA verifying this upgrade should pay particular attention to:

- **Drawer / Popover / SlidingPane**: root-caused and fixed dev-server overlay issue; Cypress suites
  re-enabled - verify these still render, open/close, and handle focus correctly across browsers.
- **Textbox-family components** (`Textbox`, `MaskedTextbox`, `Incrementer`, `DateInput`'s `Day`/`Year`,
  `Dropdown`): validation-style props (`borderColor`, `backgroundColor`, `boxShadow`, etc.) are now
  optional in the public prop types (previously enforced via `defaultProps`, which React 19 removed) -
  verify custom/consumer usages that don't pass these props still render with correct default validation
  styling.
- **`DatePicker`**: `propTypes` typing changed (the removed `React.WeakValidationMap` was replaced).
  React 19 no longer performs automatic `propTypes` checks, so do not rely on those warnings. Additionally,
  `react-datepicker` was upgraded 6.1.0 → 9.1.0 as part of this work (non-generic prop types, new
  `@floating-ui/react`-based positioning internally replacing Popper.js/`react-onclickoutside`) - verify
  single-date, range (`selectsRange`), and month/quarter/year custom-render usages all still work, along
  with the native mobile fallback (`NativeDatePicker`).
- **Components with `defaultProps` removed** (~28 components across earlier batches of this PR): verify
  default prop values still apply as expected when a consumer omits an optional prop.
- **`DateInput`**: the `minDate`/`maxDate`/`hasSetId` internal logic was restructured to satisfy stricter
  React Hooks lint rules without changing behavior - verify min/max date constraints and the `id` prop
  passthrough to the first date part still work as before.
