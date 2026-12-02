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

- Build simulateur_non signé_ : `.github/workflows/ios-simulator.yml` sur `macos-latest`.
- `.ipa` installable : Codemagic, Bitrise, EAS, Capawesome Cloud ou Mac loué + compte Apple Developer (99 $/an).

## Limite Bedrock

L’application ouvre la page de connexion et peut lancer `minecraft://` sur Android. Elle ne peut pas connecter automatiquement un client Bedrock : Geyser traduit côté serveur, la saisie de l’adresse se fait dans le jeu.
