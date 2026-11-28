"""Demo para comparar render simples x realista (mesa de escritório com notebook, celular e caneca).
Uso: blender -b -P demo_qualidade.py -- <simples|realista> <saida.png> [LxA]"""
import bpy, sys, math
a = sys.argv[sys.argv.index("--") + 1:]; modo, saida = a[0], a[1]
L, A = (int(v) for v in (a[2] if len(a) > 2 else "540x960").split("x"))
real = modo == "realista"
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene

def mat(nome, cor, rug, metal=0.0, emis=None, forca=0.0, vidro=False):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*cor, 1)
    # modo simples: tudo fosco e sem metal (como a cena do Pix)
    b.inputs["Roughness"].default_value = rug if real else max(rug, 0.6)
    b.inputs["Metallic"].default_value = metal if real else 0.0
    if vidro and real: b.inputs["Transmission Weight"].default_value = 1.0; b.inputs["IOR"].default_value = 1.5
    if emis: b.inputs["Emission Color"].default_value = (*emis, 1); b.inputs["Emission Strength"].default_value = forca
    return m

def cubo(nome, loc, esc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.name = nome
    o.scale = esc; o.data.materials.append(m)
    bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.02; bv.segments = 4
    return o

mesa = cubo("mesa", (0, 0, -0.05), (3, 3, 0.05), mat("mesa", (0.02, 0.02, 0.025), 0.1))
cubo("parede", (0, 2.2, 1.5), (4, 0.05, 2), mat("parede", (0.03, 0.035, 0.04), 0.8))
# notebook: base de alumínio + tela acesa
alu = mat("aluminio", (0.6, 0.62, 0.65), 0.28, metal=1.0)
cubo("base", (0, 0.3, 0.02), (0.75, 0.5, 0.015), alu)
tela = cubo("tampa", (0, 0.8, 0.45), (0.75, 0.015, 0.45), alu, rot=(math.radians(-12), 0, 0))
cubo("display", (0, 0.78, 0.45), (0.7, 0.005, 0.41), mat("display", (0, 0, 0), 0.05, emis=(0.15, 0.85, 0.55), forca=2.2), rot=(math.radians(-12), 0, 0))
# celular de vidro com tela âmbar, deitado na mesa
cubo("celular", (0.95, -0.35, 0.02), (0.16, 0.32, 0.012), mat("cel", (0.02, 0.02, 0.02), 0.05, metal=0.6), rot=(0, 0, math.radians(20)))
cubo("tela_cel", (0.95, -0.35, 0.034), (0.145, 0.3, 0.002), mat("telacel", (0, 0, 0), 0.03, emis=(1.0, 0.65, 0.15), forca=2.5), rot=(0, 0, math.radians(20)))
# caneca de cerâmica e copo de vidro
bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.28, location=(-0.95, -0.25, 0.14)); c = bpy.context.object
c.data.materials.append(mat("caneca", (0.85, 0.85, 0.82), 0.18)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=0.11, depth=0.32, location=(-0.6, -0.65, 0.16)); g = bpy.context.object
g.data.materials.append(mat("copo", (0.9, 0.95, 1.0), 0.02, vidro=True)); bpy.ops.object.shade_smooth()
# luzes
bpy.ops.object.light_add(type="AREA", location=(-2, -1.5, 2.5)); l = bpy.context.object; l.data.energy = 120; l.data.size = 2
l.data.color = (1.0, 0.85, 0.6); l.rotation_euler = (math.radians(50), 0, math.radians(-50))
bpy.ops.object.light_add(type="AREA", location=(2.2, 0.5, 1.5)); l = bpy.context.object; l.data.energy = 60; l.data.size = 1
l.data.color = (0.4, 1.0, 0.7); l.rotation_euler = (math.radians(70), 0, math.radians(70))
w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.005, 0.006, 0.008, 1)
# câmera baixa, olhando o notebook; foco no celular
bpy.ops.object.camera_add(location=(0.9, -3.4, 1.1)); cam = bpy.context.object; s.camera = cam
alvo = bpy.data.objects.new("alvo", None); s.collection.objects.link(alvo); alvo.location = (0.1, 0.1, 0.25)
t = cam.constraints.new("TRACK_TO"); t.target = alvo; cam.data.lens = 32
if real:
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = bpy.data.objects["celular"]; cam.data.dof.aperture_fstop = 1.8
try: s.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError: s.render.engine = "BLENDER_EEVEE"
e = s.eevee; e.taa_render_samples = 64 if real else 16
def seta(o, **kw):
    for k, v in kw.items():
        try: setattr(o, k, v)
        except Exception: pass
seta(e, use_raytracing=real, ray_tracing_method="SCREEN", shadow_ray_count=3 if real else 1, shadow_step_count=12 if real else 6,
     fast_gi_method="GLOBAL_ILLUMINATION", bokeh_max_size=200, use_bokeh_jittered=real)
seta(e.ray_tracing_options, resolution_scale="1", trace_max_roughness=0.6, use_denoise=True)
if real:  # neblina leve para os feixes de luz
    v = w.node_tree.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = 0.015
    w.node_tree.links.new(v.outputs[0], w.node_tree.nodes["World Output"].inputs["Volume"])
    s.use_nodes = True; nt = s.node_tree
    rl = next(n for n in nt.nodes if n.type == "R_LAYERS"); co = next(n for n in nt.nodes if n.type == "COMPOSITE")
    gl = nt.nodes.new("CompositorNodeGlare"); gl.glare_type = "FOG_GLOW"; gl.quality = "HIGH"; gl.mix = -0.7; gl.threshold = 0.8
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"]); nt.links.new(gl.outputs["Image"], co.inputs["Image"])
s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"
s.render.resolution_x, s.render.resolution_y = L, A; s.render.filepath = saida
bpy.ops.render.render(write_still=True)
