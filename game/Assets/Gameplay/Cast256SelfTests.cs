using System.Collections.Generic;
using UnityEngine;

namespace Eclipsia.Gameplay
{
    /// <summary>cast256 integration fixtures: every cast/enemy/boss
    /// key resolves to a sliced 256-PPU sheet cell (incl.
    /// Caster/Bruiser), direction rows match IsoMath convention,
    /// scales keep authored heights, FX layer present for enemies.
    /// Candidate art; empty failures = pass.</summary>
    public static class Cast256SelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            string[] npc = { "cast_nia", "cast_maren", "cast_alba" };
            string[] enemy = { "enemy_frontline", "enemy_rusher",
                "enemy_swarm", "enemy_shield", "enemy_caster",
                "enemy_bruiser", "boss_remnant" };
            foreach (string key in npc)
            {
                if (!ProductionArt.IsCharacterKey(key))
                    failures.Add(key + " not a character key");
                for (int row = 0; row < 8; row++)
                    for (int col = 0; col < 7; col++)
                        if (ProductionArt.CharacterFrame(key, row, col)
                            == null)
                            failures.Add(key + " cell " + row + "," + col
                                + " missing");
            }
            foreach (string key in enemy)
            {
                if (!ProductionArt.IsCharacterKey(key))
                    failures.Add(key + " not a character key");
                for (int row = 0; row < 8; row++)
                    for (int col = 0; col < 9; col++)
                        if (ProductionArt.CharacterFrame(key, row, col)
                            == null)
                            failures.Add(key + " cell " + row + "," + col
                                + " missing");
                if (ProductionArt.CharacterFxFrame(key, 0, 6) == null)
                    failures.Add(key + " fx attack cell missing");
            }
            // Direction rows: S,SE,E,NE,N,NW,W,SW (ground space).
            float[][] dirs = {
                new[] { 0f, -1f }, new[] { 1f, -1f },
                new[] { 1f, 0f }, new[] { 1f, 1f },
                new[] { 0f, 1f }, new[] { -1f, 1f },
                new[] { -1f, 0f }, new[] { -1f, -1f } };
            for (int i = 0; i < 8; i++)
                if (ProductionArt.CharacterDirectionRow(
                        dirs[i][0], dirs[i][1]) != i)
                    failures.Add("direction row " + i + " wrong");
            // Authored heights preserved: boss scale 3.10/1.75.
            float boss = ProductionArt.CharacterScale("boss_remnant").x;
            if (Mathf.Abs(boss - 3.10f / 1.75f) > 0.001f)
                failures.Add("boss scale " + boss);
            Sprite s = ProductionArt.Character("cast_nia", 0);
            if (s == null || Mathf.Abs(s.pixelsPerUnit - 256f) > 0.01f)
                failures.Add("nia S idle not 256 PPU");
            // Split-density pilot: every Nia cell comes from a
            // <=3072px part, so PPU stays 256 even under the
            // Android texture cap (source sheet would be ~128).
            for (int row = 0; row < 8; row++)
                for (int col = 0; col < 7; col++)
                {
                    Sprite c = ProductionArt.CharacterFrame(
                        "cast_nia", row, col);
                    if (c == null
                        || Mathf.Abs(c.pixelsPerUnit - 256f) > 0.01f
                        || Mathf.Abs(c.rect.width - 512f) > 0.01f
                        || Mathf.Abs(c.rect.height - 768f) > 0.01f)
                        failures.Add("nia split cell " + row + ","
                            + col + " not 512x768@256PPU");
                }
            return failures;
        }
    }
}
