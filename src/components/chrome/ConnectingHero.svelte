<script lang="ts">
  import { connection, activeSession } from '@/state';
  import { connectRequested, webUsbUnsupportedReason } from '@/runtime';
  import ConnectHelper from './ConnectHelper.svelte';
  import CopyButton from './CopyButton.svelte';
  import HeroBackdrop from './HeroBackdrop.svelte';
  import HeroFooter from './HeroFooter.svelte';

  let busy = $state(false);
  const unsupported = webUsbUnsupportedReason();
  const base = import.meta.env.BASE_URL;

  // Mirrors StatusPill.svelte's text/disabled derivation. Kept duplicated
  // (six lines of switch) rather than extracted; the two presentations may
  // diverge and an early shared module would be the wrong abstraction.
  const text = $derived.by(() => {
    if (unsupported) return 'WEBUSB UNAVAILABLE';
    switch (connection.phase) {
      case 'ready':      return `ONLINE · ${activeSession()?.device?.info.serial ?? ''}`;
      case 'connecting': return 'CONNECTING…';
      case 'errored':    return 'ERROR';
      case 'noDevice':   return 'WAITING FOR DEVICE…';
    }
  });

  const showUnsupportedFirmware = $derived(
    connection.errorKind === 'unsupported-firmware'
  );
  const showPagedFirmware = $derived(
    connection.errorKind === 'paged-firmware'
  );
  // Shown only after a real claim failure (errorKind === 'device-in-use'), so it
  // never appears when the device is simply unplugged (that path has no error).
  const showDeviceInUse = $derived(
    connection.errorKind === 'device-in-use'
  );
  const showErrorPanel = $derived(
    connection.error !== null && !showUnsupportedFirmware && !showPagedFirmware && !showDeviceInUse
  );

  const showAnyPanel = $derived(
    unsupported !== null || connection.error !== null
  );

  const disabled = $derived(
    busy || unsupported !== null || connection.phase === 'connecting'
  );

  async function connect() {
    if (disabled) return;
    // 'connected' is intentionally NOT in the disabled predicate (button stays
    // live); the handler still no-ops so a stray click doesn't re-enter connect.
    if (connection.connected) return;
    busy = true;
    try {
      await connectRequested();
    } catch {
      // connectRequested already reported the failure with its errorKind.
    } finally {
      busy = false;
    }
  }
</script>

