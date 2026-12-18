import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
# Settimana 21-27 dicembre 2026. Fonti lette il 18/12/2026:
# Arrêt maladie: ameli.fr «Arrêt maladie : les démarches du salarié» (05/08/2026): 48 ore per inviare l'avis a CPAM e datore;
#   se il medico l'ha trasmesso online resta il volet 3 al datore entro 48 ore; dal 01/07/2025 cartaceo solo sul cerfa sicuro
# Caldaia: service-public.gouv.fr F20760 (verificato il 19/05/2025): entretien ogni anno a cura del locataire (salvo bail diverso),
#   tecnico qualificato a sua scelta, caldaie 4-400 kW gas/fioul/legna/carbone, attestazione entro 15 giorni, da tenere 2 anni;
#   caldaia collettiva: proprietario o syndic
# Soldes: service-public.gouv.fr actualité A15407 (aggiornata il 16/12/2026): mercoledì 6/1/2027 ore 8 - martedì 2/2/2027, 4 settimane;
#   Meurthe-et-Moselle, Meuse, Moselle, Vosges dal 2/1/2027; online stesse date
# Festivi: service-public.gouv.fr F2405 (verificato l'01/01/2026) e actualité A19019 (aggiornata il 21/09/2026):
#   festivi 2027; 26 dicembre festivo solo in Alsazia-Mosella; solo il 1° maggio chômé per tutti; il ponte lo decide il datore
PAL=[('#f5f9ff','#1769ef'),('#fff6ec','#9a4a0c'),('#f2faf6','#0f7a52'),('#f6f3ff','#5b3cc4'),('#fff5f4','#b3261c'),('#fffaeb','#8a5a00')]
N='#0e2b60'; G='#ffd84d'
def fonetico(name, n, tema, hook_bg, words, question):
    sc=[dict(d=2.4, bg=hook_bg, fg='#fff', milo='welcome', anim='shake', sfx=[(0,'whoosh')],
       html=f'<span class="k" style="color:{G}">Il francese fonetico · puntata {n}</span><div class="mid">{tema}</div><div class="p" data-at="1.0" style="color:#eef">Pronuncia approssimativa garantita.</div>')]
    for i,(fr,wrong,right,joke) in enumerate(words):
        bg,acc=PAL[i%6]
        sc.append(dict(d=3.1, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.95,'buzz'),(1.4,'boing'),(1.45,'ding')],
          html=f'<span class="k" style="color:{acc}">Parola n. {i+1}</span><div class="mid pop" data-at="0.05" lang="fr">{fr}</div>'
               f'<div class="p" data-at="0.5">Non si legge <span class="strike" data-s="0.9">«{wrong}»</span></div>'
               f'<div class="big pop" data-at="1.4" style="color:{acc};line-height:1.18;font-size:{130 if len(right)<8 else 100}px">«{right}»</div>'
               f'<div class="p" data-at="1.9" style="opacity:.85">{joke}</div>'))
    sc.append(endcard(question))
    return build(name, sc, series='Il francese fonetico')
def regola(n, tit, txt, nota, bg, acc, k='Regola n.'):
    return dict(d=3.2, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.9,'ding')],
      html=f'<span class="k" style="color:{acc}">{k} {n}</span><div class="big pop" data-at="0.05" style="color:{acc};font-size:96px;line-height:1.1">{tit}</div>'
           f'<div class="mid pop" data-at="0.7" style="font-size:56px;line-height:1.25">{txt}</div>'
           f'<div class="p" data-at="1.4" style="opacity:.85">{nota}</div>')
