import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reel2 import build, endcard
from chat import chat, punch
# Fonti lette il 27/11/2026:
# jours fériés: service-public.gouv.fr F2405 (verificato il 01/01/2026) e A18558 (agg. 22/04/2026):
#   11 festivi nazionali, l'8 e il 26 dicembre non lo sono; in Alsazia-Mosella anche il 26 dicembre e il Venerdì santo
# trêve hivernale: service-public.gouv.fr A14632 (02/10/2026) e F34736 (verificato il 01/11/2026):
#   dal 1/11/2026 al 31/3/2027, niente sfratti né distacchi di luce e gas; i debiti restano; non vale per gli occupanti abusivi
# equipaggiamento invernale: service-public.gouv.fr A14389 (20/10/2026): dal 1/11/2026 al 31/3/2027,
#   comuni di montagna fissati dai prefetti in 34 dipartimenti, cartelli all'ingresso; 4 pneumatici 3PMSF o catene/calze
N='#0e2b60'; G='#ffd84d'
def regola(n, tit, txt, nota, bg, acc):
    return dict(d=3.2, bg=bg, fg=N, sfx=[(0.05,'pop'),(0.9,'ding')],
      html=f'<span class="k" style="color:{acc}">Regola n. {n}</span><div class="big pop" data-at="0.05" style="color:{acc};font-size:104px;line-height:1.1">{tit}</div>'
           f'<div class="mid pop" data-at="0.7" style="font-size:58px;line-height:1.25">{txt}</div>'
           f'<div class="p" data-at="1.4" style="opacity:.85">{nota}</div>')
R={
 'chat-ponte-immacolata': ('Chat dalla Francia', [
   chat('Mamma ❤️','👩',[
     (0.8,'in','Allora l\'8 dicembre fai il ponte e vieni giù?',''),
     (3.0,'out','Mamma, qui l\'8 dicembre è un giorno normale',''),
     (4.8,'in','Come normale?! È l\'Immacolata!',''),
     (6.4,'out','In Francia non è festivo. Si lavora 😅',''),
     (8.0,'in','Va be\', allora ci vediamo a Santo Stefano',''),
     (9.8,'out','Anche il 26 qui si lavora…',''),
     (11.4,'in','Ma che Paese è? 😱',''),
     (12.8,'out','Tranne in Alsazia e Mosella 🙃','')],14.6),
   punch('Il consiglio di Milo','In Francia l\'8 e il 26 dicembre non sono festivi. Il 25 sì.','In Alsazia e Mosella il 26 è festivo. Fonte: service-public.fr', milo='documents'),
   endcard('Quale festa italiana ti manca di più?')]),
 'treve-hivernale': ('Milo in 15 secondi', [
   dict(d=2.6, bg='#0f7a52', fg='#fff', milo='documents', anim='shake', sfx=[(0,'whoosh')],
        html=f'<span class="k" style="color:{G}">Sei in affitto?</span><div class="mid">Trêve hivernale: dal 1° novembre al 31 marzo</div><div class="p" data-at="1.0" style="color:#e6fff3">Cosa cambia per te, in 15 secondi.</div>'),
   regola(1,'Niente sfratti','Il proprietario non può farti uscire di casa.','Neanche con una decisione del giudice.','#f2faf6','#0f7a52'),
   regola(2,'Niente distacchi','Luce e gas non si tagliano per bollette non pagate.','Vale per tutto il periodo.','#f5f9ff','#1769ef'),
   regola(3,'Ma i debiti restano','L\'affitto non pagato resta da pagare.','Dopo il 31 marzo la procedura può riprendere.','#fff5f4','#b3261c'),
   punch('Il consiglio di Milo','Non vale per chi occupa una casa abusivamente.','Fonte: service-public.fr · La guida sulla casa su ciaomilo.it', milo='laptop'),
   endcard('Tu la conoscevi la trêve hivernale?')]),
 'chat-gomme-neve': ('Chat dalla Francia', [
   chat('Papà 👨','👨',[
     (0.8,'in','Per Natale venite giù in macchina?',''),
     (2.8,'out','Sì! Passiamo dalle Alpi 🏔️',''),
     (4.4,'in','Hai le gomme da neve?',''),
     (5.8,'out','Papà, abbiamo sempre fatto senza 😎',''),
     (7.6,'in','In Francia in montagna sono obbligatorie, l\'ho letto',''),
     (9.8,'out','…da quando?!',''),
     (11.0,'in','Ogni inverno, dal 1° novembre al 31 marzo. Fidati di tuo padre 🙃','')],13.2),
   punch('Il consiglio di Milo','Nei comuni di montagna col cartello: 4 gomme invernali 3PMSF oppure catene o calze da neve.','Dal 1° novembre al 31 marzo. Fonte: service-public.fr', milo='documents', bg='#1769ef'),
   endcard('Tu a Natale vai in Italia in macchina o in aereo?')]),
}
for k in (sys.argv[1:] or R):
    ser,sc=R[k]; out,T=build(k,sc,series=ser); print(k,round(T,1),out)
