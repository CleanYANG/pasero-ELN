# Website v2 generators (2026-12-29)

Python scripts that wrote features.html, feature-*.html, tools.html, pricing.html, founder.html and patched the older pages.
They were run from /home/claude/canvas; paths inside are absolute to that folder. features_old.html is the previous features page, used as the source for the pricing table and the founder story.
tools/*.html come from tools-pages.py, which now builds the new nav (taken from privacy.html), the picture cards (tools_icons.py) and the tools/index.html redirect itself. white_patch.py and golive_patch.py were one-off and need no re-run.
