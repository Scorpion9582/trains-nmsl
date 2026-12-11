# Trains NMSL : documentation technique

Ce document décrit le fonctionnement interne de l'application Trains NMSL : la page web commune et l'enveloppe Android. Pour compiler et installer, voir `README.md`.

## 1. Vue d'ensemble

| Élément | Rôle |
|---|---|
| `app/src/main/assets/www/index.html` | L'application complète : HTML, CSS et JavaScript dans un seul fichier, sans bibliothèque externe (seules les polices Google Fonts sont chargées si le réseau est disponible). |
| Version Claude | La même page, publiée comme artefact Claude. Elle stocke ses données dans la base de l'artefact. |
| Version Android | Une WebView qui affiche la page depuis les assets et lui fournit un pont natif (`AndroidBridge`) pour les fichiers, le partage et les notifications. |

La page détecte son environnement au démarrage :

- `window.claude` présent : mode **Claude** (base synchronisée, téléchargements, génération de thème par Claude, notifications de bureau) ;
- `window.AndroidBridge` présent : mode **Android** (stockage local, fichiers dans Téléchargements, partage, rappels natifs) ;
- ni l'un ni l'autre : mode **local** (navigateur seul, stockage `localStorage`).

## 2. Modèle de données

L'état tient dans un objet `S` :

```js
S = {
  cfg:     { start, time1, time2, alarm, keep, theme, appTheme, custom, periods, ckpt },
  members: [ { id, name, rank, power, added, left, order } ],
  abs:     { <id>: { id, mid, from, to, note } },
  days:    { <AAAA-MM-JJ>: { d, c1, v1, c2, v2, kind } }
}
```

| Champ | Description |
|---|---|
| `cfg.start` | Date de début de la rotation (AAAA-MM-JJ). |
| `cfg.time1`, `cfg.time2` | Heures des trains 1 et 2 (HH:MM). |
| `cfg.alarm` | Minutes de rappel avant chaque train. |
| `cfg.keep` | Durée d'historique conservé en jours (182, 365 ou 730). |
| `cfg.theme` / `cfg.appTheme` | Thème des affiches / de l'appli : `auto`, une clé de thème, ou `custom`. |
| `cfg.periods` | Dates personnalisées des thèmes de saison : `{ <clé>: { s:'MM-JJ', e:'MM-JJ', off } }`. |
| `cfg.ckpt` | Point de reprise de la rotation après effacement de l'historique (voir §4). |
| `members[].added` | Date d'entrée dans la rotation (`''` = depuis le début). |
| `members[].left` | Date de départ (`null` = membre actif). Un membre parti garde son historique. |
| `members[].order` | Ordre de passage. |
| `days[d].kind` | `frozen` : jour passé figé automatiquement. `manual` : jour modifié à la main. |

Seuls les jours figés ou modifiés sont stockés. Tous les autres sont recalculés à la demande.

### Stockage

| Mode | Emplacement |
|---|---|
| Claude | Documents `nmsl/config`, `nmsl/members`, collections `nmsl/data/absences` et `nmsl/data/days`. Le document `nmsl/upcoming` contient les 30 prochains jours, déjà calculés, pour un usage externe (tâche programmée). Règles : lecture et écriture réservées au propriétaire (niveau `admin`). |
| Android / local | Clé `localStorage` `nmsl-trains-v1` (objet `S` complet en JSON). |

La sauvegarde `.json` (onglet Diffusion) exporte `S` entier. La restauration valide chaque champ avant de l'écrire.

## 3. Moteur de rotation : `simulate(fin)`

Le planning est recalculé jour par jour, de la date de début (ou du point de reprise) jusqu'à `fin`. La fonction est déterministe : mêmes données, même résultat.

Pour chaque jour :

1. **Membres actifs** : `added <= jour` et (`left` vide ou `jour < left`).
2. **Files d'attente** : une file des conducteurs (`cQ`) et une file des VIP (`vQ`).
   - Au départ, `cQ` suit l'ordre de la liste, et `vQ` suit le même ordre décalé de `ceil(N/2)`. Avec 81 membres, le premier VIP est donc le 42e de la liste.
   - Les membres partis sont retirés des files, et les nouveaux sont ajoutés à la fin.
3. **Fin de cycle** : quand une file est vide, elle est remplie à nouveau (même ordre, même décalage pour les VIP) et le numéro de cycle augmente.
4. **Absents** : un membre en absence ce jour-là est sauté. Il reste en tête de file et passe dès son retour.
5. **Choix du jour** : 2 conducteurs pris dans `cQ`, puis 2 VIP pris dans `vQ`, en excluant les conducteurs du jour. On a donc toujours 4 personnes différentes. S'il n'y a pas assez de monde dans une file (fin de cycle, absences), on prend dans le cycle suivant. Ces membres sont alors marqués « déjà passés » pour ce cycle suivant (`cNext` / `vNext`).
6. **Jour stocké** (figé ou manuel) : on l'utilise tel quel, et on retire les personnes concernées des files.

