# Animation

## Wann
Bewegung beantwortet eine Frage: **Was ist passiert? Wo kam das her? Was kann ich tun?** Beantwortet sie keine, fällt sie weg.

**Budget nach Häufigkeit der Handlung:**
| Handlung | Erlaubt |
| --- | --- |
| viele Male je Sitzung | Druckrückmeldung und Haptik, sonst nichts |
| täglich | dazu Zustandswechsel und Übergänge |
| selten oder der Moment, für den die App da ist | dazu ein inszenierter Moment unter 600 ms, einmal |

## Charakter (einmal je App, aus Nutzungsprofil und Welt der Funktion)
Wie bewegt sich das Vorbild in der Welt der Funktion: Es rastet, gleitet, federt oder schwebt. Ein Charakter für die ganze App, als Theme-Wert; Ausnahme ist höchstens die Signatur.

| Charakter | Passt zu | iOS | Android | Web |
| --- | --- | --- | --- | --- |
| rastet | Werkzeug, Messen, Zählen | `.spring(duration: 0.25, bounce: 0)` | `MotionScheme.standard()` oder `spring(dampingRatio = 1f, stiffness = Spring.StiffnessMedium)` | `150ms cubic-bezier(.2,0,0,1)` |
| gleitet | Lesen, Stöbern, Planen | `.smooth(duration: 0.4)` | `spring(dampingRatio = 1f, stiffness = Spring.StiffnessMediumLow)` | `350ms cubic-bezier(.2,.8,.2,1)` |
| federt | Spiel, Kinder, Belohnung | `.bouncy(duration: 0.45, extraBounce: 0.1)` | `MotionScheme.expressive()` oder `spring(dampingRatio = 0.6f, stiffness = Spring.StiffnessMediumLow)` | Feder als `linear()`-Kurve |
| schwebt | Ruhe, Schlaf, Atmen | `.easeInOut(duration: 2)` bis 4 | `tween(2000, easing = EaseInOutSine)` | `2s ease-in-out` |

## Dauer nach Art (Obergrenzen, der Charakter verschiebt innerhalb)
| Art | Dauer |
| --- | --- |
| Druckrückmeldung | bis 150 ms, beginnt beim Berühren |
| Farbe, Deckkraft | 150–200 ms, ohne Feder |
| Zustandswechsel | 200–300 ms |
| Übergang zwischen Ansichten | 300–450 ms, Systemübergang zuerst |
| Erfolg | einmal, unter 600 ms |

## Regeln
- Position und Größe dürfen federn, Farbe und Deckkraft nicht.
- Gesten: Die Bewegung folgt dem Finger, übernimmt beim Loslassen dessen Geschwindigkeit und bleibt unterbrechbar.
- Ausblenden schneller als Einblenden.
- Nur Transform und Deckkraft animieren; kein Layout in jedem Frame.
- Linear nur für Endlosbewegung (Ladekreis).
- Haptik zum Zeitpunkt des Ereignisses, nicht am Ende der Animation, in drei Stufen: Auswahl leicht (`.selection`, `HapticFeedbackType.SegmentTick`), Bestätigung mittel (`.impact(weight: .medium)`, `Confirm`), Erfolg und Fehler unterscheidbar (`.success` / `.error`, `Confirm` / `Reject`). Nie bei jedem Scrollschritt.
- Ton ist ein Vorschlag, kein Bestandteil: nur für Schlüsselmomente (Erfolg, Fehler, Signatur), im selben Augenblick wie die Haptik, in der App abschaltbar, stumm im Lautlosmodus.
- Werte stehen einmal im Theme, nicht in den Ansichten.

## Bewegungsplan (in jedem Entwurf, auch mit Zeilen „entfällt“ für Vorhandenes)
| Auslöser | Was bewegt sich | Welche Frage beantwortet es | Kurve, Dauer | Haptik | Bei reduzierter Bewegung |
| --- | --- | --- | --- | --- | --- |

