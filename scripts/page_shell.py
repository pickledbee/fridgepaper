"""Shared head, header and footer for pages that FridgePaper's scripts generate.

depth is how many folders deep the page is: 0 for the site root, 1 for tools/ or fridge-sheet/.
"""
from html import escape

SITE = "https://fridgepaper.co"


def head(title, description, path, depth=1, extra=""):
    up = "../" * depth
    t, d = escape(title), escape(description)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/style.css">
<!-- ADSENSE: paste your AdSense script tag on the next line once approved -->

<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BLV2XDN4JW"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-BLV2XDN4JW');
</script>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script src="/assets/track.js" defer></script>
{extra}</head>
<body>
<header class="site-header no-print">
  <a class="logo" href="/"><span class="magnet"></span><span>Fridge<b>Paper</b></span></a>
  <nav><a href="{up}printables/index.html">Printables</a><a href="{up}fridge-sheet/index.html">Fridge Sheet</a><a href="{up}tools/index.html">Free Tools</a><a href="{up}blog/index.html">Blog</a><a href="{up}about.html">About</a></nav>
</header>
<main>
"""


def foot(depth=1):
    up = "../" * depth
    return f"""</main>
<footer class="site-footer no-print">
  <p><b>FridgePaper</b> makes free printables and simple tools for busy families.</p>
  <p><a href="{up}about.html">About</a> · <a href="{up}contact.html">Contact</a> · <a href="{up}privacy.html">Privacy Policy</a> · Sister site: <a href="https://housetruce.com/?utm_source=fridgepaper&amp;utm_medium=footer" rel="noopener">House Truce</a></p>
  <p class="small">As an Amazon Associate, FridgePaper earns from qualifying purchases. © 2026 FridgePaper, a Pickled Bee Studios LLC site.</p>
</footer>
</body>
</html>
"""
