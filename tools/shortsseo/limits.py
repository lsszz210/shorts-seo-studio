"""Numeric limits and thresholds shared by validators, scoring, and tests.

Values follow the December 2026 public platform guides documented in the plugin reference
``references/platform-limits.md``. Change them here and in the reference together; the
consistency test checks that the two still agree.
"""

from __future__ import annotations

# --- Title -------------------------------------------------------------------------------
YOUTUBE_TITLE_MAX = 100          # T-01 hard maximum
TITLE_SOFT_MAX = 70              # T-01 advisory threshold for mobile
TITLE_MIN_COMFORT = 40           # scoring band
KEYWORD_FRONT_WINDOW = 40        # T-02 keyword must start inside the first 40 characters
EMOJI_MAX = 2                    # T-06
TITLE_REPEAT_LIMIT = 4           # T-09 same token four or more times
ALLCAPS_WORDS_MAX = 1            # T-05 at most one ALL-CAPS word of 4+ letters

# --- Hook --------------------------------------------------------------------------------
HOOK_WORDS_SOFT = 10             # H-03 Low threshold
HOOK_WORDS_MAX = 14              # H-03 Medium threshold
SLOW_OPENER_WINDOW = 40          # H-02 inspect only the opening characters

# --- Description -------------------------------------------------------------------------
YOUTUBE_DESC_MAX = 5000          # D-01
TIKTOK_CAPTION_MAX = 2200        # D-01
REELS_CAPTION_MAX = 2200         # D-01
PLATFORM_DESC_MAX = {
    "youtube": YOUTUBE_DESC_MAX,
    "tiktok": TIKTOK_CAPTION_MAX,
    "reels": REELS_CAPTION_MAX,
}
DESC_KEYWORD_WINDOW = 100        # D-02 keyword must appear in the first 100 characters

# --- Hashtags ----------------------------------------------------------------------------
HASHTAG_IGNORED_OVER = 60        # D-03 over 60 hashtags are all ignored by YouTube
HASHTAG_RECOMMEND_MIN = 2        # D-03 comfortable range
HASHTAG_RECOMMEND_MAX = 4
HASHTAG_SHOWN_BESIDE_TITLE = 3   # informational only

# --- Tags --------------------------------------------------------------------------------
TAGS_TOTAL_MAX = 500             # G-01 joined tag length in characters
TAGS_MIN_RECOMMENDED = 3         # G-02 Low when fewer than 3
TAGS_COMFORT_MAX = 12            # G-02 optimistic ceiling (aim 5 to 8)
TAGS_WARN_OVER = 20              # G-02 Medium above this
TAGS_SPECIFIC_MIN = 3            # search-fit score needs at least 3 specific tags

# --- Score and verdict -------------------------------------------------------------------
SCORE_READY_MIN = 80             # READY needs no High finding and >= 80
SCORE_STRICT_MIN = 90            # --strict mode raises the bar and also blocks Medium

# --- File handling guards ----------------------------------------------------------------
MAX_INPUT_BYTES = 256 * 1024     # skip oversized metadata files
MAX_BATCH_FILES = 500            # cap one directory run
