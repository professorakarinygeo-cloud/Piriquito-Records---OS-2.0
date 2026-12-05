import gi, json
from pathlib import Path
gi.require_version('Gtk','3.0')
from gi.repository import Gtk
p=Path.home()/'.local/share/piriquito-records/drafts.json'
w=Gtk.Window(title='Piriquito Records — OS 2.0')
w.set_default_size(760,480)
w.connect('destroy',Gtk.main_quit)
box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=12)
box.set_border_width(24)
w.add(box)
h=Gtk.Label()
h.set_markup('<span size="xx-large" weight="bold">Piriquito Records</span>')
box.pack_start(h,False,False,0)
box.pack_start(Gtk.Label(label='Estúdio de lançamentos • modo local'),False,False,0)
artist=Gtk.Entry(placeholder_text='Nome artístico')
title=Gtk.Entry(placeholder_text='Título do lançamento')
for e in (artist,title): box.pack_start(e,False,False,0)
audio=Gtk.FileChooserButton(title='Selecionar música')
cover=Gtk.FileChooserButton(title='Selecionar capa')
for e in (audio,cover): box.pack_start(e,False,False,0)
status=Gtk.Label(label='Rascunhos locais. Distribuição online ainda não conectada.')
def save(b):
    if not artist.get_text().strip() or not title.get_text().strip():
        status.set_text('Preencha artista e título.')
        return
    try:
        p.parent.mkdir(parents=True,exist_ok=True)
        rows=json.loads(p.read_text()) if p.exists() else []
        rows.append(dict(artist=artist.get_text(),title=title.get_text(),audio=audio.get_filename(),cover=cover.get_filename()))
        p.write_text(json.dumps(rows,ensure_ascii=False,indent=2))
        status.set_text('Rascunho salvo neste computador.')
    except Exception as e: status.set_text(str(e))
b=Gtk.Button(label='Salvar rascunho')
b.connect('clicked',save)
box.pack_start(b,False,False,0)
def show(b):
    rows=json.loads(p.read_text()) if p.exists() else []
    d=Gtk.MessageDialog(transient_for=w,buttons=Gtk.ButtonsType.OK,text='Lançamentos locais')
    d.format_secondary_text('\n'.join(r['artist']+' — '+r['title'] for r in rows) or 'Nenhum rascunho')
    d.run()
    d.destroy()
b=Gtk.Button(label='Meus lançamentos')
b.connect('clicked',show)
box.pack_start(b,False,False,0)
box.pack_start(status,False,False,0)
w.show_all()
Gtk.main()
