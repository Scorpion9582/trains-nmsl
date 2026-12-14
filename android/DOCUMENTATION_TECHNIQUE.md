# Railly – Alliance Train Manager : documentation technique

Ce document décrit le fonctionnement interne de Railly : la page web commune, l'enveloppe Android, le site et les outils du dépôt `Scorpion9582/trains-nmsl`. Mise à jour : 14 décembre 2026.

## 1. Vue d'ensemble

| Élément | Rôle |
|---|---|
| `src/app.html` | Source de l'appli : HTML, CSS et JavaScript dans un seul fichier. Bibliothèque externe chargée seulement à la demande : lecture de texte dans les images (Tesseract.js, voir §9). |
| `web/index.html`, `web/beta/index.html` | Pages publiées (stable, bêta) que l'APK télécharge au lancement. |
| `docs/` | Site GitHub Pages : accueil, guide, nouveautés (6 langues), pages légales, versions web `app/` et `beta/`. |
| `android/` | Enveloppe Android : WebView, pont natif `AndroidBridge`, rappels, widget, sauvegarde automatique. |
| `i18n/` | Traductions de l'appli (voir §10). |
| `tools/` | `publish.py` (canaux), `site.py` (site), `i18n.py` et `i18n_dom.py` (traductions). |
| Version Claude | La même page publiée comme artefact Claude ; données dans la base de l'artefact. |

La page détecte son environnement au démarrage : `window.claude` (mode **Claude**, base synchronisée), `window.AndroidBridge` (mode **Android**), sinon mode **local** (navigateur, `localStorage`).

## 2. Modèle de données

```js
S = {
  cfg:     { start, time1, time2, remind, alarm, keep, theme, appTheme, custom, periods, ckpt,
             ally, logo, logoPick, msgLang, rules, anim },
  members: [ { id, name, rank, power, added, left, order, excluded } ],
  abs:     { <id>: { id, mid, from, to, note } },
  days:    { <AAAA-MM-JJ>: { d, c1, v1, c2, v2, kind } },
  subs:    { <id>: { id, d, i, from, to, pair } | { id, d, i, mid, kind } }
}
```