R={
 'chat-arret-maladie': ('Chat dalla Francia', [
   chat('Mamma ❤️','👩',[
     (0.8,'in','Come stai? Hai ancora la febbre? 🤒',''),
     (2.8,'out','38,5. Il medico mi ha dato tre giorni di arrêt',''),
     (5.0,'in','Bene, allora riposa e non pensare a niente',''),
     (7.0,'out','Prima devo mandarlo. Ho 48 ore',''),
     (8.8,'in','48 ore?! Con la febbre?',''),
     (10.2,'out','Se il medico l\'ha mandato online, a me resta solo il foglio per il datore',''),
     (12.8,'in','Allora mandalo e poi brodino. Subito 🍲','')],15.0),
   punch('Il consiglio di Milo','Arrêt de travail: 48 ore per inviarlo alla CPAM e al datore di lavoro.','Se il medico lo trasmette online, tu mandi solo il volet 3 al datore. Fonte: ameli.fr', milo='documents'),
   endcard('Da te chi porta il brodino quando stai male?')]),
 'chat-caldaia': ('Chat dalla Francia', [
   chat('Marco 🏠','🧑',[
     (0.8,'in','Il proprietario mi chiede l\'attestation d\'entretien della caldaia 😳',''),
     (3.2,'out','E tu l\'hai fatta?',''),
     (4.4,'in','Pensavo toccasse a lui! La caldaia è sua',''),
     (6.4,'out','No: se la caldaia è solo tua, l\'entretien annuale tocca all\'inquilino',''),
     (9.0,'in','Ogni anno?!',''),
     (10.2,'out','Ogni anno. Da un tecnico qualificato, lo scegli tu',''),
     (12.2,'in','Quindi la caldaia è sua ma la manutenzione è mia. Bello 🙃','')],14.4),
   punch('Il consiglio di Milo','Caldaia individuale in affitto: l\'entretien si fa ogni anno, salvo diversa clausola nel contratto.','Tieni l\'attestazione almeno 2 anni. Caldaia collettiva? Tocca al proprietario. Fonte: service-public.fr', milo='budget', bg='#9a4a0c'),
   endcard('Tu l\'hai già fatta quest\'anno?')]),
 'soldes-2027': ('Milo in 15 secondi', [
   dict(d=2.6, bg='#b3261c', fg='#fff', milo='budget', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">Soldes d\'hiver 2027</span><div class="mid">In Francia i saldi hanno una data per legge</div><div class="p" data-at="1.0" style="color:#fee">3 cose da sapere, in 15 secondi.</div>'),
   regola(1,'6 gennaio','Partono mercoledì 6 gennaio, alle 8 del mattino.','Sì, il giorno della Befana.','#fff5f4','#b3261c'),
   regola(2,'4 settimane','Finiscono martedì 2 febbraio.','Online le stesse date dei negozi.','#f5f9ff','#1769ef'),
   regola(3,'Eccezioni','Meurthe-et-Moselle, Meuse, Moselle e Vosges partono prima.','Sabato 2 gennaio.','#f2faf6','#0f7a52'),
   punch('Il consiglio di Milo','Salvalo: il 6 gennaio si lavora, i saldi aprono lo stesso.','Fonte: service-public.fr', milo='budget', bg='#b3261c'),
   endcard('Tu cosa aspetti dai saldi?')]),
 'chat-santo-stefano': ('Chat dalla Francia', [
   chat('Zia Rosa 🎄','👵',[
     (0.8,'in','Il 26 pranzo da me per Santo Stefano! Porti il dolce? 🍰',''),
     (3.0,'out','Zia, il 26 lavoro',''),
     (4.4,'in','Come lavori? A Santo Stefano?!',''),
     (6.0,'out','In Francia il 26 dicembre non è festivo',''),
     (8.0,'in','Ma in nessun posto?',''),
     (9.2,'out','Solo in Alsazia e in Mosella',''),
     (10.8,'in','Allora trasferisciti in Alsazia. Il dolce lo tengo da parte 😤','')],13.0),
   punch('Il consiglio di Milo','In Francia il 26 dicembre è un giorno normale, tranne in Alsazia-Mosella.','E tra i festivi, solo il 1° maggio è non lavorato per tutti. Fonte: service-public.fr', milo='welcome', bg='#5b3cc4'),
   endcard('Tu il 26 lavori?')]),
 'festivi-2027': ('Milo in 15 secondi', [
   dict(d=2.6, bg='#0e2b60', fg='#fff', milo='laptop', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">I festivi del 2027 in Francia</span><div class="mid">Quattro cadono nel weekend 😩</div><div class="p" data-at="1.0" style="color:#eef">Ecco cosa resta, in 15 secondi.</div>'),
   regola(1,'Nel weekend','1° e 8 maggio, 25 dicembre di sabato.','Ferragosto di domenica.','#fff5f4','#b3261c','Brutta notizia n.'),
   regola(2,'Weekend lunghi','Venerdì 1° gennaio, lunedì 29 marzo e lunedì 1° novembre.','Se il tuo contratto li prevede non lavorati.','#f2faf6','#0f7a52','Buona notizia n.'),
   regola(3,'Giovedì','6 maggio (Ascensione) e 11 novembre.','Il ponte del venerdì lo decide il datore di lavoro.','#f5f9ff','#1769ef','Buona notizia n.'),
   punch('Il consiglio di Milo','Salvalo e segna le date prima di chiedere le ferie.','Solo il 1° maggio è non lavorato per tutti. Fonte: service-public.fr', milo='documents'),
   endcard('Tu quale ponte hai già puntato?')]),
}
F={'fonetico-medico': (8,'Dal medico','#0f7a52',[
   ('Médecin','mé-de-cìn','MEDSÈN','La E in mezzo sparisce. Come la voglia di uscire con la febbre.'),
   ('Ordonnance','or-don-nàn-ce','ORDONÀNS','La ricetta. Senza, in farmacia non vai lontano.'),
   ('Pharmacie','far-mà-cie','FARMASÌ','L\'accento va in fondo. Sempre.'),
   ('Rhume','rù-me','RÜM','Il raffreddore. Bocca a cuoricino, naso chiuso.'),
   ('Mal de gorge','mal de gòr-ge','MAL DE GORJ','Il mal di gola. La G finale è morbida.'),
   ('Arrêt de travail','ar-rèt de tra-vàil','ARÈ DE TRAVÀI','Il certificato di malattia. La T resta a casa.')],
   'Qual è la parola del medico che ti esce peggio?')}
for k in (sys.argv[1:] or list(R)+list(F)):
    if k in R: ser,sc=R[k]; out,T=build(k,sc,series=ser)
    else: n,tema,bg,w,q=F[k]; out,T=fonetico(k,n,tema,bg,w,q)
    print(k,round(T,1),out)