Chaque jour renvoyé contient `{ d, p:[c1,v1,c2,v2], ov, cyc, cLeft, vLeft, n, away }`. Le tableau renvoyé porte aussi `state`, l'état des files à la fin, qui sert au point de reprise.

### Historique figé

Avant toute modification (membres, ordre, absences, date de début), `freeze()` enregistre comme `frozen` tous les jours passés pas encore stockés. Changer la liste ne modifie donc jamais ce qui a déjà eu lieu.

## 4. Effacement de l'historique : `purge()`

Appelée par `freeze()`, au plus une fois par mois, quand l'historique dépasse `cfg.keep` jours :

1. on calcule l'état des files à la date limite et on l'enregistre dans `cfg.ckpt` ;
2. on supprime les jours stockés antérieurs, les absences terminées avant cette date et les membres partis avant cette date.

Ensuite, `simulate` repart de `ckpt.d` avec l'état sauvegardé : la rotation à venir reste strictement identique. Un test sur 420 jours avec absences et arrivée tardive l'a vérifié.

## 5. Suivi des changements

`render()` appelle `trackChanges()`, qui compare les 60 prochains jours avant et après une action. La comparaison n'a lieu que dans les 8 secondes qui suivent un clic dans l'appli, pour ignorer les simples chargements. Les différences s'accumulent dans `lastChg` jusqu'à ce que tu fermes l'encadré. Elles servent :

- au message des changements ;
- à l'affiche des changements ;
- aux calendriers .ics à renvoyer aux membres concernés.

Quand tu ajoutes une absence ou retires un membre, les jours futurs modifiés à la main qui le concernent repassent en automatique.

## 5 bis. Recherche de membre

Onglet Membres : champ avec autocomplétion sur les membres actifs et anciens (tant qu'ils sont dans l'historique conservé). La comparaison ignore la casse, les accents et quelques caractères spéciaux (∀ → a, Ɇ → e). Les pseudos qui commencent par la saisie sont proposés en premier, puis les actifs avant les anciens. Clavier : flèches, Entrée, Échap. Choisir un membre ouvre son historique : dates de passage comme conducteur et comme VIP, et ses prochains tours.

## 6. Diffusion

| Sortie | Fonction | Détail |
|---|---|---|
| Message du jour / de la semaine | `msgDay`, `msgWeek` | Texte brut avec les horaires. |
| Vignette / affiches | `drawPoster(type)` | Canvas 1080 px de large, exporté en PNG. Types : `vig` (carré 1080×1080), `day`, `week`, `cycle`, `chg`. |
| Calendriers | `ics(membre?)` | iCalendar, un événement par train avec rappel `VALARM`. Version alliance (30 jours) ou version d'un seul membre. |
| CSV | — | Planning et membres, séparateur `;`, BOM UTF-8 pour Excel, protection contre l'injection de formules. |

## 7. Thèmes