| Champ | Description |
|---|---|
| `cfg.start` | Date de début de la rotation. |
| `cfg.time1`, `cfg.time2` | Heures des trains (facultatives). Sans heures : un rappel quotidien à `cfg.remind`. |
| `cfg.alarm` | Minutes de rappel avant chaque train. |
| `cfg.keep` | Historique conservé (182, 365 ou 730 jours). |
| `cfg.theme` / `cfg.appTheme` | Thème des affiches / de l'appli : `auto`, une clé de thème, ou `custom`. |
| `cfg.periods` | Dates personnalisées des thèmes de saison. |
| `cfg.ckpt` | Point de reprise de la rotation après effacement de l'historique (§4). |
| `cfg.ally` | Nom ou tag de l'alliance (24 caractères). |
| `cfg.logo` / `cfg.logoPick` | Logo importé (image base64) / logo prêt à l'emploi choisi (§8). |
| `cfg.msgLang` | Langue des messages, vignettes, affiches, rappels et calendriers ; vide = langue de l'appli. |
| `cfg.rules` | Règles de rotation : `{ c: [rangs] | null, v: [rangs] | null }` ; `null` = tous les membres. |
| `members[].rank` | Rang `R1` à `R5` (normalisé à l'import et réglable dans l'onglet Membres). |
| `members[].excluded` | `true` : membre gardé dans la liste mais jamais planifié. |
| `members[].left` | Date de départ (`null` = actif). Un membre parti garde son historique. |
| `days[d].kind` | `frozen` : jour passé figé automatiquement. `manual` : jour modifié à la main. |
| `subs` sans `kind` | Remplacement (échange de tours : deux entrées liées par `pair` ; remplacement simple : une entrée). |
| `subs` `kind: 'skip'` | Tour perdu : `mid` est retiré du tour du jour `d`, sans être replanifié. |
| `subs` `kind: 'noshow'` | « Pas venu » : signalement seul, sans effet sur le planning. |
| `subs` `kind: 'defer'`, `at` | « Tour non effectué » : la place est vide ce jour-là (`p[i]=''`) mais le tour compte comme fait (`o` mangé normalement). À partir de `at` (= max(lendemain, aujourd'hui + 7), fixé à l'enregistrement), le membre est pris en priorité au même rôle (`bon` dans `take`), sans être retiré de sa file (`BI` : pas d'`eat`). Sur un jour figé, sa présence au bon rôle consomme le tour redonné. |

Seuls les jours figés ou modifiés sont stockés ; tous les autres sont recalculés à la demande. La langue de l'appli (`railly-lang`), l'état de la sauvegarde automatique (`railly-autobak`), le « Quoi de neuf » vu (`railly-news`) et le rappel de soutien (`railly-support`) sont des préférences de l'appareil, en `localStorage`, hors de `S`.

### Stockage

| Mode | Emplacement |
|---|---|
| Claude | Documents `nmsl/config`, `nmsl/members`, collections `nmsl/data/absences`, `nmsl/data/days`, `nmsl/data/subs` ; `nmsl/upcoming` (30 prochains jours calculés). Accès réservé au propriétaire. |
| Android / local | Clé `localStorage` `nmsl-trains-v1` (objet `S` complet en JSON). |

La sauvegarde `.json` exporte `S` entier ; la restauration valide chaque champ.

## 3. Moteur de rotation : `simulate(fin)`

Recalcul jour par jour, de la date de début (ou du point de reprise) jusqu'à `fin`. Déterministe : mêmes données, même résultat.

Pour chaque jour :

1. **Membres actifs** : `added <= jour`, pas encore partis, et non exclus (`excluded`).
2. **Viviers par rôle** : `actC` (conducteurs) et `actV` (VIP) = membres actifs autorisés par `cfg.rules` (`elig()`, rang normalisé par `rk()`). Sans règle, les deux viviers sont égaux à la liste active.
3. **Files** : `cQ` suit l'ordre de `actC` ; `vQ` suit l'ordre de `actV` décalé d'une demi-liste (avec 81 membres, le premier VIP est le 42e). Les membres partis ou exclus sortent des files, les nouveaux et les réintégrés entrent à la fin.
4. **Fin de cycle** : file vide → remplie à nouveau, numéro de cycle +1.
5. **Absents** (`abs`) : sautés, gardent leur place, passent dès leur retour.
6. **Tour perdu** (`subs` `skip`) : le membre est ignoré ce jour-là, puis retiré de sa file et compté comme passé ; le suivant prend la place.
7. **Choix du jour** : 2 conducteurs pris dans `cQ`, puis 2 VIP dans `vQ`, toujours 4 personnes différentes. S'il manque du monde, on prend dans le cycle suivant du même vivier (`cNext` / `vNext`).
8. **Jour stocké** (figé ou manuel) : utilisé tel quel.
9. **Remplacements** : la rotation compte le tour de la personne prévue, l'affichage montre le remplaçant.
10. **Tour non effectué** (`subs` `defer`) : place vide le jour `d`, tour compté comme fait ; à partir de `at`, le membre passe en priorité au même rôle, sans toucher aux 7 jours déjà annoncés.

Chaque jour renvoyé contient `{ d, p, o, sb, sk, ns, df, bn, ov, cyc, cLeft, vLeft, n, nc, nv, away }` (`p` affiché, `o` prévu, `sk`/`ns` tours perdus et « pas venu », `df`/`bn` tours non effectués et tours redonnés, `nc`/`nv` tailles des viviers). Le tableau porte aussi `state`, l'état des files, pour le point de reprise.

**Historique figé :** avant toute modification (membres, ordre, rangs si une règle est active, exclusion, absences, tours perdus, règles, date de début), `freeze()` enregistre comme `frozen` les jours passés non stockés. Le passé ne bouge jamais.

**Non-régression :** sans règle ni exclusion, le résultat est identique à la version précédente (vérifié sur 4 semaines, 81 membres, absences, arrivée tardive, départ et remplacement).

**Limite connue :** si le seul membre restant d'un cycle est absent longtemps, la rotation peut se bloquer (« — » dans le planning). Correction proposée, non faite à ce jour.

## 4. Effacement de l'historique : `purge()`

Au plus une fois par mois, quand l'historique dépasse `cfg.keep` : l'état des files à la date limite est enregistré dans `cfg.ckpt`, puis les jours, absences, remplacements et membres partis antérieurs sont supprimés. La rotation à venir reste strictement identique.

## 5. Suivi des changements, membres, sanctions

- `trackChanges()` compare les 60 prochains jours avant et après une action (dans les 8 s suivant un clic). Les différences alimentent le message, l'affiche des changements et les calendriers à renvoyer.
- **Recherche de membre** : autocomplétion sur actifs et anciens (casse, accents et quelques caractères spéciaux ignorés), ouvre l'historique.
- **Fiche membre** : rang (menu R1–R5), compteurs conducteur / VIP / « pas venu », boutons alignés ↑ ↓ Historique, Exclure des tours (ou Remettre dans les tours), Retirer.
- **Fenêtre Remplacer d'un jour** : échange de tours, remplacement simple, **retirer du tour sans le replanifier** (`skip`), **signaler « pas venu »** (`noshow`, jours passés), **tour non effectué, à redonner plus tard** (`defer`). Chaque entrée s'annule.
- **Historique** : passages, prochains tours, nombre de « pas venu » et de tours perdus avec leurs dates.

## 6. Diffusion

| Sortie | Fonction | Détail |
|---|---|---|
| Message du jour / de la semaine | `msgDay`, `msgWeek` | Texte, dans la langue des messages. |
| Vignette du jour | `drawPoster('vig')` | Carré 1080 × 1080. Bouton du bandeau : album (Android) ou presse-papiers. |
| Vignette de la semaine | `drawPoster('week')` | 7 jours en une image, bouton du bandeau. Remplace le message texte, trop long pour le chat du jeu. |
| Affiches | `drawPoster(type)` | `day`, `week`, `cycle`, `chg` ; 1080 px de large, PNG. |
| Calendriers | `ics(membre?)` | Alliance (30 jours) ou un membre ; rappel `VALARM`. |
| CSV | — | Planning et membres, `;`, BOM UTF-8, protection contre l'injection de formules. |

## 7. Thèmes

- **Affiches** : `THEMES` (couleurs, sous-titre, motif) ; motifs dessinés au canvas. **Thème personnalisé** : couleurs, titre, sous-titre, motif, ou couleurs tirées du logo ; génération par Claude dans la version Claude.
- **Appli** : `data-season` sur `<html>` + décor SVG du bandeau + animations (désactivables).
- **Saisons** (`seasonOf`) : Pâques (calculé), Chandeleur, Fête de la musique, Halloween, Noël, Nouvel an, Été ; sinon Cyber néon.

## 8. Icône et logos

- **Icône de l'appli, fixe** : le logo Railly (locomotive entre deux flèches, acier `#1a1f25` sur jaune `#ffcc1a`). Icônes adaptatives et monochrome Android, icône de notification, icônes du site ; sources dans `design/logo/`.
- **Logo de l'alliance, dans l'appli seulement** (bandeau, onglet, affiches) : logos prêts à l'emploi `LOGOS` (`rotation` par défaut, `signal`, `mono`, `ecusson`, `couronne`), `tag` (lettres de l'alliance, dessiné au canvas), `nmsl` (seulement pour l'alliance NMSL, logo par défaut chez elle), ou image importée (`cfg.logo`, prioritaire). Fonctions `curPick`, `pickSrc`, `logoSrc`, `drawPicker`.

## 9. Import par captures d'écran

Onglet Membres, champ « captures d'écran » (12 images max) :

1. Chargement à la demande de Tesseract.js 5.1.1 depuis jsDelivr (environ 5 Mo au premier usage, ensuite en cache).
2. `ocrPrep` : agrandissement, niveaux de gris, inversion si fond sombre, contraste.
3. `ocrNames` : les lignes « R1 » à « R5 » fixent le rang des lignes suivantes ; les lignes d'interface (en ligne, puissance, compteurs, heures) et les nombres sont écartés.
4. Les pseudos (avec `;R4` quand le rang est connu) sont ajoutés au champ de texte, sans doublon, pour vérification avant « Prévisualiser ».

**Limites affichées à l'utilisateur :** caractères spéciaux mal lus ; le R5, affiché à part en haut dans le jeu, souvent absent. Contrôle obligatoire, puis vérification dans l'onglet Membres.

## 10. Langues

- **Appli** : français (source), anglais, espagnol, allemand, italien, portugais (brésilien). Langue de l'appli = choix dans Réglages › Langue, sinon langue du téléphone, sinon anglais. Langue des messages séparée (`cfg.msgLang`).
- **Mécanisme** : chaque texte français est une clé ; `T(texte)`, `F(texte, {variables})` pour l'interface, `TX(...)` pour les messages et images ; `fr`/`frl` (dates de l'interface) et `frM`/`frlM` (dates des messages). Un `MutationObserver` traduit les textes et attributs affichés ; les blocs avec mise en forme simple sont traduits en entier.
- **Fichiers** : `i18n/<langue>.json` ; `tools/i18n.py extract | check | build` ; `tools/i18n_dom.py` relève le HTML statique. Procédure détaillée dans le README.
- **Android** : textes natifs dans `Tr.java` (langue transmise par `setLang`), canal de notification et description du widget dans `res/values-*/strings.xml` (`values` = anglais).
- **Site** : `tools/site_texts.py`, `tools/site_guides.py` ; pages dans `docs/<langue>/` ; redirection vers la langue du navigateur à la première visite de l'accueil. Pages légales en français uniquement.

## 11. Sauvegarde automatique et « Quoi de neuf »

- **Android** : `autoBackup()` appelle `AndroidBridge.saveBackup(json, date)` une fois par semaine ; fichier `Téléchargements/Railly/Railly-sauvegarde-AAAA-MM-JJ.json`, les 4 plus récents sont gardés (seuls ceux créés par l'installation en cours peuvent être supprimés).
- **iPhone, ordinateur** : rappel hebdomadaire « Pense à sauvegarder » (report de 3 jours possible). État affiché dans Réglages › Sécurité des données.
- **Quoi de neuf** : encadré au lancement quand `NEWS.id` change (jamais pour une nouvelle installation sans membres), lien vers la page Nouveautés dans la langue de l'appli.

## 12. Enveloppe Android

| Classe | Rôle |
|---|---|
| `MainActivity` | WebView servie par `WebViewAssetLoader`. Sélecteur de fichiers : images (`image/*`) ou CSV/JSON selon le champ, sélection multiple. Bouton retour, liens externes, permission de notification. |
| `AndroidBridge` | Pont JavaScript : fichiers, images, partage, rappels, canal, version, `saveBackup`, `setWidget`, `setLang`. |
| `WebUpdater` | Télécharge la page du canal choisi au lancement (§14). |
| `ReminderScheduler`, `ReminderReceiver`, `BootReceiver`, `NotificationHelper` | Rappels des 14 prochains jours via `AlarmManager`, reprogrammés après redémarrage. |
| `TrainsWidget` | Widget « trains du jour » : affiche les 7 jours transmis par `pushWidget()` ; mise à jour quand l'appli s'ouvre et une fois par jour à 00 h 01 (alarme non exacte, aucun service en fond). |
| `Tr` | Traductions des toasts. |

Compilation : `applicationId fr.nmsl.trains`, minSdk 24, targetSdk 35, Java 17, AGP 8.7.3, Gradle 8.9. `versionCode` = 100 + numéro de build GitHub.

## 13. Signature et compilation

- **Clé privée** hors du dépôt : secrets GitHub `RAILLY_KEYSTORE` (base64) et `RAILLY_KEY_PASSWORD` ; sur PC, `android/keystore.properties` (ignoré par git). Sans clé, le workflow s'arrête et l'APK en ligne reste inchangé.
- L'ancienne clé publique `nmsl.keystore` a été retirée le 14/12/2026 : les APK jusqu'au build 8 ont dû être désinstallés une fois (message dédié dans l'appli). Depuis, chaque APK s'installe par-dessus le précédent.
- **Workflow** `.github/workflows/apk.yml` : compile à chaque modification de `android/`, publie la release `apk`. Ne pas forcer `--refresh-dependencies` : Maven Central limite les téléchargements (erreur 429).
- **Garder une copie de la clé et du mot de passe** : sans eux, plus aucune mise à jour ne s'installe par-dessus.

## 14. Canaux bêta et stable

| Fichier | Rôle |
|---|---|
| `src/app.html` | Source de travail. |
| `web/beta/index.html`, `docs/beta/index.html` | Bêta. |
| `web/index.html`, `docs/app/index.html` | Stable. |

`python3 tools/publish.py beta` puis, après validation, `python3 tools/publish.py stable`. Dans l'APK : Réglages › Notifications › Canal de mise à jour (stable par défaut). Au lancement, `WebUpdater` télécharge la page du canal depuis GitHub ; sans réseau, la dernière version reste utilisée.

## 15. Sécurité et droits

- Aucun identifiant ni connexion au jeu ; aucune donnée transmise (sauf version Claude, réservée au propriétaire).
- Affichage par `textContent` ou échappement (`esc()`) ; imports limités et nettoyés.
- `LICENSE` : tous droits réservés, code publié en lecture seule.

## 16. À propos, soutien, contact

- Réglages › À propos : version, mention « outil non officiel », aide (guide, nouveautés), soutien (si `APPCFG.kofi`), contact (`support.railly@gmail.com`, variantes `+bug` / `+idee`, infos techniques sans pseudos), liens légaux.
- Rappel de soutien : au plus une fois par mois, à partir de la 8e ouverture, seulement si un lien de soutien est configuré : Ko-fi `https://ko-fi.com/railly75013` dans `APPCFG.kofi` et `tools/site.py`. La page Ko-fi n'existe qu'en anglais, d'où la mention « (page en anglais) » à côté des boutons.
- Bandeau « nouvelle version de l'appli Android » : compare le build installé à la release `apk`.

## 17. Faire évoluer

1. Modifier `src/app.html`.
2. Textes nouveaux : `tools/i18n.py extract`, compléter `i18n/*.json`, `tools/i18n.py check`, `tools/i18n.py build`.
3. Tester (navigateur, puis téléphone en bêta).
4. `tools/publish.py beta`, valider, `tools/publish.py stable`.
5. Site : `tools/site.py` ; nouveautés dans `CHANGES` (site.py et site_texts.py) et `NEWS` (appli).