## SwiftUI
```swift
enum Bewegung {                         // einmal je App, Werte aus dem Charakter
    static let druck = Animation.snappy(duration: 0.15)
    static let wechsel = Animation.spring(duration: 0.25, bounce: 0)
}

struct Meldung: View {                  // erscheint, sobald `text` gesetzt ist
    let text: String?
    @Environment(\.accessibilityReduceMotion) private var ruhig

    var body: some View {
        ZStack {
            if let text {
                Text(text)
                    .transition(ruhig ? .opacity : .move(edge: .bottom).combined(with: .opacity))
            }
        }
        .animation(Bewegung.wechsel, value: text)
        .sensoryFeedback(.success, trigger: text) { _, neu in neu != nil }
    }
}
```
Weitere Werkzeuge: `matchedTransitionSource(id:in:)` mit `.navigationTransition(.zoom(sourceID:in:))` (Liste zu Detail, iOS 18+), `matchedGeometryEffect`, `PhaseAnimator` und `KeyframeAnimator` (mehrstufig), `.contentTransition(.numericText())`, `.symbolEffect`, `.scrollTransition`, `withAnimation(_:completionCriteria:_:completion:)`.

## Jetpack Compose
```kotlin
@Composable
fun Meldung(text: String?, modifier: Modifier = Modifier) {
    val bewegung = MaterialTheme.motionScheme   // Charakter einmal im Theme: MaterialTheme(motionScheme = ...)
    AnimatedVisibility(
        visible = text != null,
        modifier = modifier,
        enter = slideInVertically(bewegung.defaultSpatialSpec()) { it / 2 } + fadeIn(bewegung.defaultEffectsSpec()),
        exit = fadeOut(bewegung.fastEffectsSpec()),
    ) {
        Text(text.orEmpty(), Modifier.semantics { liveRegion = LiveRegionMode.Polite })
    }
}
```
`MotionScheme` ist ab Compose Material 3 1.5 stabil; davor `@OptIn(ExperimentalMaterial3ExpressiveApi::class)` oder eigene `spring`-Werte im Theme. Ein eigener Charakter ist eine eigene `MotionScheme`-Implementierung (sechs Funktionen). Compose folgt der Animationsskala des Systems: „Animationen entfernen“ lässt alles springen, eine eigene Abfrage ist nur für Ersatzdarstellungen nötig. Weitere Werkzeuge: `SharedTransitionLayout` (Liste zu Detail), `AnimatedContent`, `Modifier.animateItem()`, `updateTransition`, `Animatable` mit `animateDecay` für Gesten, `PredictiveBackHandler`. Haptik: `LocalHapticFeedback.current.performHapticFeedback(...)`.

## Web
`transform` und `opacity`, Dauer und Kurve als CSS-Variablen, View Transitions für Ansichtswechsel, Druckrückmeldung über `:active`. Jede Bewegung hat eine Regel unter `@media (prefers-reduced-motion: reduce)`; `scroll-behavior: smooth` und `behavior: 'smooth'` gehören dazu.

## Reduzierte Bewegung
Nicht alles abschalten: Verschiebung, Zoom und Parallaxe durch Überblenden ersetzen, Endlosbewegung anhalten, Information und Haptik behalten.

## Prüfen
Auf einem Gerät oder in der Vorschau: jede Zeile des Bewegungsplans auslösen, mitten in der Bewegung erneut auslösen (kein Sprung), mit reduzierter Bewegung wiederholen. Nicht Gesehenes als ungeprüft nennen.

## Sinne: Haptik und Ton
Haptik ist Teil des Bewegungsplans, in drei Stufen und zeitgleich mit dem sichtbaren Ereignis: **leicht** (Auswahl, Raste) · **mittel** (Handlung ausgeführt, Einrasten) · **kräftig** (abgeschlossen, Warnung). iOS `.sensoryFeedback(.selection/.impact/.success)`, Android `HapticFeedbackType` bzw. `HapticFeedbackConstants`.
Ton ist ein Vorschlag, nie Voraussetzung: höchstens zwei oder drei eigene kurze Klänge für Schlüsselmomente, passend zur Welt der Funktion, abschaltbar, achtet Stummschaltung; keine Töne bei Routine-Tipps.