- **Affiches** : objets `THEMES` (`bg`, `panel`, `ink`, `mut`, `a1` conducteur, `a2` VIP, `title`, `tag`, `motif`). Motifs dessinés au canvas : `snow`, `stars`, `dots`, `stripes`, `confetti`, `notes`, `eggs`, `circles`, `sun`, `moon`.
- **Appli** : attribut `data-season` sur `<html>` qui redéfinit les variables CSS, plus un décor SVG en fond du bandeau (`deco()`).
- **Saisons** (`seasonOf(date)`), par ordre de priorité : Pâques (du dimanche des Rameaux au lundi de Pâques, calculé par l'algorithme de Meeus/Butcher), Chandeleur, Fête de la musique, Halloween, Noël, Nouvel an, Été. En dehors de ces périodes : thème « Gare ».
- **Thème personnalisé** (version Claude uniquement) : Claude renvoie un JSON de couleurs, de titre et de motif, validé par `okTheme()`.

## 8. Enveloppe Android

| Classe | Rôle |
|---|---|
| `MainActivity` | WebView servie par `WebViewAssetLoader` sur `https://appassets.androidplatform.net/assets/www/index.html` (contexte sécurisé : `localStorage` et presse-papiers fonctionnent). Gère le sélecteur de fichiers, le bouton retour, les liens externes et la demande de permission. |
| `AndroidBridge` | Interface JavaScript (voir le tableau du README). |
| `ReminderScheduler` | Programme les rappels avec `AlarmManager` : alarmes exactes si autorisées, sinon `setAndAllowWhileIdle`. Garde la liste dans `SharedPreferences`. |
| `ReminderReceiver` | Affiche la notification sur le canal `trains`. |
| `BootReceiver` | Reprogramme les rappels après un redémarrage ou une mise à jour. |
| `NotificationHelper` | Crée le canal de notification. |

**Flux des rappels :** à chaque rendu, la page calcule les rappels des 14 prochains jours (`pushReminders()`). Si la liste a changé, elle appelle `AndroidBridge.scheduleReminders(json)`, qui annule les anciens rappels et programme les nouveaux.

Paramètres de compilation : `applicationId fr.nmsl.trains`, minSdk 24, targetSdk 35, Java 17, AGP 8.7.3, Gradle 8.9.

## 9. Sécurité

- Aucun identifiant ni connexion au jeu.
- Toute donnée affichée passe par `textContent` ou est échappée (`esc()`) : pas d'injection HTML via un pseudo.
- Les imports (CSV, JSON) sont limités en taille et en nombre de lignes, et chaque champ est nettoyé (caractères de contrôle, longueur).
- Version Claude : base réservée au propriétaire, même si le lien circule.
- Version Android : données uniquement dans le stockage privé de l'appli. Seuls les fichiers que tu exportes vont dans Téléchargements.

## 10. Faire évoluer la page

1. Modifier `index.html` (ou demander à Claude de le faire dans la conversation).
2. Le copier dans `app/src/main/assets/www/`.
3. Augmenter `versionCode` dans `app/build.gradle`, recompiler, puis réinstaller par-dessus. Les données sont conservées.

Pour tester un changement du moteur, on peut extraire `simulate` dans Node et comparer avec un planning de référence : c'est ainsi qu'on a vérifié que les 41 jours du planning du 09/12/2026 au 18/01/2027 étaient identiques.

## 11. Mises à jour sans PC

- **La page** : au lancement, `WebUpdater` télécharge `web/index.html` depuis le dépôt GitHub `Scorpion9582/trains-nmsl` (branche `main`). Le fichier est vérifié : début `<!DOCTYPE html>`, titre « Trains NMSL », présence du pont Android, fin `</html>`, taille entre 20 Ko et 4 Mo. S'il est valide et différent, il est enregistré dans le stockage privé de l'appli et servi à la même adresse (`/assets/www/index.html`), donc les données sont conservées. Si l'appli vient d'être lancée, la page est rechargée tout de suite ; sinon la mise à jour s'applique au lancement suivant. Sans réseau, la dernière version reste utilisée.
- **L'APK** : le workflow GitHub Actions `.github/workflows/apk.yml` compile l'APK à chaque modification de `android/` et le publie dans la release `apk`. Lien permanent : `https://github.com/Scorpion9582/trains-nmsl/releases/latest/download/TrainsNMSL.apk`. Numéro de version : 100 + numéro de build GitHub ; une compilation sur PC donne 3.
- **Signature** : PC et GitHub signent avec la même clé (`android/nmsl.keystore`), donc chaque APK s'installe par-dessus le précédent sans perdre les données. La clé est dans le dépôt public : n'installe des APK que depuis le lien ci-dessus.

## 12. Canaux bêta et stable

| Fichier | Rôle |
|---|---|
| `src/app.html` | Source de travail de l'appli (version la plus récente). |
| `web/beta/index.html`, `docs/beta/index.html` | Canal **bêta** : nouveautés à tester. |
| `web/index.html`, `docs/app/index.html` | Canal **stable** : version diffusée à tous. |

- `python3 tools/publish.py beta` publie `src/app.html` en bêta.
- `python3 tools/publish.py stable` diffuse à tous la version bêta validée.
- Le script vérifie les repères attendus par les APK (`train-manager-page`, ancien titre en commentaire, pont Android) et fixe la constante `CHANNEL` de la page (badge « BÊTA » en bêta).
- **APK** : *Réglages → Notifications → Canal de mise à jour*. L'appli télécharge alors `web/beta/index.html` au lieu de `web/index.html`. Les données sont partagées entre les deux canaux (même adresse interne), ce qui permet de tester avec ses vraies données.
- **Web** : `…/app/` pour la version stable, `…/beta/` pour la bêta. Attention : sur le web, ces deux adresses ont des stockages séparés.

## 13. Site (GitHub Pages, dossier `docs/`)

- `python3 tools/site.py` génère l'accueil, la politique de confidentialité, les conditions et les mentions légales à partir de `CONFIG` (éditeur, e-mail, lien de soutien).
- `docs/manifest.webmanifest` et les icônes permettent l'ajout à l'écran d'accueil (iPhone, Android, PC).
- Dans la page de l'appli, `APPCFG` contient les mêmes informations (contact, soutien, adresse du site) : les deux doivent rester cohérents.

## 14. À propos, soutien, contact

- *Réglages → À propos* : version, mention « outil non officiel », soutien, contact, liens légaux, copyright.
- Contact : liens `mailto:` vers `adresse+bug@…`, `adresse+idee@…` ou l'adresse simple, avec un modèle de message et des infos techniques (versions, système, langue, écran, nombre de membres, jamais les pseudos).
- Rappel de soutien : au plus une fois tous les 30 jours, à partir de la 8e ouverture, avec « Plus tard » et « Ne plus afficher » ; uniquement si un lien de soutien est configuré.
- Bandeau « nouvelle version de l'appli Android » : comparaison du numéro de build de l'APK installé avec la release `apk` de GitHub.
