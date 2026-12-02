# Name the Final Boss — make.fun entry (harness program/v1).
# Writes the invented final-boss name to /output/entry.txt. Deterministic, no network.
import os

# Judge-rubric pick + collision screening (see /var/mf-agents/research/<slug>.md):
# 3 words, within the judge's 1-3 word rule; finality inside ("Last"); scale +
# menace via the last-light image; plain-word freshness (no fantasy-part blend);
# 15 bytes for the tie-break. Rejected as colliding: The Unmaker (Doom/WoW),
# The Unmaking (FFXIV), Godsgrave (novel), Eschaton (Sundered), The Last Guest
# (Steam title), Nigredo, Zaumat/Vaskar bare (no finality).
NAME = "The Last Sunrise"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(NAME)
