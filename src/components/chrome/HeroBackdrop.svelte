<script lang="ts">
  import { backdropMotionAllowed } from './heroMotion';

  const base = `${import.meta.env.BASE_URL}landing/`;
  const poster = `${base}hero-poster.jpg`;
  const animated = backdropMotionAllowed();

  // Chrome holds a frame or more each time a `loop` video wraps. Two players
  // hand off instead: just before the active one ends the hidden standby
  // starts, and it takes over on its first presented frame.
  const handoff = typeof HTMLVideoElement !== 'undefined' && 'requestVideoFrameCallback' in HTMLVideoElement.prototype;
  const LEAD_S = 0.1;
  const players: HTMLVideoElement[] = $state([]);
  let front = $state(0);

  $effect(() => {
    const [first, second] = players;
    if (!handoff || !first || !second) return;
    let alive = true;
    const handOff = (from: number) => {
      const active = players[from];
      const standby = players[1 - from];
      const onFrame = (_now: number, meta: { mediaTime: number }) => {
        if (!alive) return;
        if (!(meta.mediaTime >= active.duration - LEAD_S)) {
          active.requestVideoFrameCallback(onFrame);
          return;
        }
        standby.requestVideoFrameCallback(() => {
          if (!alive) return;
          front = 1 - from;
          active.pause();
          active.currentTime = 0;
          handOff(1 - from);
        });
        void standby.play();
      };
      active.requestVideoFrameCallback(onFrame);
    };
    handOff(0);
    return () => { alive = false; };
  });

  // If a handoff never happens (the standby was refused playback), restart in place.
  function restartIfFront(i: number) {
    if (front !== i) return;
    players[i].currentTime = 0;
    void players[i].play();
  }
</script>

<div class="backdrop" aria-hidden="true">
  {#if animated}
    {#each handoff ? [0, 1] : [0] as i (i)}
      <video
        bind:this={players[i]}
        class:standby={handoff && front !== i}
        autoplay={i === 0}
        muted
        loop={!handoff}
        playsinline
        preload="auto"
        {poster}
        onended={() => { restartIfFront(i); }}
      >
        <source src="{base}hero.webm" type='video/webm; codecs="av01.0.08M.08"' />
        <source src="{base}hero.mp4" type="video/mp4" />
      </video>
    {/each}
  {:else}
    <img src={poster} alt="" />
  {/if}
  <div class="scrim"></div>
</div>

<style>
  .backdrop {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
    background: var(--bg);
  }
  video,
  img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: brightness(0.72) saturate(0.85);
  }
  .standby { opacity: 0; }
  .scrim {
    position: absolute;
    inset: 0;
    background:
      radial-gradient(
        ellipse 46% 60% at 50% 50%,
        color-mix(in oklab, var(--bg) 86%, transparent) 0%,
        color-mix(in oklab, var(--bg) 60%, transparent) 55%,
        transparent 100%
      ),
      linear-gradient(
        to bottom,
        transparent 55%,
        color-mix(in oklab, var(--bg) 70%, transparent)
      );
  }
</style>
