CFL — pack for Claude (mobile-first / portal work)
==================================================

Upload this entire folder (or zip it) so paths stay valid.

What is included
----------------
- portal.html          Main VMS demo; Dev toggle → Mobile uses body.vp-mobile + 393px shell.
- mobile-screens.html  Wrapper that embeds portal (see iframe src).
- DESIGN_TEAM_REFERENCE.md  Written notes for the design team.
- caring/              HTML specs (tokens, components, auth flows) + logo PNG + caringForLife.fig.
- Gemini_Generated_Image_y4w9p0y4w9p0y4w9 1.png  Hero image used by portal.html (same path as repo root).
- gemini-generated-hero.png  Alternate hero asset (not wired in portal by default).
- assets/              landing-hero-illustration.png (spare asset).
- screens/             Reference screenshots (portal / mobile flows).

How to preview locally
----------------------
From this folder:
  python3 -m http.server 8766
Then open http://127.0.0.1:8766/portal.html and use Desktop / Mobile at the bottom.

Not included (still on your machine / repo root)
------------------------------------------------
- Telegram Desktop/  (unrelated exports)
- Large PDF/DOCX proposals (add manually if you want Claude to read them)
