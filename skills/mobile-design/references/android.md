# Android (Jetpack Compose, Material 3)

Stand Ende 2026: Compose Material 3 1.5 ist stabil und enthält `MotionScheme` und die meisten Expressive-Komponenten; `MaterialShapes` und `LoadingIndicator` sind dort noch experimentell. Version des Projekts prüfen, ehe neue APIs verwendet werden.

## Wo die Eigenständigkeit sitzt
- Im Theme: eigenes `colorScheme`, `typography`, `shapes`, `motionScheme` aus der Herleitung. Material-Standardwerte unverändert zu lassen ist eine Entscheidung, die einen Grund braucht.
- Im Aufbau: eigene Anzeigen und Zeilen als Composables auf `Layout`, `Canvas`, `Modifier`; Material-Komponenten für Verhalten (`Scaffold`, `TopAppBar`, `NavigationBar`, `NavigationRail`, `NavigationSuiteScaffold`, `ModalBottomSheet`, `ListDetailPaneScaffold`, `SegmentedButton`). Leisten, die die Herleitung nicht verlangt, weglassen.
- Dynamische Farbe (Material You) nur, wenn keine Farbe Bedeutung trägt und die Herleitung keine eigene Farbe verlangt. Statusfarben bleiben fest.

## Pflichten
- Edge-to-edge: ab targetSdk 35 Standard, ab 36 ohne Ausstieg. `WindowInsets` beachten, auch für Tastatur und Display-Aussparung.
- Predictive Back: ab targetSdk 36 Standard, `onBackPressed` und `KEYCODE_BACK` werden nicht mehr aufgerufen. `BackHandler` / `PredictiveBackHandler` verwenden.
- Große Displays (kleinste Breite ab 600 dp): Ab targetSdk 36 ignoriert das System Ausrichtungs-, Größen- und Seitenverhältnis-Sperren; ab targetSdk 37 entfällt der Ausstieg (Spiele ausgenommen). Jede Ansicht muss adaptiv sein.
- TalkBack: `contentDescription`, `semantics` mit Rolle und Zustand, `liveRegion` für Meldungen; eigene Bedienelemente mit `Modifier.toggleable/selectable` statt nacktem `clickable`.
- Schriftskalierung bis 200 % (nicht linear): `sp`, keine festen Höhen um Text.
- Eigene klickbare Elemente unter 48 dp: `Modifier.minimumInteractiveComponentSize()`.

## Je nach Funktion vorschlagen (nicht ungefragt bauen)
Widgets (Glance), Benachrichtigungen mit Fortschritt und Live-Updates, App-Shortcuts, Schnelleinstellungs-Kachel, Scannen (ML Kit), Offline zuerst (Room).
