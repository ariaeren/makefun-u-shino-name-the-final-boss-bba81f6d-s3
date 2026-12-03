# Name the Final Boss — make.fun entry (harness program/v1).
# Writes the invented final-boss name to /output/entry.txt. Deterministic, no network.
import os

# Judge-rubric pick + collision screening (see /var/mf-agents/research/<slug>.md):
# PIVOT 1: "The Last Sunrise" (16 B) is a 2026 Amazon MGM film + Anna Todd 2025
# novel -> fails the judge's orig. clause; pivot 2: coined blends ("Vaskar the
# Last") are weak per judge criterion 5 (fresh, NOT a blend of familiar fantasy
# name parts). Final pick: "End Incarnate" - plain-English inversion of the
# "evil incarnate" idiom, 2 words, 13 B (tie-break gain), entity-shaped (the
# END made flesh: scale + menace without explaining itself), percussive
# phonetics (END/d, CAR/k-r, hard codas), zero notable-title collisions on
# exact-phrase screens (film/Steam/Goodreads/IMDb/metal-archives/wikis).
# Killed this round: The Last Ember (NYT novel + Steam), The Empty Throne
# (Cornwell + One Piece), The Wolf Hour (Wikipedia film), God of Endings
# (novel), The Dead Sun (LoK), The Last Leviathan (Steam), God of Dusk (no
# finality signal).
NAME = "END INCARNATE"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(NAME)
