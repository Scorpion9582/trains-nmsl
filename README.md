# Railly – Alliance Train Manager

Appli de rotation des trains d'alliance (Last War: Survival), pour toutes les alliances, en 6 langues : 2 trains par jour, un conducteur et un VIP chacun, règles de rotation par rang, absences, remplacements, tours perdus et « pas venu », messages, vignettes (jour et semaine), rappels, widget Android, sauvegarde automatique et import de la liste par captures d'écran. Documentation technique complète : `android/DOCUMENTATION_TECHNIQUE.md`.

- `web/index.html` : l'appli (une seule page). L'APK télécharge ce fichier à chaque lancement : le publier ici met à jour l'appli sur le téléphone, sans réinstaller.
- `android/` : le projet Android Studio (WebView + notifications natives). Voir `android/README.md` et `android/DOCUMENTATION_TECHNIQUE.md`.
- `.github/workflows/apk.yml` : compile l'APK automatiquement à chaque modification de `android/`.

**Dernier APK :** https://github.com/Scorpion9582/trains-nmsl/releases/latest/download/TrainsNMSL.apk

Aucune donnée de l'alliance n'est stockée dans ce dépôt : la liste des membres et le planning restent dans le téléphone (ou dans l'appli Claude).

**Site :** https://scorpion9582.github.io/trains-nmsl/ (version web stable : `/app/`, bêta : `/beta/`).

**Canaux :** `src/app.html` → `python3 tools/publish.py beta` (tests) → `python3 tools/publish.py stable` (tout le monde). Voir `android/DOCUMENTATION_TECHNIQUE.md`.

## Signature de l'APK

La clé de signature privée n'est **jamais** dans le dépôt.

- **GitHub Actions** : deux secrets du dépôt (*Settings → Secrets and variables → Actions*) : `RAILLY_KEYSTORE` (la clé en base64) et `RAILLY_KEY_PASSWORD`. Sans eux, la compilation s'arrête et l'APK en ligne reste inchangé.
- **Compilation sur PC** : place la clé `railly-release.jks` dans `android/` et crée `android/keystore.properties` (ignoré par git) :

  ```
  storeFile=../railly-release.jks
  password=LE_MOT_DE_PASSE
  ```

  Sans ce fichier, Android Studio signe avec sa clé de test : l'APK ne s'installe alors pas par-dessus la version officielle.
- **Garde une copie de la clé et du mot de passe en lieu sûr** (gestionnaire de mots de passe, clé USB). Perdue, plus aucune mise à jour ne pourra s'installer par-dessus : chaque utilisateur devrait désinstaller et réinstaller.

## Traductions

L'appli et le site existent en français (langue source), anglais, espagnol, allemand, italien et portugais.

- **Appli** : chaque texte français sert de clé ; les traductions sont dans `i18n/<langue>.json`.
  1. Après avoir ajouté ou changé des textes dans `src/app.html` : `python3 tools/i18n.py extract` (liste à jour dans `i18n/keys.json`).
  2. `python3 tools/i18n.py check` affiche les textes manquants par langue ; les ajouter dans chaque `i18n/<langue>.json`.
  3. `python3 tools/i18n.py build` injecte les traductions dans `src/app.html`, puis publier comme d'habitude.
  - Textes avec variables : `F('Train {n} à {t}', {n, t})`. Messages, vignettes, affiches et calendriers utilisent `TX(...)` (langue des messages).
  - `tools/i18n_dom.py` (Playwright) relève les textes du HTML statique dans `i18n/dom_keys.json`.
- **Site** : `tools/site_texts.py` (accueil, nouveautés, menus) et `tools/site_guides.py` (guide). `python3 tools/site.py` génère `docs/<langue>/`. Les pages légales restent en français.
- **Android** : textes natifs dans `Tr.java`, canal de notification dans `res/values-*/strings.xml`.