<HeroBackdrop />
<div class="connecting-hero">
  <h1><img class="logo" src="{base}app.svg" alt="" /><span>DSPi <span class="accent">Web Console</span></span></h1>
  <p class="subtitle">Tune, route and wire up your DSPi right from the browser.</p>
  <div class="cta">
    {#if !unsupported}
      <button class="connect" onclick={connect} disabled={disabled} title={text}>
        CONNECT
      </button>
    {/if}
    {#if !showAnyPanel}
      <div class="status">{text}</div>
    {/if}
  </div>
  <a class="demo" href="{base}?mock">Try the demo</a>
  {#if unsupported}
    <div class="unsupported-panel alert-panel warn" role="alert" aria-label="WebUSB unavailable">
      <div class="alert-panel__header">WEBUSB UNAVAILABLE</div>
      <pre class="alert-panel__body">{unsupported}</pre>
    </div>
  {:else}
    {#if showUnsupportedFirmware}
      <div class="alert-panel warn" role="alert" aria-label="Firmware update required">
        <div class="alert-panel__header">FIRMWARE UPDATE REQUIRED</div>
        <pre class="alert-panel__body">{connection.error}</pre>
      </div>
    {:else if showPagedFirmware}
      <div class="alert-panel warn" role="alert" aria-label="Firmware not supported yet">
        <div class="alert-panel__header">FIRMWARE NOT SUPPORTED YET</div>
        <pre class="alert-panel__body">{connection.error}</pre>
      </div>
    {:else if showDeviceInUse}
      <div class="held-panel alert-panel warn" role="alert" aria-label="Device in use">
        <div class="alert-panel__header">DEVICE IN USE</div>
        <div class="alert-panel__body alert-panel__body--rich">
          <p>Couldn't get exclusive access to the DSPi. Usually one of:</p>
          <ul class="causes">
            <li>It's already open in another browser tab or window.</li>
            <li>The DSPi Console desktop app is running — close it.</li>
            <li>Another program has the device open.</li>
            <li>On Windows, the USB control interface isn't using WinUSB (bind it with Zadig).</li>
          </ul>
          <p>Close whatever's using it, then click CONNECT to retry.</p>
        </div>
      </div>
    {/if}
    {#if showErrorPanel}
      <div class="alert-panel" role="alert" aria-label="Connection error details">
        <div class="alert-panel__header">
          <span>ERROR</span>
          <CopyButton text={connection.error ?? ''} label="Copy diagnostics" />
        </div>
        <pre class="alert-panel__body">{connection.error}</pre>
      </div>
    {/if}
  {/if}
  {#if !connection.connected}
    <ConnectHelper />
  {/if}
</div>
<HeroFooter />

<style>
  .connecting-hero {
    position: relative;
    isolation: isolate;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 10px;
    max-width: 100%;
    font-family: var(--font-mono);
    text-align: center;
  }
  h1 {
    display: flex;
    align-items: center;
    gap: 0.28em;
    margin: 0;
    font-family: var(--font-sans);
    font-size: clamp(48px, 9vh, 72px);
    white-space: nowrap;
    font-weight: 700;
    line-height: 1.02;
    letter-spacing: -0.02em;
    color: var(--text);
    text-shadow: 0 2px 4px oklch(0% 0 0 / 0.6), 0 2px 28px oklch(0% 0 0 / 0.7);
  }
  h1 .accent { color: var(--accent); }
  .logo {
    width: 0.92em;
    height: 0.92em;
    filter: drop-shadow(0 2px 12px oklch(0% 0 0 / 0.6));
  }
  .subtitle {
    margin: 0 0 8px;
    max-width: min(520px, 90vw);
    font-family: var(--font-sans);
    font-size: 16px;
    line-height: 1.45;
    color: var(--text);
    text-shadow: 0 1px 3px oklch(0% 0 0 / 0.8), 0 1px 16px oklch(0% 0 0 / 0.7);
  }
  .connect {
    padding: 11px 30px;
    background: color-mix(in oklab, var(--accent) var(--tint-strong), var(--bg));
    border: 1px solid var(--accent);
    color: var(--text);
    font-family: inherit;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 2px;
    border-radius: var(--radius-s);
    box-shadow: 0 0 24px color-mix(in oklab, var(--accent) 28%, transparent);
    cursor: pointer;
  }
  .connect:hover:not(:disabled) {
    background: color-mix(in oklab, var(--accent) 38%, var(--bg));
  }
  .connect:disabled {
    cursor: default;
    opacity: var(--dim-disabled);
    box-shadow: none;
  }
  .cta {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 7px;
  }
  .demo {
    margin-top: 4px;
    padding: 2px 0;
    font-family: var(--font-sans);
    font-size: 14px;
    color: color-mix(in oklab, var(--text) 85%, transparent);
    text-shadow: 0 1px 8px oklch(0% 0 0 / 0.8);
    text-decoration: none;
    border-bottom: 1px solid var(--border-hi);
  }
  .demo:hover { color: var(--text); border-bottom-color: var(--text-dim); }
  .status {
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--accent);
    text-shadow: 0 1px 6px oklch(0% 0 0 / 0.9);
  }
  .alert-panel {
    --tone: var(--err);
    margin-top: 2px;
    width: min(640px, 90vw);
    border: 1px solid color-mix(in oklab, var(--tone) 55%, var(--border));
    background: color-mix(in oklab, var(--tone) 8%, var(--panel-solid));
    border-radius: var(--radius);
    overflow: hidden;
    text-align: left;
  }
  .alert-panel.warn { --tone: var(--warn); }
  .alert-panel__header {
    --copy-color: var(--tone);
    display: flex;
    align-items: center;
    justify-content: space-between;
    min-height: 26px;
    box-sizing: border-box;
    padding: 2px 8px 2px 12px;
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--tone);
    background: color-mix(in oklab, var(--tone) var(--tint), transparent);
    border-bottom: 1px solid color-mix(in oklab, var(--tone) 35%, var(--border));
  }
  .alert-panel__body {
    margin: 0;
    padding: 10px 12px;
    font-family: var(--font-mono);
    font-size: 11px;
    line-height: 1.5;
    color: var(--text);
    white-space: pre-wrap;
    word-break: break-word;
  }
  .alert-panel__body--rich { white-space: normal; }
  /* Raw error text is clamped, never scrolled; the header's copy button
     carries the full text. */
  .alert-panel__body:not(.alert-panel__body--rich) {
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 4;
    line-clamp: 4;
    overflow: hidden;
    padding-bottom: 0;
    margin-bottom: 10px;
  }
  .alert-panel__body p { margin: 0; }
  .causes {
    margin: 6px 0;
    padding-left: 18px;
    display: flex;
    flex-direction: column;
    gap: 3px;
  }
  .causes li { color: var(--text-dim); }
</style>
