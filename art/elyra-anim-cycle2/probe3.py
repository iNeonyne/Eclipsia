import bpy
act=bpy.data.actions['run_loop']
print("slots",[(s.identifier,s.target_id_type) for s in act.slots])
for L in act.layers:
 for s in L.strips:
  print("strip",s, s.type)
  try: print(" channelbags", list(s.channelbags))
  except Exception as e: print(" cb err",e)
  for cb in s.channelbags:
   print("  cb fcurves",len(cb.fcurves))
   for fc in list(cb.fcurves)[:8]: print("   ",fc.data_path,fc.array_index,[(round(k.co.x,1),round(k.co.y,3)) for k in fc.keyframe_points])
# legacy?
print("fcurves attr", hasattr(act,'fcurves'))
