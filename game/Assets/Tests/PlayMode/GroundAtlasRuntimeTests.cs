using System.Collections.Generic;
using Eclipsia.Gameplay;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.U2D;

namespace Eclipsia.Tests.PlayMode
{
    /// <summary>
    /// Ground overhaul atlas proof (2026-12-27, candidate):
    /// GroundAtlas packs every Ground sprite (378 measured,
    /// one 8192x8192 preview page, no rotation/tight packing)
    /// and every contract name resolves untrimmed 512x256
    /// through ProductionArt.Ground256. PlayMode binds the
    /// packed page (measured 2026-12-27: all contract names
    /// share sactx-0-8192x8192-...-GroundAtlas, 1 distinct
    /// texture), so merged-ground groups bound by page count
    /// in play/player. Edit-mode screenshot captures bind
    /// unpacked source textures and show per-name groups;
    /// that is an editor-capture artefact, not the runtime
    /// grouping. Not POCO/device proof.
    /// </summary>
    public sealed class GroundAtlasRuntimeTests
    {
        [Test]
        public void GroundAtlasPacksAndResolvesContractNames()
        {
            var atlas = Resources.Load<SpriteAtlas>(
                "Production256/GroundAtlas");
            Assert.IsNotNull(atlas, "GroundAtlas in Resources");
            Assert.Greater(atlas.spriteCount, 300,
                "atlas sprite count");
            string[] names =
            {
                "ground_grass_a", "ground_dirt_a",
                "ground_cobble_a", "ground_marble_a",
                "trans_grass_dirt_edge_e_a",
                "trans_grass_cobble_convex_ne_a",
                "decal_foam_edge_e_a", "ground_water_deep_a",
            };
            var textures = new HashSet<int>();
            foreach (string name in names)
            {
                Sprite sprite = ProductionArt.Ground256(name);
                Assert.IsNotNull(sprite, name + " resolves");
                Assert.AreEqual(512,
                    Mathf.RoundToInt(sprite.rect.width), name);
                Assert.AreEqual(256,
                    Mathf.RoundToInt(sprite.rect.height), name);
                textures.Add(sprite.texture.GetInstanceID());
                Debug.Log("[GroundAtlasTest] " + name + " tex="
                    + sprite.texture.name + " "
                    + sprite.texture.width + "x"
                    + sprite.texture.height);
            }
            Debug.Log("[GroundAtlasTest] distinct textures for "
                + names.Length + " contract names in PlayMode: "
                + textures.Count + " atlasSprites="
                + atlas.spriteCount);
            Assert.LessOrEqual(textures.Count, 2,
                "contract sprites share atlas page texture(s)");
        }
    }
}
