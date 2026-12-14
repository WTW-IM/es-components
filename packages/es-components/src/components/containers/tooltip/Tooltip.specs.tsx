import React from 'react';
import { createPortal } from 'react-dom';
import { waitFor, screen, act, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

import Tooltip from './Tooltip';
import { renderWithTheme } from '../../util/test-utils';

it('displays when the mouse enters the target and hides when the mouse leaves the target', async () => {
  renderWithTheme(
    <Tooltip name="test" content="this is the tooltip">
      this is the target
    </Tooltip>
  );

  const target = await screen.findByText('this is the target');
  await userEvent.hover(target);

  expect(await screen.findByRole('tooltip')).toBeVisible();

  await userEvent.unhover(target);

  await waitFor(() => {
    expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();
  });
});

it('is displayed on mouseDown if disableHover is true', async () => {
  renderWithTheme(
    <Tooltip name="test" content="this is the tooltip" disableHover>
      this is the target
    </Tooltip>
  );

  const target = await screen.findByText('this is the target');
  await userEvent.hover(target);

  await waitFor(() => {
    expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();
  });

  await userEvent.click(target);
  expect(await screen.findByRole('tooltip')).toBeVisible();

  await userEvent.click(target);
  await waitFor(() => {
    expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();
  });
});

it('is displayed/hidden on focus/blur of target', async () => {
  renderWithTheme(
    <Tooltip name="test" content="this is the tooltip" disableHover>
      this is the target
    </Tooltip>
  );

  const target = await screen.findByText('this is the target');
  act(() => target.focus());

  expect(await screen.findByRole('tooltip')).toBeVisible();

  await userEvent.tab();
  await waitFor(() => {
    expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();
  });
});

it('is hidden when ESC is pressed', async () => {
  renderWithTheme(
    <Tooltip name="test" content="this is the tooltip" disableHover>
      this is the target
    </Tooltip>
  );

  const target = await screen.findByText('this is the target');
  await userEvent.click(target);

  expect(await screen.findByRole('tooltip')).toBeVisible();

  await userEvent.type(target, '{esc}');
  await waitFor(() => {
    expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();
  });
});

it.each([false, true])(
  'preserves shadow-root placement and dismissal (StrictMode: %s)',
  async strictMode => {
    const user = userEvent.setup();
    const host = document.createElement('div');
    document.body.appendChild(host);
    const shadowRoot = host.attachShadow({ mode: 'open' });
    const container = document.createElement('div');
    shadowRoot.appendChild(container);
    const tooltip = createPortal(
      <Tooltip name="shadow" content="Shadow tooltip" disableHover disableFocus>
        Shadow target
      </Tooltip>,
      container
    );
    const { unmount } = renderWithTheme(
      strictMode ? <React.StrictMode>{tooltip}</React.StrictMode> : tooltip
    );

    try {
      // screen does not traverse shadow roots; query the portal boundary directly.
      // eslint-disable-next-line testing-library/no-node-access
      const queryTooltip = () => shadowRoot.querySelector('[role="tooltip"]');
      const trigger = within(container).getByRole('button', {
        name: 'Shadow target'
      });
      await user.click(trigger);
      await waitFor(() => expect(queryTooltip()).toBeInTheDocument());
      expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();

      await user.keyboard('{Escape}');
      await waitFor(() => expect(queryTooltip()).toBeNull());

      await user.click(trigger);
      await waitFor(() => expect(queryTooltip()).toBeInTheDocument());
      expect(screen.queryByRole('tooltip')).not.toBeInTheDocument();

      await user.click(document.body);
      await waitFor(() => expect(queryTooltip()).toBeNull());
    } finally {
      unmount();
      host.remove();
    }
  }
);

it('preserves hover and focus interactions inside a shadow root', async () => {
  const user = userEvent.setup();
  const host = document.createElement('div');
  document.body.appendChild(host);
  const shadowRoot = host.attachShadow({ mode: 'open' });
  const container = document.createElement('div');
  shadowRoot.appendChild(container);
  const { unmount } = renderWithTheme(
    createPortal(
      <Tooltip name="shadow-interactions" content="Shadow tooltip">
        Shadow target
      </Tooltip>,
      container
    )
  );

  try {
    // eslint-disable-next-line testing-library/no-node-access
    const queryTooltip = () => shadowRoot.querySelector('[role="tooltip"]');
    const trigger = within(container).getByRole('button', {
      name: 'Shadow target'
    });

    await user.hover(trigger);
    await waitFor(() => expect(queryTooltip()).toBeInTheDocument());
    await user.unhover(trigger);
    await waitFor(() => expect(queryTooltip()).toBeNull());

    act(() => trigger.focus());
    await waitFor(() => expect(queryTooltip()).toBeInTheDocument());
    act(() => trigger.blur());
    await waitFor(() => expect(queryTooltip()).toBeNull());
  } finally {
    unmount();
    host.remove();
  }
});
