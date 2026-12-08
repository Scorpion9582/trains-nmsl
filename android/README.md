# Trains NMSL : application Android

Cette appli Android affiche l'appli web Trains NMSL (rotation des trains de l'alliance) en plein écran sur ton téléphone. Elle ajoute ce que Claude ne peut pas faire sur mobile :

- **notifications de rappel** avant chaque train, même appli fermée ;
- enregistrement des fichiers (CSV, calendriers, sauvegardes, affiches) dans **Téléchargements** ;
- **partage direct** de la vignette ou du message (Discord, WhatsApp, chat du jeu…) ;
- une icône sur l'écran d'accueil.

La page elle-même est dans `app/src/main/assets/www/index.html`.

## Compiler et installer

1. Installe [Android Studio](https://developer.android.com/studio) (version récente, avec le JDK 17 fourni).
2. **File > Open** et choisis le dossier `TrainsNMSL`. Laisse la synchronisation Gradle se terminer. Le projet ne contient pas `gradle-wrapper.jar` : Android Studio télécharge Gradle 8.9 tout seul (sinon **File > Sync Project with Gradle Files**).
3. **Build > Build App Bundle(s) / APK(s) > Build APK(s)**. L'APK est créé dans `app/build/outputs/apk/debug/app-debug.apk`.
4. Installe-le :
   - **par câble USB** : active le mode développeur et le débogage USB sur le téléphone, puis bouton **Run** dans Android Studio ;
   - **ou en copiant l'APK** sur le téléphone, puis en l'ouvrant. Android demande d'autoriser l'installation depuis des **sources inconnues** pour l'application utilisée (Fichiers, Chrome…).

Pour une version signée à partager : **Build > Generate Signed App Bundle / APK** et crée ta propre clé.

## Mettre à jour l'appli

- **Automatiquement** : à chaque lancement (avec internet), l'appli récupère la dernière version publiée sur GitHub (`web/index.html` du dépôt `Scorpion9582/trains-nmsl`). Tes données sont conservées. Rien à faire.
- **Nouvel APK** (rare, seulement si la partie Android change) : GitHub le compile tout seul. Télécharge-le depuis ton téléphone avec ce lien, puis installe-le par-dessus : https://github.com/Scorpion9582/trains-nmsl/releases/latest/download/TrainsNMSL.apk
- **Depuis le PC** (optionnel) : *Build → Generate App Bundles or APKs → Generate APKs*. La même clé de signature (`nmsl.keystore`) est utilisée partout, donc chaque APK s'installe par-dessus le précédent.

## Données

- Tout reste **sur le téléphone** (stockage local de l'appli). Rien n'est envoyé ailleurs, et aucun identifiant du jeu n'est demandé.
- Cette version est **séparée** de celle dans Claude. Pour transférer : dans la version Claude, **Diffusion > Sauvegarde complète (.json)**, puis dans l'appli Android, **Diffusion > Restaurer une sauvegarde**. Même chose dans l'autre sens.
- Désinstaller l'appli efface ses données : fais une sauvegarde .json avant.

## Notifications

- Au premier lancement, active-les dans **Réglages > Notifications** de l'appli (Android 13+ demande l'autorisation).
- Sur Android 12 et plus, pour des rappels à l'heure exacte, autorise **Paramètres > Applis > Trains NMSL > Alarmes et rappels**. Sans ça, les rappels arrivent quand même, avec quelques minutes de décalage possibles.
- Certains téléphones (Xiaomi, Huawei, Samsung en mode économie) bloquent les applis en arrière-plan : mets Trains NMSL en **« Sans restriction »** dans l'optimisation de batterie.
- Les rappels sont reprogrammés automatiquement après un redémarrage du téléphone.

## Pour les développeurs : pont JavaScript

La page détecte `window.AndroidBridge` et l'utilise s'il existe :

| Méthode | Rôle |
|---|---|
| `saveFile(nom, base64, mime)` → `boolean` | Enregistre dans Téléchargements |
| `shareImage(nom, base64png)` | Partage une image PNG |
| `shareText(texte)` | Partage un texte |
| `scheduleReminders(json)` | Remplace tous les rappels : tableau `[{id, at (ms epoch), title, body}]` |
| `notificationStatus()` → `"granted"`/`"denied"`/`"prompt"` | État de l'autorisation |
| `requestNotificationPermission()` | Demande l'autorisation ; la page reçoit ensuite l'événement `androidnotif` sur `window` |
