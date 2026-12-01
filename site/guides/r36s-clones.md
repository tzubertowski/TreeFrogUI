---
layout: default
title: Fake R36S and Hichip Clone Compatibility
description: Check whether a fake R36S-style handheld matches a TreeFrogUI-supported R36SX or Hichip clone, and choose the correct SD-card backup and install files.
permalink: /guides/r36s-clones/
---

<article class="post-content guide-content">
  <div class="page-heading"><p class="eyebrow">Before you install</p><h1>Fake R36S and Hichip clone compatibility</h1><p>“R36S” is used loosely for several handhelds with different boards, kernels and boot menus. TreeFrogUI does not support every device sold under that name. Match your hardware to a tested setup before preparing an SD card.</p></div>

  <h2>Quick identification</h2>
  <ul>
    <li><strong>R36SX:</strong> the sticker often says R36S, the boot logo says R36SX (usually v2.6 or v2.7), and there is no HDMI output.</li>
    <li><strong>R36HD:</strong> similar to the R36SX, with a mini HDMI port on top. The tested clone is identified as R36S-H.05-V1.2.</li>
  </ul>

  <h2>Supported R36SX-family devices</h2>
  <ul>
    <li><strong>R36SX v2.6 and v2.7:</strong> supported with their matching setup in the <a href="{{ '/guides/installation/' | relative_url }}">installation guide</a>.</li>
    <li><strong>R36SX v3.0:</strong> reported compatible using the v2.7 setup; this revision has not been independently verified.</li>
  </ul>

  <h2>R36HD setup</h2>
  <p>Use the <a href="https://github.com/tzubertowski/H.OS_stock_backup/releases/download/stock-backups-v1/R36HD_stock.7z">R36HD stock backup</a> and apply the <code>install_first/r36sx/</code> overlay. Follow the complete setup and warnings in the <a href="{{ '/guides/installation/' | relative_url }}">installation guide</a>.</p>

  <h2>Other “fake R36S” or Hichip clones</h2>
  <p>A similar shell or product listing alone does not confirm compatibility. The tested R36HD setup applies to R36S-H.05-V1.2-style hardware; other kernel or device-tree revisions may need a different setup. The repository has no verified setup for the original RK3326 R36S, so its TreeFrogUI compatibility is unconfirmed. Keep a backup of the original card and do not assume an R36SX backup is safe for an unverified clone.</p>
  <p>For the full supported-device list and backup links, see <a href="{{ '/guides/installation/' | relative_url }}">Install TreeFrogUI</a>. The source installation notes are also available in the <a href="https://github.com/tzubertowski/TreeFrogUI/blob/main/install.md#r36sx-clones-r36hd-etc">repository install guide</a>.</p>
</article>
