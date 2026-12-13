# Construit plan.json : plans (avec horaires calés sur la voix) + sous-titres.
import json, os, subprocess
A = lambda k: os.path.exists(f'a/{k}')
GOLD, R, G, O = '#d9b36a', '#ff3b3b', '#F5C542', '#ff6a1a'
CR = {'ferruccio': 'Ferruccio Lamborghini · domaine public', 'enzo': 'Enzo Ferrari · R. W. Schlegelmilch',
      'av_light': 'Aventador, Londres · Ben · CC BY-SA 2.0', 'urus_perf': 'Urus Performante · Alexander-93 · CC BY-SA 4.0',
      'countach': 'Countach · Calreyn88 · CC BY-SA 4.0', 'miura': 'Miura · Alexander Migl · CC BY-SA 4.0',
      'santagata': "Sant'Agata · Fabrizio Pivari · CC BY-SA 4.0", 'tracteur': 'tracteurs Lamborghini · CC BY-SA',
      'urus': 'Urus · Alexander-93 · CC BY-SA 4.0', 'calreyn': 'Calreyn88 · CC BY-SA 4.0'}

def alt(k, shot, fb):  # plan avec image si elle est là, sinon plan de secours
    return shot if A(k) else fb

P = {
0: [(3, dict(type='photocut', src='av_light.jpg', cut='av_light.png', pos='center 70%', text='TRACTEURS', top=385, size=300, cr=CR['av_light'])),
    (2, dict(type='photo', src='tracteur.jpg', cap='Un fabricant de tracteurs…', capl='Italie', cr=CR['tracteur'])),
    (2, dict(type='still', src='lb4.png')),
    (2, dict(type='still', src='lb8.png')),
    (2, dict(type='kin', src='av_light.jpg', l='LE J · MOTORS', t='LAMBORGHINI', s="l'histoire vraie", size=210))],
1: [(2, dict(type='kin', l='Renazzo · Italie', t='28 avril 1916', s='naissance de Ferruccio Lamborghini', size=150)),
    (3, dict(type='still', src='lb2.png'))],
2: [(2, dict(type='map', l='1939 – 1945', t="Mécanicien<br>de l'armée de l'air", pts=[['Italie', 760, 330, '#fff'], ['Rhodes', 1330, 700, O]], links=[[0, 1, O]])),
    (2, dict(type='photo', src='ferruccio.jpg', pos='62% 30%', z0=1.5, z1=1.7, o='62% 30%', f='grayscale(1) contrast(1.2) brightness(.7)', cap='Réparer n\'importe quoi, avec n\'importe quoi.', capl='la débrouille', cr=CR['ferruccio']))],
3: [(2, dict(type='still', src='lb3.png')),
    (2, dict(type='kin', l='1948', t='Lamborghini<br>Trattori', s='des surplus militaires… transformés en tracteurs', size=150, src='tracteur.jpg')),
    (2, dict(type='photo', src='tracteur.jpg', z0=1.15, z1=1.3, dx=-60, cap='Solides. Pas chers. Vendus par milliers.', capl='le succès', cr=CR['tracteur'])),
    (2, dict(type='cards', l='fin des années 50', t='Il diversifie', items=[['tracteurs', 'Lamborghini Trattori', 'depuis 1948'], ['chauffage', 'chaudières', 'fin des années 50'], ['froid', 'climatiseurs', 'fin des années 50']])),
    (2, dict(type='kin', l='des hélicoptères ?', t='REFUSÉ.', s="l'État italien lui dit non", size=260, c=R))],
4: [(2, dict(type='kin', l='années 50', t='Maserati · Jaguar<br>Ferrari', s='sa collection de voitures de sport', size=130)),
    (2, dict(type='photo', src='enzo.jpg', pos='center 25%', f='grayscale(1) contrast(1.2) brightness(.7)', cap='Mais sa Ferrari casse.', capl='l\'embrayage', cr=CR['enzo'])),
    (3, dict(type='cards', l='la même pièce', t="L'embrayage", items=[['tracteur Lamborghini', '1 ×', 'prix normal'], ['Ferrari', '10 ×', 'plus cher']])),
    (1, dict(type='kin', l='sa solution', t='Une pièce<br>de tracteur.', s='et ça marche', size=150, c=G))],
5: [(2, dict(type='still', src='lb4.png')),
    (3, dict(type='kin', l='la réponse d\'Enzo Ferrari, selon la légende', t='« Toi, tu sais<br>conduire des tracteurs. »', size=110, src='enzo.jpg', f='grayscale(1) blur(10px) brightness(.3)')),
    (2, dict(type='kin', l='son nouvel objectif', t='Faire mieux<br>que Ferrari.', size=170, c=G))],
6: [(2, dict(type='map', l='1963', t='Automobili<br>Lamborghini', pts=[["Sant'Agata Bolognese", 1040, 430, G], ['Maranello · Ferrari', 760, 560, R]], links=[[1, 0, '#fff']])),
    (2, dict(type='photo', src='santagata.jpg', cap="Sant'Agata Bolognese", capl='l\'usine', cr=CR['santagata'])),
    (2, dict(type='cards', l='l\'équipe', t='Les meilleurs', items=[['moteur', 'V12', 'Giotto Bizzarrini, ex-Ferrari'], ['ingénieurs', '< 30 ans', 'une équipe de jeunes']])),
    (2, dict(type='kin', l='né un 28 avril', t='TAUREAU', s='face au cheval cabré de Ferrari', size=260, c=G))],
7: [(3, dict(type='kin', l='octobre 1963 · salon de Turin', t='350 GTV', s='le premier prototype', size=260, c=G)),
    (2, dict(type='kin', l='le secret', t='Capot fermé.<br>Pas de moteur.', size=150)),
    (3, alt('m350gt.jpg', dict(type='photo', src='m350gt.jpg', cap='350 GT', capd=1, capl='1964 · première Lamborghini de série', cr='350 GT · Mr.choppers · CC BY-SA 3.0'),
                 dict(type='count', l='1964 · 350 GT', v=120, s='exemplaires seulement', size=300))),
    (1, dict(type='kin', t='Il faut frapper<br>plus fort.', size=150))],
8: [(3, dict(type='cards', l='le soir, en secret', t="L'idée de trois jeunes", items=[['ingénieur', 'Gian Paolo Dallara', ''], ['ingénieur', 'Paolo Stanzani', ''], ['pilote d\'essai', 'Bob Wallace', 'Nouvelle-Zélande']])),
    (2, dict(type='photo', src='bertone.jpg', f='grayscale(.4) contrast(1.1) brightness(.75)', cap='Moteur au milieu. Comme une voiture de course.', capl='le projet', cr='archives · domaine public')),
    (2, dict(type='kin', l='Ferruccio', t='« Oui. »', s='la meilleure publicité du monde', size=220, c=G))],
9: [(2, dict(type='kin', l='mars 1966', t='Salon de Genève', size=150, src='miura.jpg')),
    (3, dict(type='still', src='lb5.png')),
    (2, alt('miura_fl.jpg', dict(type='photo', src='miura_fl.jpg', cap='Marcello Gandini · Bertone', capl='le design', cr='Miura P400 S · Mr.choppers · CC BY-SA 3.0'),
                 dict(type='photo', src='miura.jpg', cap='Marcello Gandini · Bertone', capl='le design', cr=CR['miura']))),
    (2, dict(type='stage', cut='miura_cut.png', text='V12', top=60, size=480, c=O, css='left:330px;top:430px;width:1300px', cap='moteur central arrière', capl='comme en course')),
    (2, dict(type='kin', l='monté en travers', t='Comme<br>une Mini.', s='une astuce de petite voiture anglaise', size=170, c=O)),
    (3, dict(type='kin', l='Grand Prix de Monaco', t='Tout le monde<br>regarde le taureau.', size=130, src='miura.jpg')),
    (2, dict(type='kin', l="aujourd'hui", t='LA PREMIÈRE<br>SUPERCAR', size=180, c=G, src='miura.jpg')),
    (3, dict(type='cards', l='des noms de taureaux', t='Chaque nom a une histoire', items=[['', 'Murciélago', ''], ['', 'Gallardo', ''], ['', 'Aventador', ''], ['', 'Huracán', ''], ['', 'Urus', '']]))],
10: [(3, dict(type='kin', l='1968', t='ESPADA', s='4 places · plus de 1 200 exemplaires', size=260, c=G)),
     (2, dict(type='photo', src='santagata.jpg', z0=1.2, z1=1.3, cap='Un vrai constructeur.', capl="Sant'Agata", cr=CR['santagata'])),
     (2, dict(type='kin', l='1970', t='URRACO', s='un V8 face aux Porsche et aux petites Ferrari', size=260, c=O))],
11: [(2, dict(type='still', src='lb6.png')),
     (2, dict(type='photo', src='countach.jpg', cap='Des portes qui s\'ouvrent vers le ciel.', capl='Countach', cr=CR['countach'])),
     (2, dict(type='kin', l='expression du Piémont', t='« Countach ! »', s='quand on voit quelque chose d\'incroyable', size=190, c=G)),
     (2, dict(type='kin', l="l'aileron", t='Inutile.<br>Indispensable.', s='il la ralentit… mais tout le monde le veut', size=150)),
     (2, dict(type='stage', cut='countach_cut.png', text='1974 – 1990', top=110, size=260, c='#ffc531', bg='#3a2a00', css='left:420px;top:420px;width:1150px', cap='le poster de toute une génération', capl='16 ans')),
     (2, dict(type='kin', l='en commentaire', t='Et toi,<br>ton poster ?', size=170, c=G, src='countach.jpg'))],
12: [(2, dict(type='kin', l='début des années 70', t='Bolivie', s='une énorme commande de tracteurs annulée', size=220, c=R)),
     (2, dict(type='kin', l='1973', t='CHOC PÉTROLIER', s="plus personne ne veut de V12", size=170, c=O)),
     (2, dict(type='photo', src='ferruccio.jpg', pos='62% 30%', z0=1.3, z1=1.45, o='62% 30%', f='grayscale(1) contrast(1.2) brightness(.55)', cap='1974 : il quitte la marque qui porte son nom.', capl='la fin', cr=CR['ferruccio'])),
     (2, dict(type='kin', l='au bord d\'un lac', t='Il fait du vin.', s='Il ne reviendra jamais.', size=170))],
13: [(2, dict(type='still', src='lb7.png')),
     (4, dict(type='timeline', l='de main en main', items=[['1978', 'faillite'], ['1980', 'deux frères français'], ['1987', 'Chrysler'], ['1994', 'Indonésie'], ['1998', 'Audi']])),
     (2, alt('diablo.jpg', dict(type='photo', src='diablo.jpg', cap='Diablo', capd=1, capl='plus de 320 km/h', cr=CR['calreyn']),
                  dict(type='count', l='Diablo · 1990', v=320, suf=' km/h', s='la première Lamborghini à dépasser ce cap', size=260))),
     (2, dict(type='kin', l='Diablo', t='« le diable »', s='un taureau du XIXe siècle · dessin : Marcello Gandini', size=190, c=R)),
     (2, alt('lm002.jpg', dict(type='photo', src='lm002.jpg', cap='LM002 · « Rambo Lambo »', capd=1, capl='environ 300 exemplaires', cr='LM002 · MrWalkr · CC BY-SA 4.0'),
                  dict(type='kin', l='LM002', t='« Rambo Lambo »', s='un tout-terrain avec le V12 de la Countach', size=170))),
     (2, dict(type='kin', l='20 février 1993', t='Ferruccio s\'éteint.', s='à 76 ans', size=150, src='ferruccio.jpg', f='grayscale(1) blur(8px) brightness(.3)'))],
14: [(2, dict(type='kin', l='1998', t='AUDI', s='groupe Volkswagen', size=300)),
     (2, alt('murcielago.jpg', dict(type='photo', src='murcielago.jpg', cap='Murciélago', capd=1, capl='2001 · ère Audi', cr=CR['calreyn']),
                  dict(type='kin', l='2001', t='Murciélago', s='la première Lamborghini de l\'ère Audi', size=180))),
     (2, alt('gallardo.jpg', dict(type='photo', src='gallardo.jpg', cap='Gallardo', capd=1, capl='plus de 14 000 exemplaires', cr=CR['calreyn']),
                  dict(type='count', l='2003 · Gallardo', v=14000, suf='+', s='exemplaires', size=260))),
     (2, dict(type='still', src='lb9.png')),
     (2, dict(type='count', l='Aventador · 2011', v=700, suf=' ch', s='0 à 100 km/h en moins de 3 secondes', size=280, c=O, src='av_light.jpg')),
     (2, dict(type='count', l='Veneno · 2013 · les 50 ans', v=3, s="exemplaires clients · 3 millions d'euros chacun", size=320, c=G)),
     (2, dict(type='kin', l='2014', t='HURACÁN', s='V10 · une des Lamborghini les plus vendues', size=240, c=O)),
     (3, dict(type='map', l='2020 · police italienne', t='Un rein<br>pour une greffe', pts=[['Padoue', 1300, 260, '#fff'], ['Rome', 1180, 640, G]], links=[[0, 1, G]], s='près de 500 km en à peine 2 heures'))],
15: [(2, dict(type='stage', cut='urus_perf.png', text='URUS', top=110, size=380, css='left:420px;top:360px;width:1280px', cap='le SUV qui a fait crier les puristes', capl='2018', cr=CR['urus_perf'])),
     (2, dict(type='still', src='lb8.png')),
     (2, dict(type='count', l="chiffre d'affaires 2023", v=2.66, dec=2, suf=' Md€', s="milliards d'euros", size=260, c=G)),
     (2, alt('revuelto.jpg', dict(type='photo', src='revuelto.jpg', cap='Revuelto', capd=1, capl='V12 hybride · 1 015 ch', cr=CR['calreyn']),
                  dict(type='count', l='Revuelto · 2023', v=1015, suf=' ch', s='V12 hybride', size=280, c=O))),
     (2, dict(type='count', l='2024 · nouveau record', v=10600, suf='+', s='voitures livrées', size=260, c=G)),
     (2, dict(type='count', l='Temerario · 2024', v=10000, s='tours par minute · V8 hybride de plus de 900 ch', size=260, c=O))],
16: [(2, dict(type='photo', src='ferruccio.jpg', f='grayscale(1) contrast(1.2) brightness(.6)', cap='Un fils de paysans.', capl='la leçon', cr=CR['ferruccio'])),
     (2, dict(type='photocut', src='av_light.jpg', cut='av_light.png', pos='center 70%', text='SON NOM EST RESTÉ', top=400, size=150, cr=CR['av_light'])),
     (2, dict(type='kin', l='Lamborghini vs Ferrari', t='Pas mal,<br>pour un fabricant<br>de tracteurs.', size=130, c=G, src='av_light.jpg'))],
17: [(2, dict(type='kin', l='et toi ?', t='Tu aimes<br>les voitures ?', size=170, src='av_light.jpg')),
     (3, dict(type='still', src='lb10.png')),
     (3, dict(type='cards', l='J-TRACK', t="L'appli des passionnés d'auto", items=[['', 'ton crew', ''], ['', 'ton garage', ''], ['', 'convois & rassos', ''], ['', 'carte en direct', '']], src='urus_perf.jpg')),
     (2, dict(type='kin', l='bientôt disponible', t='App Store<br>&amp; Google Play', s='abonne-toi pour être prévenu', size=150, src='av_light.jpg')),
     (2, dict(type='kin', l='en commentaire', t='Ta Lambo<br>de rêve ?', size=190, c=G, src='av_light.jpg'))],
}

def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
PAUSE = 0.45
shots, audio, t = [], [], 0.6  # 0,6 s de noir/musique avant la voix
for i in sorted(P):
    d = dur(f'voix/p{i:02d}.mp3'); audio.append((i, t)); seg = d + PAUSE
    tot = sum(w for w, _ in P[i]); t0 = t
    for w, s in P[i]:
        s = dict(s); s['t0'] = round(t0, 3); t0 += seg * w / tot; s['t1'] = round(t0, 3); shots.append(s)
    t += seg
shots[0]['t0'] = 0
subs = json.load(open('subs.json')) if os.path.exists('subs.json') else []
json.dump({'shots': shots, 'subs': subs, 'audio': audio, 'total': round(t + 1.5, 2)}, open('plan.json', 'w'), ensure_ascii=False)
print(len(shots), 'plans', round(t, 1), 's')
