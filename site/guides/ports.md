---
layout: default
title: Install game ports
permalink: /guides/ports/
---
<article class="post-content guide-content">
  <div class="page-heading"><p class="eyebrow">Optional guide</p><h1>Install game ports</h1><p>Add standalone games to TreeFrogUI with the installer or a Ports Collection archive.</p></div>
  <section class="installer-callout">
    <p class="eyebrow">The easy way · TreeFrogUI Installer</p>
    <h2>Add ports from your desktop.</h2>
    <p>The installer can download and install ports for you. Or get a Ports Collection archive and install it manually using the steps below.</p>
    <div class="actions">
      <a class="button" href="https://github.com/tzubertowski/TreeFrogUI-installer/releases">Get upstream TreeFrogUI Installer</a>
      <a class="text-link" href="https://github.com/tzubertowski/TreeFrogUI_PortsCollection/releases">Browse Ports Collection releases →</a>
    </div>
  </section>
  {% capture guide_markdown %}{% include generated-guides/ports.md %}{% endcapture %}
  {{ guide_markdown | markdownify }}
</article>
