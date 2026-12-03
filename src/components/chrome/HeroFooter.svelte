<script lang="ts">
  import * as buildInfo from '@/buildInfo';

  type Icon = 'github' | 'issues' | 'wiki' | 'firmware' | 'discord' | 'mail';
  const links: { label: string; href: string; icon: Icon }[] = [
    { label: 'GitHub', href: buildInfo.REPO_URL, icon: 'github' },
    { label: 'Issues', href: `${buildInfo.REPO_URL}/issues`, icon: 'issues' },
    { label: 'Wiki', href: `${buildInfo.REPO_URL}/wiki`, icon: 'wiki' },
    { label: 'Firmware', href: buildInfo.FIRMWARE_URL, icon: 'firmware' },
    { label: 'Discord', href: buildInfo.DSPI_DISCORD_URL, icon: 'discord' },
  ];
</script>

{#snippet glyph(icon: Icon)}
  {#if icon === 'github'}
    <svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" stroke="none" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z" /></svg>
  {:else}
    <svg viewBox="0 0 24 24" aria-hidden="true">
      {#if icon === 'issues'}
        <circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="1.6" fill="currentColor" />
      {:else if icon === 'wiki'}
        <path d="M2 5.5C4.5 4 8 4 12 6.5c4-2.5 7.5-2.5 10-1v13c-2.5-1.5-6-1.5-10 1-4-2.5-7.5-2.5-10-1z" /><path d="M12 6.5v13" />
      {:else if icon === 'firmware'}
        <rect x="6" y="6" width="12" height="12" rx="2" /><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4" />
      {:else if icon === 'discord'}
        <path d="M4 5h16v11H10l-6 4.5z" />
      {:else}
        <rect x="3" y="5" width="18" height="14" rx="2" /><path d="m3 7 9 6 9-6" />
      {/if}
    </svg>
  {/if}
{/snippet}

<footer>
  <nav aria-label="Project links">
    {#each links as link (link.label)}
      <a href={link.href} target="_blank" rel="noreferrer">{@render glyph(link.icon)}{link.label}</a>
    {/each}
    <a href="mailto:{buildInfo.CONTACT_EMAIL}">{@render glyph('mail')}{buildInfo.CONTACT_EMAIL}</a>
  </nav>
  <div class="meta">
    <a href={buildInfo.LICENSE_URL} target="_blank" rel="noreferrer">MIT</a>
    <span>{buildInfo.COPYRIGHT}</span>
    <span>v{buildInfo.APP_VERSION} ({buildInfo.GIT_SHA})</span>
  </div>
</footer>

<style>
  footer {
    position: fixed;
    inset: auto 0 0 0;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 2px 24px;
    padding: 8px 16px;
    font-family: var(--font-mono);
    font-size: 11px;
    letter-spacing: 0.3px;
    color: color-mix(in oklab, var(--text) 60%, transparent);
    background: linear-gradient(to top, color-mix(in oklab, var(--bg) 90%, transparent), transparent);
  }
  nav,
  .meta {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0 14px;
  }
  nav {
    gap: 0 18px;
    font-size: 12px;
    color: color-mix(in oklab, var(--text) 72%, transparent);
  }
  a {
    color: inherit;
    text-decoration: none;
  }
  nav a {
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }
  svg {
    width: 14px;
    height: 14px;
    flex: none;
    fill: none;
    stroke: currentColor;
    stroke-width: 1.6;
    stroke-linecap: round;
    stroke-linejoin: round;
  }
  a:hover {
    color: var(--text);
    text-decoration: underline;
  }
</style>
