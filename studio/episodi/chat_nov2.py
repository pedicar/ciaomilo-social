import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
# Fonti: numeri d'urgenza da solidarites.gouv.fr «Tous les contacts utiles» (agg. 26/08/2026);
# diritto al conto da service-public.gouv.fr F2417 (verificato il 19/10/2026). Letti il 13/11/2026.
R={
 'chat-numeri': ('Chat dalla Francia', [
   chat('Mamma ❤️','👩',[
     (0.8,'in','Amore, ma lì se succede qualcosa chiami il 118?',''),
     (3.0,'out','No mamma, qui è diverso',''),
     (4.4,'in','E allora chi chiami? 😱',''),
     (5.8,'out','Il 15 per le emergenze mediche, il 17 la polizia, il 18 i pompieri',''),
     (8.6,'in','Tre numeri?! E se li confondo?',''),
     (10.2,'out','C\'è il 112: vale in tutta l\'Unione europea 😅',''),
     (12.2,'in','Scrivimeli. Li attacco sul frigo.','')],14.0),
   punch('Il consiglio di Milo','15 medico · 17 polizia · 18 pompieri · 112 in tutta l\'UE','114: per le persone sorde o con problemi di udito.', milo='documents'),
   endcard('Tu li sapevi tutti e quattro?')]),
 'chat-banca': ('Chat dalla Francia', [
   chat('Banca · Agenzia 🏦','🏦',[
     (0.8,'out','Bonjour! Vorrei aprire un conto',''),
     (2.4,'in','Bien sûr ! Votre conseiller vous rappellera.','(Certo! Il suo consulente la richiamerà.)'),
     (4.8,'sep','Una settimana dopo…',''),
     (5.8,'out','Mi richiamate?',''),
     (7.0,'in','Votre conseiller est en congés.','(Il suo consulente è in ferie.)'),
     (9.2,'sep','Due settimane dopo…',''),
     (10.2,'out','E adesso?',''),
     (11.4,'in','Il faut prendre rendez-vous 😊','(Bisogna prendere appuntamento.)'),
     (13.4,'out','…per prendere appuntamento? 🙃','')],15.0, status='online'),
   punch('Il consiglio di Milo','La banca ti dice no? Hai diritto a un conto.','Domenica te lo spiego in «Milo risponde».', milo='budget'),
   endcard('Quanto ci hai messo ad aprire il conto?')]),
}
for k in (sys.argv[1:] or R):
    ser,sc=R[k]; out,T=build(k,sc,series=ser); print(k,round(T,1),out)
