import React from 'react';

import { createPortal } from 'react-dom';
import { screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

import viaTheme from 'es-components-via-theme';
import Popover, { RenderTriggerParams, PopoverProps } from './Popover';
import Popup from './Popup';
import OriginalButton from '../../controls/buttons/Button';
import { renderWithTheme } from '../../util/test-utils';

const Button = OriginalButton as ReturnType<
  typeof React.forwardRef<
    HTMLElement | undefined,
    React.JSX.IntrinsicElements['button'] & {
      styleType: keyof (typeof viaTheme)['buttonStyles']['button']['variant'];
    }
  >
>;

type PossibleProps = Partial<PopoverProps>;

function TestPopover(props?: PossibleProps) {
  const defaults: Omit<PopoverProps, 'renderTrigger'> = {
    name: 'popTest',
    title: 'Popover Title',
    content: 'This is the popover content.'
  };
  const renderTrigger = ({ ref, toggleShow, isOpen }: RenderTriggerParams) => (
    <Button
      onClick={toggleShow}
      aria-expanded={isOpen}
      ref={ref}
      styleType="primary"
    >
      Popover Trigger Button
    </Button>
  );
  const mergedProps: PopoverProps = {
    ...defaults,
    ...props,
    renderTrigger
  };
  return <Popover {...mergedProps} />;
}

it('can be toggled by clicking the button', async () => {
  const user = userEvent.setup();
  renderWithTheme(<TestPopover />);
  const trigger = await screen.findByText('Popover Trigger Button');

  await userEvent.click(trigger);
  const popoverContent = await screen.findByText(
    'This is the popover content.'
  );
  expect(popoverContent).toBeVisible();

  await user.click(trigger);
  expect(popoverContent).not.toBeVisible();
});

it('renders the title when provided', async () => {
  const user = userEvent.setup();
  renderWithTheme(<TestPopover />);
  await user.click(screen.getByText('Popover Trigger Button'));
  await screen.findByText('This is the popover content.');
  expect(await screen.findByText('Popover Title')).toBeInTheDocument();
});

it('can be closed using the close button', async () => {
  const user = userEvent.setup();
  renderWithTheme(<TestPopover hasCloseButton />);
  await user.click(screen.getByText('Popover Trigger Button'));
  const popoverContent = await screen.findByText(
    'This is the popover content.'
  );

  await user.click(await screen.findByRole('button', { name: /Close/ }));

  await waitFor(() => expect(popoverContent).not.toBeInTheDocument());
});

it('can be closed using the alternative close button', async () => {
  const user = userEvent.setup();
  renderWithTheme(<TestPopover hasAltCloseButton />);
  await user.click(screen.getByText('Popover Trigger Button'));
  await user.click(await screen.findByLabelText('Close'));
  await waitFor(() =>
    expect(screen.queryByText('This is the popover content.')).toBeNull()
  );
});

it('sets focus on a focusable element within the content', async () => {
  const user = userEvent.setup();
  const popoverContent = <a href="#test">Test link</a>;
  renderWithTheme(<TestPopover content={popoverContent} />);
  await user.click(await screen.findByText('Popover Trigger Button'));

  const dialog = await screen.findByRole('dialog');
  expect(dialog).toHaveFocus();
});

it.each([false, true])(
  'preserves shadow-root placement, focus and dismissal (StrictMode: %s)',
  async strictMode => {
    const user = userEvent.setup();
    const host = document.createElement('div');
    document.body.appendChild(host);
    const shadowRoot = host.attachShadow({ mode: 'open' });
    const container = document.createElement('div');
    shadowRoot.appendChild(container);
    const popover = createPortal(<TestPopover />, container);
    const { unmount } = renderWithTheme(
      strictMode ? <React.StrictMode>{popover}</React.StrictMode> : popover
    );

    try {
      // screen does not traverse shadow roots; query the portal boundary directly.
      // eslint-disable-next-line testing-library/no-node-access
      const queryDialog = () => shadowRoot.querySelector('[role="dialog"]');
      // eslint-disable-next-line testing-library/no-node-access
      const getActiveElement = () => shadowRoot.activeElement;
      const trigger = within(container).getByRole('button', {
        name: 'Popover Trigger Button'
      });
      await user.click(trigger);
      await waitFor(() => expect(queryDialog()).toBeInTheDocument());
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
      await waitFor(() => expect(getActiveElement()).toBe(queryDialog()));

      await user.keyboard('{Escape}');
      await waitFor(() => expect(queryDialog()).toBeNull());
      expect(getActiveElement()).toBe(trigger);

      await user.click(trigger);
      await waitFor(() => expect(queryDialog()).toBeInTheDocument());
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

      await user.click(document.body);
      await waitFor(() => expect(queryDialog()).toBeNull());
      expect(getActiveElement()).toBe(trigger);
    } finally {
      unmount();
      host.remove();
    }
  }
);

it('preserves the outside-click opt-out while allowing Escape dismissal', async () => {
  const user = userEvent.setup();
  renderWithTheme(<TestPopover disableRootClose />);
  const trigger = screen.getByRole('button', {
    name: 'Popover Trigger Button'
  });
  await user.click(trigger);
  const dialog = await screen.findByRole('dialog');

  await user.click(document.body);
  expect(dialog).toBeVisible();

  await user.keyboard('{Escape}');
  await waitFor(() => expect(dialog).not.toBeInTheDocument());
  expect(trigger).toHaveFocus();
});

it.each(['document', 'shadow'] as const)(
  'supports an initially open popup and cleans up its portal in a %s root',
  async rootType => {
    const host = document.createElement('div');
    document.body.appendChild(host);
    const root =
      rootType === 'shadow' ? host.attachShadow({ mode: 'open' }) : document;
    const container = document.createElement('div');
    (root === document ? host : root).appendChild(container);
    const { unmount } = renderWithTheme(
      createPortal(
        <Popup
          trigger={<button type="button">Initially open trigger</button>}
          transitionIn
          setIsOpen={jest.fn()}
          disableRootClose={false}
        >
          Initial popup content
        </Popup>,
        container
      )
    );

    try {
      // eslint-disable-next-line testing-library/no-node-access
      const queryPortal = () => root.querySelector('[data-floating-ui-portal]');
      await waitFor(() =>
        expect(queryPortal()).toHaveTextContent('Initial popup content')
      );
      const portal = queryPortal();

      unmount();
      expect(queryPortal()).toBeNull();
      expect(portal).not.toBeInTheDocument();
    } finally {
      unmount();
      host.remove();
    }
  }
);
