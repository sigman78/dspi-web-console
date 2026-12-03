<script lang="ts">
  interface Props {
    text: string;
    label: string;
    hint?: string;
    onresult?: (ok: boolean) => void;
  }
  const { text, label, hint, onresult }: Props = $props();

  let state = $state<'idle' | 'copied' | 'failed'>('idle');

  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      state = 'copied';
    } catch {
      state = 'failed';
    }
    onresult?.(state === 'copied');
    setTimeout(() => { state = 'idle'; }, 1500);
  }

  const title = $derived(
    state === 'copied' ? 'Copied' : state === 'failed' ? 'Copy failed' : (hint ?? label)
  );
</script>

<button type="button" class="copy-btn" class:failed={state === 'failed'} {title} aria-label={label} onclick={copy}>
  {#if state === 'copied'}
    <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" /></svg>
  {:else if state === 'failed'}
    <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8" /></svg>
  {:else}
    <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.2" /><path d="M10.5 5.5V3.7a1.2 1.2 0 0 0-1.2-1.2H3.7a1.2 1.2 0 0 0-1.2 1.2v5.6a1.2 1.2 0 0 0 1.2 1.2h1.8" /></svg>
  {/if}
  <span class="sr" role="status">{state === 'copied' ? 'Copied' : state === 'failed' ? 'Copy failed' : ''}</span>
</button>

<style>
  .copy-btn {
    display: grid;
    place-items: center;
    flex: none;
    width: 22px;
    height: 22px;
    padding: 0;
    border: none;
    border-radius: var(--radius-s);
    background: transparent;
    color: var(--copy-color, var(--text-dim));
    cursor: pointer;
    position: relative;
  }
  .copy-btn.failed { color: var(--err); }
  .sr {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip-path: inset(50%);
  }
  .copy-btn:hover {
    background: color-mix(in oklab, currentColor var(--tint), transparent);
  }
</style>
