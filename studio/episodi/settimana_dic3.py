import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
PAL=[('#f5f9ff','#1769ef'),('#fff6ec','#9a4a0c'),('#f2faf6','#0f7a52'),('#f6f3ff','#5b3cc4'),('#fff5f4','#b3261c'),('#fffaeb','#8a5a00')]
def episode(name, n, tema, hook_bg, words, question):
    sc=[dict(d=2.4, bg=hook_bg, fg='#fff', milo='welcome', anim='shake', sfx=[(0,'whoosh')],
       html=f'<span class="k" style="color:{G}">Il francese fonetico · puntata {n}</span><div class="mid">{tema}</div><div class="p" data-at="1.0" style="color:#eef">Pronuncia approssimativa garantita.</div>')]
    for i,(fr,wrong,right,joke) in enumerate(words):
        bg,acc=PAL[i%6]
        sc.append(dict(d=3.1, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.95,'buzz'),(1.4,'boing'),(1.45,'ding')],
          html=f'<span class="k" style="color:{acc}">Parola n. {i+1}</span><div class="mid pop" data-at="0.05" lang="fr">{fr}</div>'
               f'<div class="p" data-at="0.5">Non si legge <span class="strike" data-s="0.9">«{wrong}»</span></div>'
               f'<div class="big pop" data-at="1.4" style="color:{acc};line-height:1.18;font-size:{130 if len(right)<11 else 100}px">«{right}»</div>'
               f'<div class="p" data-at="1.9" style="opacity:.85">{joke}</div>'))
    sc.append(endcard(question))
    return build(name, sc, series='Milo in 15 secondi')
# Fonti lette l'11/12/2026:
# OTV: service-public.gouv.fr actualité A15031 (aggiornata il 13/07/2026): gratuita, tutto l'anno, online con FranceConnect
#   o al commissariat/brigade; zona polizia da 45 a 3 giorni prima, zona gendarmerie da 45 giorni alla vigilia
# Prime de Noël: caf.fr, Caf du Val-de-Marne «Prime de Noël 2026: tout savoir»: dal 15/12/2026 a chi ha RSA, ASS o AER a novembre,
#   nessuna démarche, persona sola senza figli con RSA 152,45 €
# Cambio indirizzo: service-public.gouv.fr F11199 (verificato l'11/06/2026): servizio online gratuito, avvisa Caf, impôts,
#   assurance maladie e retraite, France Travail, SIV (carte grise), alcuni fornitori di energia; non per nuovo indirizzo all'estero
#   né per rientro in Francia dall'estero
# Giorni festivi: service-public.gouv.fr F2405 (verificato l'01/01/2026): 6 gennaio non festivo; solo il 1° maggio è chômé per tutti
N='#0e2b60'; G='#ffd84d'
def regola(n, tit, txt, nota, bg, acc):
    return dict(d=3.2, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.9,'ding')],
      html=f'<span class="k" style="color:{acc}">Regola n. {n}</span><div class="big pop" data-at="0.05" style="color:{acc};font-size:96px;line-height:1.1">{tit}</div>'
           f'<div class="mid pop" data-at="0.7" style="font-size:56px;line-height:1.25">{txt}</div>'
           f'<div class="p" data-at="1.4" style="opacity:.85">{nota}</div>')
