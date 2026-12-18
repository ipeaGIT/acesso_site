+++
# Test page: embeds an external HTML site edge to edge, filling the screen below the site header.
widget = "blank"
headless = true
active = true
weight = 10
title = ""

[design]
  columns = "1"
+++

<style>
  /* Full-bleed: drop the section padding and the Bootstrap container/grid gutters for this section only. */
  #embed.home-section { padding: 0; }
  #embed > .container, #embed .row, #embed .row > [class*="col"] { max-width: none; width: 100%; margin: 0; padding: 0; }
  /* Fill the viewport below the header (112px on desktop, 72px at 900px and below). */
  #embed iframe { display: block; width: 100%; height: calc(100vh - var(--nav-h)); height: calc(100dvh - var(--nav-h)); border: 0; border-top: 1px solid var(--rule); background: #fff; }
  @media (max-width: 900px) {
    #embed iframe { height: calc(100vh - var(--nav-h-compact)); height: calc(100dvh - var(--nav-h-compact)); }
  }
</style>

<div class="embed-frame">
<iframe src="https://pedrossantos777.github.io/rais-interactive.github.io/"
        title="RAIS agregada em H3 (site externo)"
        referrerpolicy="no-referrer" allowfullscreen></iframe>
</div>
