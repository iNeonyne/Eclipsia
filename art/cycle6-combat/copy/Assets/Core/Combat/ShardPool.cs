// Shard pool: the SINGLE allocation table (cycle-6 unified spec).
// Pure C#, no UnityEngine. Elyra has ONE pool of 12 white shards
// (4 Large / 5 Medium / 3 Small). Every form, skill, morph, idle
// state and ultimate is an arrangement of those same 12 - no echo
// shards, no conjured extras, wings and phantom blades included.
// This table is the code mirror of spec/shard-pool.json in the
// cycle-6 pack; the pack validator cross-checks the two so a spec
// edit cannot drift from code (or vice versa). Counts are
// { Large, Medium, Small } per role; every state sums to {4,5,3}.
using System.Collections.Generic;

namespace Eclipsia.Core.Combat
{
    public static class ShardPool
    {
        public const int TotalShards = 12;
        public const int LargeCount = 4;
        public const int MediumCount = 5;
        public const int SmallCount = 3;

        /// <summary>One arrangement state: role name -> {L, M, S}.</summary>
        public sealed class State
        {
            public readonly string Id;
            public readonly string Form;
            public readonly bool BasicsAllowed;
            public readonly Dictionary<string, int[]> Roles;

            public State(string id, string form, bool basics,
                Dictionary<string, int[]> roles)
            {
                Id = id; Form = form; BasicsAllowed = basics;
                Roles = roles;
            }

            public int[] Totals()
            {
                var t = new int[3];
                foreach (int[] r in Roles.Values)
                    for (int i = 0; i < 3; i++) t[i] += r[i];
                return t;
            }
        }

        private static int[] R(int l, int m, int s)
        {
            return new[] { l, m, s };
        }

        public static readonly State[] States =
        {
            new State("idle_orbit", "none", false,
                new Dictionary<string, int[]> {
                    { "orbit", R(4, 5, 3) } }),
            new State("morph_orbit", "switching", false,
                new Dictionary<string, int[]> {
                    { "orbit", R(4, 5, 3) } }),
            new State("dual_rest", "Dual Blades", true,
                new Dictionary<string, int[]> {
                    { "blade_near", R(1, 2, 1) },
                    { "blade_far", R(1, 2, 1) },
                    { "orbit", R(2, 1, 1) } }),
            new State("dawnbrand_arc", "Dual Blades S1", false,
                new Dictionary<string, int[]> {
                    { "blade_near", R(1, 2, 1) },
                    { "blade_far", R(1, 2, 1) },
                    { "orbit", R(2, 1, 1) } }),
            new State("twinfall_cross", "Dual Blades S2", false,
                new Dictionary<string, int[]> {
                    { "blade_near", R(1, 2, 1) },
                    { "blade_far", R(1, 2, 1) },
                    { "orbit", R(2, 1, 1) } }),
            new State("radiant_waltz", "Dual Blades S3", false,
                new Dictionary<string, int[]> {
                    { "arc_near", R(1, 2, 1) },
                    { "arc_far", R(1, 2, 1) },
                    { "orbit", R(2, 1, 1) } }),
            new State("sword_rest", "Sword", true,
                new Dictionary<string, int[]> {
                    { "blade", R(3, 3, 1) },
                    { "guard", R(0, 0, 2) },
                    { "orbit", R(1, 2, 0) } }),
            new State("cinder_halo", "Sword S1", false,
                new Dictionary<string, int[]> {
                    { "halo_ring", R(3, 3, 1) },
                    { "guard_empty_grip", R(0, 0, 2) },
                    { "orbit", R(1, 2, 0) } }),
            new State("emberfall_cleave", "Sword S2", false,
                new Dictionary<string, int[]> {
                    { "blade", R(3, 3, 1) },
                    { "guard", R(0, 0, 2) },
                    { "orbit", R(1, 2, 0) } }),
            new State("forgeheart_aegis", "Sword S3", false,
                new Dictionary<string, int[]> {
                    { "dome_plates", R(3, 3, 3) },
                    { "orbit", R(1, 2, 0) } }),
            new State("scythe_rest", "Scythe", true,
                new Dictionary<string, int[]> {
                    { "crescent", R(3, 2, 1) },
                    { "shaft", R(1, 2, 1) },
                    { "orbit", R(0, 1, 1) } }),
            new State("umbral_lance_flight", "Scythe S1", false,
                new Dictionary<string, int[]> {
                    { "lance_flying", R(2, 1, 1) },
                    { "interim_crescent", R(1, 2, 1) },
                    { "shaft", R(1, 2, 1) } }),
            new State("reapers_toll", "Scythe S2", false,
                new Dictionary<string, int[]> {
                    { "crescent", R(3, 2, 1) },
                    { "shaft", R(1, 2, 1) },
                    { "orbit", R(0, 1, 1) } }),
            new State("grave_orbit", "Scythe S3", false,
                new Dictionary<string, int[]> {
                    { "orbiting_crescent", R(3, 2, 1) },
                    { "shaft", R(1, 2, 1) },
                    { "orbit", R(0, 1, 1) } }),
            new State("ult_dual_twin_seraphim", "Dual ultimate", true,
                new Dictionary<string, int[]> {
                    { "blade_near", R(1, 1, 1) },
                    { "blade_far", R(1, 1, 1) },
                    { "phantom_near", R(0, 2, 0) },
                    { "phantom_far", R(0, 1, 1) },
                    { "wing_near", R(1, 0, 0) },
                    { "wing_far", R(1, 0, 0) } }),
            new State("ult_sword_cinder_sovereign", "Sword ultimate",
                true, new Dictionary<string, int[]> {
                    { "greatblade", R(3, 3, 1) },
                    { "guard", R(0, 0, 2) },
                    { "wing_near", R(0, 1, 0) },
                    { "wing_far", R(0, 1, 0) },
                    { "crown", R(1, 0, 0) } }),
            new State("ult_sword_aegis", "Sword ultimate + S3", false,
                new Dictionary<string, int[]> {
                    { "dome_plates", R(3, 3, 3) },
                    { "wing_near", R(0, 1, 0) },
                    { "wing_far", R(0, 1, 0) },
                    { "crown", R(1, 0, 0) } }),
            new State("ult_scythe_pale_harvest", "Scythe ultimate",
                true, new Dictionary<string, int[]> {
                    { "crescent", R(3, 2, 1) },
                    { "shaft", R(1, 2, 1) },
                    { "wing_near", R(0, 1, 0) },
                    { "wing_far", R(0, 0, 1) } }),
        };

        /// <summary>Conservation gate: every state is exactly the
        /// pool, by size class and in total. Empty list = pass.</summary>
        public static List<string> Validate()
        {
            var failures = new List<string>();
            foreach (State state in States)
            {
                int[] t = state.Totals();
                if (t[0] != LargeCount || t[1] != MediumCount
                    || t[2] != SmallCount
                    || t[0] + t[1] + t[2] != TotalShards)
                    failures.Add(state.Id + " sums to "
                        + t[0] + "L/" + t[1] + "M/" + t[2]
                        + "S, pool is 4L/5M/3S = 12");
                foreach (KeyValuePair<string, int[]> role
                    in state.Roles)
                    for (int i = 0; i < 3; i++)
                        if (role.Value[i] < 0)
                            failures.Add(state.Id + "/" + role.Key
                                + " has a negative shard count");
            }
            return failures;
        }
    }
}
