class_name McVisualConfig
extends RefCounted
## SINGLE SWAP POINT for the main-character visual (user direction
## 2026-12-29: simple shape 3D placeholder, NO Elyra art for now).
##
## While USE_PLACEHOLDER is true:
## - Combat3DPlayerProto shows PLACEHOLDER_SCENE_PATH (bright
##   capsule/head/cone shapes + "MC PLACEHOLDER" label) instead of
##   the white proto capsule, and hides the 12-shard rig visual
##   (shard/combat logic unchanged).
## - Main3D does NOT load/bind the HD-2D Elyra sprite controller
##   (hd2d_status == "placeholder_mc") and no HQ GLB is loaded.
##
## TO SWAP IN A REAL 3D MC: point PLACEHOLDER_SCENE_PATH at the
## real scene (feet at origin, facing -Z, ~1.7 m tall, root
## Node3D, body mesh child named "Body"). Nothing else changes.
## TO RESTORE THE HD-2D ELYRA SPRITE: set USE_PLACEHOLDER = false;
## Main3D binds the sprite controller again and the capsule/shard
## fallback visuals return. That is the whole swap either way.
const USE_PLACEHOLDER := true
const PLACEHOLDER_SCENE_PATH := \
		"res://scenes/characters/mc_placeholder_3d.tscn"
