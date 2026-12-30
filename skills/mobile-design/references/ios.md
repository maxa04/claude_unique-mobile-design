# iOS / iPadOS (SwiftUI)

Stand Ende 2026. Vor Aussagen zu Fristen und neuen APIs developer.apple.com prüfen und das Deployment-Target des Projekts beachten (`if #available`).

## Wo die Eigenständigkeit sitzt
- Verhalten vom System: `NavigationStack`, `NavigationSplitView`, `TabView`, `.sheet` mit `presentationDetents`, `Menu`, `confirmationDialog`, `.searchable`, `.swipeActions`. Zurück-Wischen nie blockieren.
- Aussehen aus der Herleitung: Aufbau der Hauptansicht, eigene Zeilen und Anzeigen, Schrift (`.fontDesign(.rounded/.serif/.monospaced)`, `.fontWidth`, eigene Schrift mit `Font.custom(_:size:relativeTo:)`), Asset-Farben, Form, Bewegung. `List` und `Form` nur, wenn der Inhalt eine Liste oder ein Formular ist.
- Navigation nicht nachbauen; eine Leiste, die die Herleitung nicht verlangt, weglassen.

## Liquid Glass (iOS 26+)
- Nur Navigations- und Steuerebene. Kein Glas auf Inhalt, kein Glas auf Glas.
- Systemleisten bekommen es automatisch; eigene Hintergründe dort entfernen.
- Eigene Steuerelemente: `.glassEffect()`, mehrere in `GlassEffectContainer`, `.buttonStyle(.glass)` / `.glassProminent`.
- Nutzer stellen das Glas zwischen klar und getönt ein: Lesbarkeit in beiden Enden und mit „Transparenz reduzieren“ prüfen.
- Mit dem iOS-27-SDK wird `UIDesignRequiresCompatibility` ignoriert: Das alte Aussehen lässt sich nicht mehr erzwingen.

## Pflichten
- UIKit-Apps, die mit dem iOS-27-SDK gebaut werden, brauchen den Scene-Lebenszyklus, sonst starten sie nicht. SwiftUI-Apps mit `App` erfüllen das.
- Fenster sind frei skalierbar (iPad, iPhone-Spiegelung): keine festen Bildschirmmaße, kein `UIScreen.main.bounds`, alle Ausrichtungen.
- iPad ist kein gestrecktes Telefon: eigene Anordnung ab 600 Breite, Zeiger und Tastatur bedienbar.
- Dynamic Type über Textstile; bei großen Stufen mit `ViewThatFits` oder `@Environment(\.dynamicTypeSize)` umbrechen statt kürzen. Eigene Maße mit `@ScaledMetric`.
- Farben im Asset-Katalog mit hell, dunkel und erhöhtem Kontrast.
- VoiceOver: Label, Wert, Traits, sinnvolle Gruppen; eigene Bedienelemente mit `.accessibilityAdjustableAction` oder `.accessibilityRepresentation`.
- Haptik mit `.sensoryFeedback`. SF Symbols in einem Gewicht.

## Je nach Funktion vorschlagen (nicht ungefragt bauen)
Widgets, Live Activities und Dynamic Island (laufende Vorgänge), App Intents und Kurzbefehle (häufige Handlungen), Steuerelemente im Kontrollzentrum, Kamera- und Code-Erfassung, Offline-Speicher.
