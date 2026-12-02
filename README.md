# Nexoria Mobile (Android / iOS)

Application Capacitor qui encapsule la page `https://nexoria-network.page.gd/launcher/`.

L’application charge directement la page hébergée (`server.url` dans
`capacitor.config.json`) pour rester à jour et afficher les actualités, modes,
classements et l’équipe depuis l’API du site. Le dossier `www/` sert de secours
local si la page distante est indisponible.

## Android

Le SDK Android est installé dans `C:\Users\Naxoriz\Documents\AndroidSdk` et référencé par `android/local.properties`.

Pour reconstruire l’APK :

```powershell
npx cap sync android
cd android
.\gradlew.bat --no-daemon assembleDebug
```

APK généré :

```
android\app\build\outputs\apk\debug\app-debug.apk
```

Copier l’APK vers les artefacts du launcher :

```powershell
Copy-Item android\app\build\outputs\apk\debug\app-debug.apk `
  C:\Users\Naxoriz\Documents\Nexoria-Launcher\release\Nexoria-Launcher-Android.apk -Force
```

Installation sur un téléphone :

```powershell
C:\Users\Naxoriz\Documents\AndroidSdk\platform-tools\adb.exe install -r android\app\build\outputs\apk\debug\app-debug.apk
```

## iOS

Le projet Xcode a été généré dans `ios\`. Il ne peut pas être compilé sur Windows.

- `.ipa` non signé : `.github/workflows/ios-device-unsigned.yml` sur `macos-latest`.
  Le workflow est lancé manuellement depuis l’onglet Actions du dépôt
  (`gh workflow run ios-device-unsigned.yml`), puis l’artefact
  `Nexoria-iOS-unsigned.ipa` est téléchargé.
- Le workflow exécute `npx cap sync ios` : `www\` et `capacitor.config.json`
  doivent donc être à jour et poussés sur `main` avant de le lancer.
- Le `.ipa` non signé s’installe avec Sideloadly ou AltStore et un Apple ID
  gratuit (signature valable 7 jours). Pour TestFlight/App Store, il faut un
  compte Apple Developer payant (99 $/an).
- Build simulateur non signé : `.github/workflows/ios-simulator.yml`.

## Limite Bedrock

L’application ouvre la page de connexion et peut lancer `minecraft://` sur Android. Elle ne peut pas connecter automatiquement un client Bedrock : Geyser traduit côté serveur, la saisie de l’adresse se fait dans le jeu.
