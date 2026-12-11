# Railly – Alliance Train Manager

Appli de rotation des trains d'alliance (Last War: Survival), utilisable par n'importe quelle alliance : au premier lancement, on indique le nom de son alliance, et on peut importer son propre logo (Réglages → Alliance) : 2 trains par jour, un conducteur et un VIP chacun, rotation complète, absences, messages, vignettes et rappels.

- `web/index.html` : l'appli (une seule page). L'APK télécharge ce fichier à chaque lancement : le publier ici met à jour l'appli sur le téléphone, sans réinstaller.
- `android/` : le projet Android Studio (WebView + notifications natives). Voir `android/README.md` et `android/DOCUMENTATION_TECHNIQUE.md`.
- `.github/workflows/apk.yml` : compile l'APK automatiquement à chaque modification de `android/`.

**Dernier APK :** https://github.com/Scorpion9582/trains-nmsl/releases/latest/download/TrainsNMSL.apk

Aucune donnée de l'alliance n'est stockée dans ce dépôt : la liste des membres et le planning restent dans le téléphone (ou dans l'appli Claude).

**Site :** https://scorpion9582.github.io/trains-nmsl/ (version web stable : `/app/`, bêta : `/beta/`).

**Canaux :** `src/app.html` → `python3 tools/publish.py beta` (tests) → `python3 tools/publish.py stable` (tout le monde). Voir `android/DOCUMENTATION_TECHNIQUE.md`.
