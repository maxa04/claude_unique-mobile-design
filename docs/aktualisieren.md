# Aktualisieren

Eine neue Version kommt nicht von selbst an, solange du Auto-Update nicht einschaltest. Lokale Installation und claude.ai-Konto werden getrennt aktualisiert.

| Wo du arbeitest | So aktualisierst du | Automatisch |
| --- | --- | --- |
| Terminal | die beiden Befehle unten | `/plugin` → **Marketplaces** → Marketplace wählen → Auto-Update einschalten |
| Desktop-App, lokale Sitzung | dieselben Befehle in einem Terminal auf deinem Rechner | wie im Terminal |
| Desktop-App oder claude.ai/code, Cloud-Sitzung | [claude.ai/customize/plugins](https://claude.ai/customize/plugins) → beim Marketplace **Check for updates** | dort **Sync automatically** einschalten |

```bash
claude plugin marketplace update unique-mobile-design-local
```

```bash
claude plugin update unique-mobile-design@unique-mobile-design-local
```

Danach immer **eine neue Sitzung starten**. Im Terminal reicht auch `/reload-plugins`. Welche Version installiert ist, zeigt `claude plugin list`.

Die Dokumentation beschreibt keinen Knopf zum Aktualisieren in der Desktop-App für lokale Sitzungen, deshalb der Weg über das Terminal.
