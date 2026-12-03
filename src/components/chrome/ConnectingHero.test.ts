import { describe, test, expect, vi, beforeEach } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/svelte';
import ConnectingHero from './ConnectingHero.svelte';
import { hostOs } from './hostOs';
import { backdropMotionAllowed } from './heroMotion';
import { dispatch, mintConnId, resetAppState } from '@/state';

vi.mock('@/runtime/boot', () => ({
  connectRequested: vi.fn().mockResolvedValue(undefined),
  reportConnectError: vi.fn(),
  webUsbUnsupportedReason: vi.fn(() => null),
}));

vi.mock('./hostOs', async (orig) => ({
  ...(await orig<typeof import('./hostOs')>()),
  hostOs: vi.fn(() => 'mac' as const),
}));
vi.mock('./heroMotion', () => ({ backdropMotionAllowed: vi.fn(() => true) }));

import { connectRequested, webUsbUnsupportedReason } from '@/runtime';

beforeEach(() => {
  resetAppState();
  vi.mocked(webUsbUnsupportedReason).mockReturnValue(null);
  vi.mocked(hostOs).mockReturnValue('mac');
  vi.mocked(backdropMotionAllowed).mockReturnValue(true);
});

describe('ConnectingHero — status text', () => {
  test('noDevice → WAITING FOR DEVICE…', () => {
    resetAppState();
    render(ConnectingHero);
    expect(screen.getByText('WAITING FOR DEVICE…')).toBeInTheDocument();
  });

  test('connecting → CONNECTING…', () => {
    dispatch({ t: 'requested', id: mintConnId() });
    render(ConnectingHero);
    expect(screen.getByText('CONNECTING…')).toBeInTheDocument();
  });

  test('error → full diagnostics panel replaces the status line', () => {
    const full = 'usb pipe broken\n  at transfer (chunk.js:42)\n  at connect (chunk.js:17)';
    dispatch({ t: 'failed', id: mintConnId(), message: full });
    render(ConnectingHero);
    expect(document.querySelector('.status')).toBeNull();
    const panel = screen.getByRole('alert');
    expect(panel).toHaveTextContent('usb pipe broken');
    expect(panel).toHaveTextContent('at transfer (chunk.js:42)');
    expect(panel).toHaveTextContent('at connect (chunk.js:17)');
  });

  test('non-error states do not render the diagnostics panel', () => {
    resetAppState();
    render(ConnectingHero);
    expect(screen.queryByRole('alert')).not.toBeInTheDocument();
  });

  test('device-in-use error renders the DEVICE IN USE advisory with probable causes, not the diagnostics panel', () => {
    dispatch({
      t: 'failed',
      id: mintConnId(),
      message: 'Unable to claim interface. — tried interface 0. …',
      errorKind: 'device-in-use',
    });
    render(ConnectingHero);
    const panel = screen.getByRole('alert', { name: /device in use/i });
    expect(panel).toHaveTextContent('another browser tab');
    expect(panel).toHaveTextContent(/isn't using WinUSB \(bind it with Zadig\)/);
    // The raw diagnostics panel is suppressed in favor of the advisory.
    expect(screen.queryByLabelText('Connection error details')).not.toBeInTheDocument();
    expect(document.querySelector('.status')).toBeNull();
    // Retry stays available.
    expect(screen.getByRole('button', { name: 'CONNECT' })).not.toBeDisabled();
  });

  test('unsupported-firmware error renders a dedicated upgrade panel, not the red diagnostics one', () => {
    dispatch({
      t: 'failed',
      id: mintConnId(),
      message: 'DSPi firmware 1.1.2 is below the minimum supported 1.1.3. Update the device firmware to 1.1.3 or newer, then reconnect.',
      errorKind: 'unsupported-firmware',
    });
    render(ConnectingHero);
    const panel = screen.getByRole('alert', { name: /firmware/i });
    expect(panel).toHaveTextContent('1.1.2');
    expect(panel).toHaveTextContent('1.1.3');
    expect(screen.queryByLabelText('Connection error details')).not.toBeInTheDocument();
    // Retry stays available — the user can reconnect after updating.
    expect(screen.getByRole('button', { name: 'CONNECT' })).not.toBeDisabled();
  });
});

describe('ConnectingHero — button behavior', () => {
  test('noDevice → button enabled', () => {
    resetAppState();
    render(ConnectingHero);
    expect(screen.getByRole('button', { name: 'CONNECT' })).not.toBeDisabled();
  });

  test('connecting → button disabled', () => {
    dispatch({ t: 'requested', id: mintConnId() });
    render(ConnectingHero);
    expect(screen.getByRole('button', { name: 'CONNECT' })).toBeDisabled();
  });

  test('error → button enabled (allows retry)', () => {
    dispatch({ t: 'failed', id: mintConnId(), message: 'oops' });
    render(ConnectingHero);
    expect(screen.getByRole('button', { name: 'CONNECT' })).not.toBeDisabled();
  });

  test('webusb unsupported → CONNECT button is not rendered', () => {
    vi.mocked(webUsbUnsupportedReason).mockReturnValue('no navigator.usb');
    resetAppState();
    render(ConnectingHero);
    expect(screen.queryByRole('button', { name: 'CONNECT' })).not.toBeInTheDocument();
  });

  test('webusb unsupported → renders the reason in an alert panel', () => {
    vi.mocked(webUsbUnsupportedReason).mockReturnValue('this browser cannot do USB');
    resetAppState();
    render(ConnectingHero);
    const panel = screen.getByRole('alert');
    expect(panel).toHaveTextContent('this browser cannot do USB');
  });

  test('clicking enabled button calls connectRequested once', async () => {
    resetAppState();
    vi.mocked(connectRequested).mockClear();
    render(ConnectingHero);
    await fireEvent.click(screen.getByRole('button', { name: 'CONNECT' }));
    expect(connectRequested).toHaveBeenCalledTimes(1);
  });

  test('clicking disabled button does not call connectRequested', async () => {
    dispatch({ t: 'requested', id: mintConnId() });
    vi.mocked(connectRequested).mockClear();
    render(ConnectingHero);
    await fireEvent.click(screen.getByRole('button', { name: 'CONNECT' }));
    expect(connectRequested).not.toHaveBeenCalled();
  });
});

describe('ConnectingHero — connect helper', () => {
  const open = () => {
    const { container } = render(ConnectingHero);
    return container.querySelector<HTMLDetailsElement>('details.helper')!;
  };

  test('folded by default', () => {
    expect(open().open).toBe(false);
  });

  test('still offered when WebUSB is unavailable', () => {
    vi.mocked(webUsbUnsupportedReason).mockReturnValue('no navigator.usb');
    const { container } = render(ConnectingHero);
    expect(container.querySelector('details.helper')).not.toBeNull();
  });

  test('Linux gets the udev setup command and rules link', () => {
    vi.mocked(hostOs).mockReturnValue('linux');
    const el = open();
    expect(el.querySelector('[data-os=linux]')).toHaveTextContent('setup-linux.sh | sh');
    expect(el.querySelector('a[href$="70-dspi.rules"]')).not.toBeNull();
  });

  test('non-Linux hosts get no OS-specific row', () => {
    const el = open();
    expect(el.querySelector('[data-os]')).toBeNull();
  });
});

describe('ConnectingHero — copy', () => {
  const stubClipboard = (writeText: (t: string) => Promise<void>) => {
    Object.defineProperty(navigator, 'clipboard', { value: { writeText }, configurable: true });
  };

  test('agent copy writes the prompt with the llms.txt URL of the serving site', async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    stubClipboard(writeText);
    render(ConnectingHero);
    await fireEvent.click(screen.getByRole('button', { name: 'Copy prompt for your AI agent' }));
    expect(writeText).toHaveBeenCalledWith(
      expect.stringContaining(`Read ${location.origin}${import.meta.env.BASE_URL}llms.txt and help me`),
    );
  });

  test('error copy writes the full diagnostics, not the clamped view', async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    stubClipboard(writeText);
    const full = Array.from({ length: 30 }, (_, i) => `line ${i}`).join('\n');
    dispatch({ t: 'failed', id: mintConnId(), message: full });
    render(ConnectingHero);
    await fireEvent.click(screen.getByRole('button', { name: 'Copy diagnostics' }));
    expect(writeText).toHaveBeenCalledWith(full);
  });

  test('a failed agent copy reveals the prompt inline and reports the failure', async () => {
    stubClipboard(vi.fn().mockRejectedValue(new Error('denied')));
    const { container } = render(ConnectingHero);
    expect(container.querySelector('code.prompt')).toBeNull();
    await fireEvent.click(screen.getByRole('button', { name: 'Copy prompt for your AI agent' }));
    await screen.findByText('Copy failed');
    expect(container.querySelector('code.prompt')).toHaveTextContent('llms.txt');
  });
});

describe('ConnectingHero — backdrop', () => {
  test('animated by default', () => {
    const { container } = render(ConnectingHero);
    expect(container.querySelector('video')).not.toBeNull();
  });

  test('reduced motion or save-data swaps the video for the still poster', () => {
    vi.mocked(backdropMotionAllowed).mockReturnValue(false);
    const { container } = render(ConnectingHero);
    expect(container.querySelector('video')).toBeNull();
    expect(container.querySelector('.backdrop img')).not.toBeNull();
  });
});
