<script lang="ts">
  import * as buildInfo from '@/buildInfo';
  import CopyButton from './CopyButton.svelte';
  import { hostOs, osLabel } from './hostOs';

  const site = `${location.origin}${import.meta.env.BASE_URL}`;
  const os = hostOs();
  const llmsUrl = `${site}llms.txt`;
  const llmsShown = llmsUrl.replace(/^https?:\/\//, '');
  const agentPrompt = `Read ${llmsUrl} and help me get my DSPi connecting in this browser on ${osLabel(os)}.`;
  let promptShown = $state(false);
  const setupCmd = `curl -fsSL ${site}setup-linux.sh | sh`;
</script>

<details class="helper">
  <summary>Trouble connecting?</summary>
  <div class="rows">
    <div class="row">
      <span class="k">Troubleshooting</span>
      <a class="v" href="{buildInfo.REPO_URL}/wiki" target="_blank" rel="noreferrer">Notes ↗</a>
      <span></span>
    </div>
    <div class="row">
      <span class="k">Ask your AI</span>
      <a class="v" href={llmsUrl} target="_blank" rel="noreferrer">{llmsShown}</a>
      <span class="act">
        <CopyButton
          text={agentPrompt}
          label="Copy prompt for your AI agent"
          hint={agentPrompt}
          onresult={(ok) => { if (!ok) promptShown = true; }}
        />
      </span>
    </div>
    {#if promptShown}
      <div class="row wide"><code class="prompt">{agentPrompt}</code></div>
    {/if}
    {#if os === 'linux'}
      <div class="row" data-os="linux">
        <span class="k">Linux setup</span>
        <code class="v">{setupCmd}</code>
        <span class="act">
          <CopyButton text={setupCmd} label="Copy setup command" />
          <a href="{import.meta.env.BASE_URL}70-dspi.rules" download>70-dspi.rules</a>
        </span>
      </div>
    {/if}
  </div>
</details>

<style>
  .helper {
    display: flex;
    flex-direction: column;
    align-items: center;
    max-width: 94vw;
    font-family: var(--font-sans);
    font-size: 19px;
    color: var(--text-dim);
  }
  summary {
    padding: 4px 8px;
    font-size: 15px;
    color: color-mix(in oklab, var(--text) 80%, transparent);
    text-shadow: 0 1px 8px oklch(0% 0 0 / 0.8);
    cursor: pointer;
    user-select: none;
  }
  summary:hover,
  .helper[open] summary { color: var(--text); }
  .rows {
    display: grid;
    grid-template-columns: max-content minmax(0, max-content) max-content;
    margin-top: 6px;
    padding: 4px 20px;
    text-align: left;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    background: color-mix(in oklab, var(--bg) 82%, transparent);
    backdrop-filter: blur(8px);
  }
  .row { display: contents; }
  .row > * {
    display: flex;
    align-items: center;
    min-height: 50px;
    padding-right: 24px;
  }
  .row > :last-child { padding-right: 0; }
  .row + .row > * { border-top: 1px solid var(--border); }
  .row.wide > * { grid-column: 1 / -1; }
  .k {
    font-size: 14px;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    color: var(--text-dim);
  }
  .act { gap: 12px; }
  code {
    font-family: var(--font-mono);
    font-size: 17px;
    line-height: 1.4;
    color: var(--text);
    overflow-wrap: anywhere;
  }
  code.prompt { user-select: all; padding: 8px 0; }
  a {
    color: var(--accent);
    text-decoration: none;
  }
  a:hover { text-decoration: underline; }
  .rows :global(.copy-btn) {
    width: 34px;
    height: 34px;
  }
  .rows :global(.copy-btn svg) {
    width: 20px;
    height: 20px;
  }
</style>
