# Benchmark brief — perf/streaming (≥3 comparables, Cycle 3)

Lessons only; no proprietary expression copied. Eclipsia target:
120 FPS render / 60 Hz sim, most mobiles, dense compact open world.

1. **CrossCode** (2D action RPG, area/map-based): large dense maps
   were its perf cliff — canvas CPU-bound, loading optimisations and
   music-load fixes shipped post-launch; pathfinding needed merged
   NavMap nodes, not per-tile A*. Lesson: budget per-cell content +
   audio residency before content fills cells; merge navigation
   graphs; warn/perf-mode early. Maps to Q-11/Q-12 cell budgets.
   Sources: steamcommunity.com/games/368340 announcements
   1688177728636207103, moddb.com/news/path-finding-in-crosscode.
2. **UNSIGHTED** (Unity top-down action): very low min spec, 60/120
   FPS supported, vsync always on — frame pacing tied to display.
   Lesson: a 2D Unity action game can hold high refresh on modest
   hardware if texture/draw discipline holds; decide vsync/pacing
   policy explicitly for 120→60→40 divisor ladder (Q-13).
   Source: pcgamebenchmarks.com/game/unsighted-103054 (estimates,
   labelled as such there — not measured proof for Eclipsia).
3. **Octopath Traveler: Champions of the Continent** (mobile HD-2D):
   capped 30 FPS with frequent skips even on flagship-class phones,
   pillarboxed single aspect — pixel art ≠ cheap on mobile when
   effects/post/aspect are undisciplined. Lesson: Eclipsia's
   120 FPS claim needs device proof per tier, dynamic resolution,
   aspect handling; never assume sprites are free. Maps to Q-7/Q-13.
   Source: androidpolice.com/octopath-traveler-champions-of-the-
   continent-release/ (2022 launch state).

Net: streaming/residency discipline (Q-10–Q-12) is the perf game;
frame target is proven on device or it is NOT RUN.
