import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
# Fonti lette il 04/12/2026:
# CEAM: service-public.gouv.fr F34441 (verificato il 22/10/2026): gratuita, individuale, si chiede dal compte ameli,
#   almeno 20 giorni prima della partenza; se è tardi, certificato provvisorio scaricabile subito, valido 3 mesi; CEAM valida 2 anni max
# Congés payés: service-public.gouv.fr F2258 (verificato il 30/04/2026): 2,5 jours ouvrables al mese, 30 all'anno (5 settimane);
#   ouvrables = tutti i giorni tranne il riposo settimanale (di solito la domenica) e i festivi non lavorati
# Acquisti a distanza: service-public.gouv.fr F10485 (verificato il 01/01/2026): almeno 14 giorni dal giorno dopo la ricezione,
#   non serve motivare, bisogna avvisare il venditore (rimandare il pacco non basta), rimborso entro 14 giorni
# Rumore: service-public.gouv.fr F612 (verificato il 24/10/2025): tapage nocturne tra le 22 e le 7, amende forfaitaire 68 €
#   (180 € dopo 45 giorni); anche di giorno il rumore eccessivo può essere sanzionato
N='#0e2b60'; G='#ffd84d'
def regola(n, tit, txt, nota, bg, acc):
    return dict(d=3.2, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.9,'ding')],
      html=f'<span class="k" style="color:{acc}">Regola n. {n}</span><div class="big pop" data-at="0.05" style="color:{acc};font-size:96px;line-height:1.1">{tit}</div>'
           f'<div class="mid pop" data-at="0.7" style="font-size:56px;line-height:1.25">{txt}</div>'
           f'<div class="p" data-at="1.4" style="opacity:.85">{nota}</div>')
R={
 'chat-ceam': ('Chat dalla Francia', [
   chat('Mamma ❤️','👩',[
     (0.8,'in','Allora il 20 arrivi? Hai preso la tessera sanitaria europea?',''),
     (3.2,'out','Quella blu? Mamma, io ho la carte Vitale 😎',''),
     (5.2,'in','E se ti senti male qui? 🤒',''),
     (6.8,'out','…ok, la chiedo dal mio account ameli',''),
     (8.6,'in','Fallo subito, dicono 20 giorni prima della partenza!',''),
     (10.6,'out','Mancano 13 giorni 😱',''),
     (12.0,'in','Allora scarica il certificato provvisorio. Te l\'ho detto io 🙃','')],14.2),
   punch('Il consiglio di Milo','La CEAM è gratis: si chiede dal compte ameli, almeno 20 giorni prima di partire.','In ritardo? Il certificato provvisorio si scarica subito e vale 3 mesi. Fonte: service-public.fr', milo='documents'),
   endcard('Tu ce l\'hai già la tessera europea?')]),
 'chat-ferie': ('Chat dalla Francia', [
   chat('Collega 💼','💼',[
     (0.8,'in','Tu poses tes congés pour Noël ?','(Metti le ferie per Natale?)'),
     (3.0,'out','Sì! Una settimana, da lunedì a venerdì',''),
     (4.8,'in','Alors ça fait 6 jours ouvrables','(Allora sono 6 giorni lavorativi)'),
     (7.0,'out','6?! Ma il sabato non lavoro 😳',''),
     (8.6,'in','Le samedi compte aussi, sauf si ton entreprise compte en jours ouvrés','(Il sabato conta, se l\'azienda non conta in jours ouvrés)'),
     (11.6,'out','Mi hanno rubato un sabato 🙃','')],13.6),
   punch('Il consiglio di Milo','In Francia maturi 2,5 jours ouvrables al mese: 30 all\'anno, cioè 5 settimane.','Ouvrables = tutti i giorni tranne la domenica e i festivi. Fonte: service-public.fr', milo='budget'),
   endcard('Quanti giorni di ferie ti scalano per una settimana?')]),
 'regali-online': ('Milo in 15 secondi', [
   dict(d=2.6, bg='#b3261c', fg='#fff', milo='laptop', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">Regali comprati online?</span><div class="mid">Hai 14 giorni per ripensarci</div><div class="p" data-at="1.0" style="color:#ffe9e6">Le 3 regole, in 15 secondi.</div>'),
   regola(1,'14 giorni','Dal giorno dopo che ricevi il pacco.','Il venditore può darti anche più tempo.','#fff5f4','#b3261c'),
   regola(2,'Avvisa il venditore','Non devi spiegare perché.','Ma rimandare il pacco e basta non vale.','#f5f9ff','#1769ef'),
   regola(3,'Rimborso','Entro 14 giorni da quando l\'hai avvisato.','Può aspettare di ricevere il pacco indietro.','#f2faf6','#0f7a52'),
   punch('Il consiglio di Milo','Vale per gli acquisti a distanza: online, per telefono, per corrispondenza.','Fonte: service-public.fr · Salvalo per dopo Natale', milo='budget'),
   endcard('Tu hai già finito i regali?')]),
 'chat-tombolata': ('Chat dalla Francia', [
   chat('Cugina 🎄','👩',[
     (0.8,'in','Sabato tombolata da te! Fino alle 2 come a casa 🎲',''),
     (3.0,'out','Fino alle 2? Qui c\'è il tapage nocturne',''),
     (4.8,'in','Il che?',''),
     (5.8,'out','Dalle 22 alle 7 non si può disturbare i vicini',''),
     (7.8,'in','E se urliamo «Tombola!»? 😅',''),
     (9.4,'out','L\'amende forfaitaire è 68 euro',''),
     (11.0,'in','Allora tombola sottovoce. E invitiamo i vicini 🙃','')],13.2),
   punch('Il consiglio di Milo','Tapage nocturne: dalle 22 alle 7. L\'amende forfaitaire è di 68 €.','Anche di giorno il rumore eccessivo si può sanzionare. Fonte: service-public.fr', milo='documents', bg='#5b3cc4'),
   endcard('Da voi la tombola finisce a che ora?')]),
}
for k in (sys.argv[1:] or R):
    ser,sc=R[k]; out,T=build(k,sc,series=ser); print(k,round(T,1),out)