R={
 'chat-tranquillita-vacanze': ('Chat dalla Francia', [
   chat('Papà 👨','👨',[
     (0.8,'in','Allora parti il 19? E la casa chi la guarda per due settimane? 🏠',''),
     (3.2,'out','Nessuno, papà. Chiudo a chiave e via',''),
     (5.0,'in','Chiudo a chiave e via?! 😱',''),
     (6.6,'out','Tranquillo, mi iscrivo all\'Opération tranquillité vacances',''),
     (8.8,'in','La che?',''),
     (9.8,'out','La polizia o la gendarmerie passa a controllare casa mentre non ci sono. Gratis',''),
     (12.4,'in','Gratis?! Chiedi se passano anche da me 😅','')],14.6),
   punch('Il consiglio di Milo','Opération tranquillité vacances: gratuita, tutto l\'anno. Online o al commissariat.','Zona polizia: almeno 3 giorni prima. Zona gendarmerie: fino alla vigilia. Fonte: service-public.fr', milo='documents'),
   endcard('Tu a chi lasci le chiavi quando parti?')]),
 'chat-prime-noel': ('Chat dalla Francia', [
   chat('Giulia 🎄','👩',[
     (0.8,'in','Mi è arrivato un bonifico dalla CAF che non aspettavo 😳',''),
     (3.0,'out','Di quanto?',''),
     (4.2,'in','152,45 €. È un errore? Devo restituirlo?',''),
     (6.4,'out','Prendi l\'RSA, giusto? È la prime de Noël!',''),
     (8.4,'in','Ma io non l\'ho chiesta',''),
     (9.8,'out','Non si chiede: arriva da sola 🎁',''),
     (11.4,'in','La CAF che fa i regali. Mi siedo un attimo 🙃','')],13.6),
   punch('Il consiglio di Milo','La prime de Noël arriva da sola, senza domanda, dal 15 dicembre.','A chi ha RSA, ASS o AER a novembre. Persona sola senza figli: 152,45 €. Fonte: caf.fr', milo='budget', bg='#0f7a52'),
   endcard('Tu lo sapevi che esisteva?')]),
 'cambio-indirizzo': ('Milo in 15 secondi', [
   dict(d=2.6, bg='#1769ef', fg='#fff', milo='laptop', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">Cambi casa in Francia?</span><div class="mid">Un solo modulo avvisa quasi tutti</div><div class="p" data-at="1.0" style="color:#eef">3 cose da sapere, in 15 secondi.</div>'),
   regola(1,'Un modulo','Online e gratis, su service-public.fr.','Tieni pronti i tuoi numeri: CAF, impôts, ameli.','#f5f9ff','#1769ef'),
   regola(2,'Chi avvisa','CAF, impôts, assurance maladie, France Travail, carte grise.','E alcuni fornitori di energia.','#f2faf6','#0f7a52'),
   regola(3,'Cosa non fa','Non vale per un nuovo indirizzo all\'estero.','Né per chi rientra in Francia dall\'estero.','#fff5f4','#b3261c'),
   punch('Il consiglio di Milo','Banca, assicurazione casa, telefono: quelli li avvisi tu.','Fonte: service-public.fr · Salvalo per il prossimo trasloco', milo='documents'),
   endcard('Quante volte hai già cambiato casa in Francia?')]),
 'chat-befana': ('Chat dalla Francia', [
   chat('Nonno 👴','👴',[
     (0.8,'in','Il 6 gennaio vieni a pranzo? C\'è la Befana! 🧹',''),
     (3.0,'out','Nonno, il 6 lavoro',''),
     (4.4,'in','Come lavori? È festa!',''),
     (5.8,'out','In Italia sì. In Francia l\'Epifania non è un giorno festivo',''),
     (8.4,'in','E la calza?',''),
     (9.4,'out','Qui c\'è la galette des rois 👑',''),
     (11.0,'in','Allora la calza te la spedisco. Con il carbone 🙃','')],13.2),
   punch('Il consiglio di Milo','In Francia il 6 gennaio è un giorno normale: l\'Epifania non è festiva.','E tra i festivi, solo il 1° maggio è non lavorato per tutti. Fonte: service-public.fr', milo='welcome', bg='#5b3cc4'),
   endcard('Da te la Befana arriva lo stesso?')]),
}
F={'fonetico-capodanno': (7,'Capodanno','#5b3cc4',[
   ('Bonne année','bon-ne an-nè-e','BONANÈ','Si dice fino a fine gennaio. Sul serio.'),
   ('Meilleurs vœux','meil-lèurs vò-eux','MEIÖR VÖ','Due Ö di fila. Bocca a cuoricino, due volte.'),
   ('Jour de l\'An','giùr de lan','SCIUR DE LAN','Il 1° gennaio. La N quasi non si sente.'),
   ('Minuit','mi-nù-it','MINUÌ','Mezzanotte. La T resta a dormire.'),
   ('Feu d\'artifice','fèu dar-ti-fì-ce','FÖ DARTIFÌS','I fuochi. Ancora una Ö, abituati.'),
   ('Galette des rois','ga-lèt-te des ròis','GALÈT DE RUÀ','La torta dei re. «Rois» si legge RUÀ.')],
   'Qual è l\'augurio che ti esce peggio?')}
for k in (sys.argv[1:] or list(R)+list(F)):
    if k in R: ser,sc=R[k]; out,T=build(k,sc,series=ser)
    else: n,tema,bg,w,q=F[k]; out,T=episode(k,n,tema,bg,w,q)
    print(k,round(T,1),out)
