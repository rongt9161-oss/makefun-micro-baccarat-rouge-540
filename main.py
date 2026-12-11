import os

# Entry for make.fun: Baccarat Rouge 540: Write the Home Recipe.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Baccarat Rouge 540-inspired home blend (original, not the commercial formula). Materials, from any perfumery supplier: 10 ml perfumer's alcohol, 6 drops saffron tincture, 8 drops jasmine absolute (10%), 12 drops amberwood accord, 8 drops ambroxan (10% in DPG), 3 drops fir balsam, 5 drops cedarwood oil, 4 drops sugar-cane accord, 2 drops oakmoss absolute (10%). Order: dissolve oakmoss, fir balsam and cedar in the alcohol, add amberwood and ambroxan, then jasmine and sugar cane, saffron last; swirl gently. Macerate sealed and dark for 21 days, swirling every other day, then chill 48 hours and filter. Final strength is about 20% aromatics; rest one more week before wearing. Patch-test first; keep away from eyes and flames."
# 729 characters — inside the 1-1000 gate. No trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
