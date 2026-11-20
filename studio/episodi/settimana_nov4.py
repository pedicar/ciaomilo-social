import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
# Fonti lette il 20/11/2026:
# médecin traitant: ameli.fr «Le rôle du médecin traitant et le parcours de soins coordonnés» (70% nel percorso, 30% fuori; dai 16 anni)
# conservazione documenti: service-public.gouv.fr F19134 (verificato il 13/10/2026)
# vacanze di Natale: service-public.gouv.fr F31952 (verificato il 02/09/2026): dal 19/12/2026 al 04/01/2027, zone A, B, C
N='#0e2b60'; G='#ffd84d'
def carta(n, doc, durata, nota, bg, acc):
    return dict(d=3.0, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.9,'ding')],
      html=f'<span class="k" style="color:{acc}">Documento n. {n}</span><div class="mid pop" data-at="0.05">{doc}</div>'
           f'<div class="big pop" data-at="0.9" style="color:{acc};font-size:110px;line-height:1.1">{durata}</div>'
           f'<div class="p" data-at="1.4" style="opacity:.85">{nota}</div>')
R={
 'chat-medico-traitant': ('Chat dalla Francia', [
   chat('Mamma ❤️','👩',[
     (0.8,'in','Sei andata dal medico? Quanto ti hanno rimborsato?',''),
     (3.0,'out','Pochissimo 😩 Solo il 30%',''),
     (4.6,'in','Come il 30%?!',''),
     (5.8,'out','Non avevo dichiarato il médecin traitant',''),
     (7.6,'in','Il medico... che cosa?',''),
     (8.8,'out','Il medico di famiglia. Qui lo devi dichiarare tu',''),
     (10.8,'in','Pure il medico va dichiarato. Che Paese 😅','')],12.6),
   punch('Il consiglio di Milo','Dai 16 anni dichiara il médecin traitant: rimborso al 70%, non al 30%.','Lo fa il medico online con la carte Vitale. Fonte: ameli.fr', milo='documents'),
   endcard('Tu l\'hai già dichiarato il tuo médecin traitant?')]),
 'butto-o-tengo': ('Milo in 15 secondi', [
   dict(d=2.4, bg='#5b3cc4', fg='#fff', milo='documents', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">Butto o tengo?</span><div class="mid">I fogli che in Francia non devi buttare</div><div class="p" data-at="1.0" style="color:#ece6ff">Minimo legale. Tienili anche di più.</div>'),
   carta(1,'Buste paga','Fino alla pensione','Sì, tutte. Anche quella del primo lavoro.','#f5f9ff','#1769ef'),
   carta(2,'Quittances di affitto','Affitto + 3 anni','Anche il contratto e l\'état des lieux.','#fff6ec','#9a4a0c'),
   carta(3,'Bollette luce e gas','5 anni','Anche acqua, telefono e internet.','#f2faf6','#0f7a52'),
   carta(4,'Estratti conto','5 anni','Un addebito strano? Contestalo entro 13 mesi.','#fff5f4','#b3261c'),
   punch('Il consiglio di Milo','Una cartella per ogni tipo di foglio. E una copia digitale.','Fonte: service-public.fr', milo='laptop'),
   endcard('Tu sei da cassetto pieno o da cestino?')]),
 'chat-vacanze-natale': ('Chat dalla Francia', [
   chat('Nonna 👵','👵',[
     (0.8,'in','Allora a Natale venite giù? Quando arrivate?',''),
     (3.0,'out','Le scuole chiudono sabato 19 dicembre',''),
     (4.8,'in','E quando ricominciano?',''),
     (6.0,'out','Lunedì 4 gennaio',''),
     (7.6,'in','Due settimane?! Allora preparo le lasagne per 14 giorni',''),
     (9.8,'out','Nonna, siamo in quattro 😅',''),
     (11.2,'in','Appunto. Non basteranno 🙃','')],13.0),
   punch('Il consiglio di Milo','Vacanze di Natale: dal 19 dicembre al 4 gennaio.','Stesse date per le zone A, B e C. Fonte: service-public.fr', milo='welcome', bg='#0f7a52'),
   endcard('E tu a Natale torni in Italia o resti in Francia?')]),
}
for k in (sys.argv[1:] or R):
    ser,sc=R[k]; out,T=build(k,sc,series=ser); print(k,round(T,1),out)
