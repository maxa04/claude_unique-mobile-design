# React Native, Flutter, Web/PWA

Ein Designsystem aus der Herleitung (Aufbau, Farbrollen, Skala, Signatur, Bewegungscharakter). Zurück-Verhalten, Blätter, Schalter, Dialoge, Haptik, Scrollverhalten und Systemschrift folgen der jeweiligen Plattform.

## React Native / Expo
`react-native-reanimated` (`withSpring`, `useReducedMotion`) und `react-native-gesture-handler`, `react-native-safe-area-context`, native Stacks, `expo-haptics`, `Pressable` mit `hitSlop`, Werte aus einem Theme-Objekt. Für Builds mit dem iOS-27-SDK prüfen, ob die eingesetzte Version den Scene-Lebenszyklus unterstützt.

## Flutter
`ThemeData` mit `ColorScheme` und `ThemeExtension` für eigene Rollen, `PageTransitionsTheme` je Plattform, `Hero`, `AnimatedSwitcher`, `SpringSimulation`, `MediaQuery.disableAnimationsOf`, `MediaQuery.textScalerOf`, `SafeArea`, `LayoutBuilder`, `HapticFeedback`.

## Web / PWA (auch servergerenderte Seiten mit CSS-Framework)
- Es entsteht **ein** responsiver Entwurf, keine iOS- und Android-Fassung. In der Vorschau genügt ein Rahmen; geprüft wird 320, 393 und ab 600 Breite. Plattformunterschiede beschränken sich auf Safe-Area, Tastatur und Zurück-Geste.
- `viewport-fit=cover` und `env(safe-area-inset-*)`, `100dvh`, Eingaben mindestens 16 px (sonst zoomt iOS), Touchflächen 44 px.
- Werte als CSS-Variablen; Framework-Variablen (z. B. `--bs-*`) setzen statt Regeln zu überschreiben. Schrift in `rem`.
- Tabellen auf dem Telefon als Liste oder mit fester erster Spalte.
- Keine Hover-Abhängigkeit; `:active` und `:focus-visible` gestalten.
- `manifest.json`: Icons 192 und 512 px plus maskable, `theme_color` und `background_color` passend zu hell und dunkel.
