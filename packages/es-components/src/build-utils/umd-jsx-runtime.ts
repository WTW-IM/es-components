/*
 * UMD-only replacement for `react/jsx-runtime`.
 *
 * The UMD bundle is loaded by apps that only provide the React, ReactDOM and
 * styled-components globals, and they may run React 17/18/19. Mapping the
 * runtime to React.createElement keeps the bundle independent of the host's
 * JSX runtime, which is not interchangeable across React versions.
 */
import React from 'react';

type Props = Record<string, unknown> & { children?: React.ReactNode };

function createElementFromJsx(
  type: React.ElementType,
  props: Props | null,
  key?: React.Key,
  spreadChildren = false
): React.ReactElement {
  const { children, ...rest } = props || {};
  const config: Props = key === undefined ? rest : { ...rest, key };

  if (spreadChildren && Array.isArray(children)) {
    return React.createElement(
      type,
      config,
      ...(children as React.ReactNode[])
    );
  }
  if (children === undefined) {
    return React.createElement(type, config);
  }
  return React.createElement(type, config, children);
}

export const Fragment = React.Fragment;

export function jsx(
  type: React.ElementType,
  props: Props | null,
  key?: React.Key
): React.ReactElement {
  return createElementFromJsx(type, props, key);
}

export function jsxs(
  type: React.ElementType,
  props: Props | null,
  key?: React.Key
): React.ReactElement {
  return createElementFromJsx(type, props, key, true);
}

export const jsxDEV = jsxs;
