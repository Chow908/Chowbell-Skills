# Chowbell Games playbook script: q_snd.py
# Query which sounds a level uses.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
rows=[]
for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.AmbientSound):
    l=a.get_actor_label()
    if l.startswith('snd_'):
        ac=a.get_editor_property('audio_component'); s=ac.get_editor_property('sound')
        rows.append((l, ac.is_playing(), s.get_name() if s else None, round(ac.get_editor_property('volume_multiplier'),2)))
print(len(rows),'snd_ actors; playing:',sum(1 for r in rows if r[1]))
for r in rows:
    if not r[0].startswith('snd_mosquito'): print(r)
print([r for r in rows if r[0].startswith('snd_mosquito')][:2], 'mosquitoes playing', sum(1 for r in rows if r[0].startswith('snd_mosquito') and r[1]))
