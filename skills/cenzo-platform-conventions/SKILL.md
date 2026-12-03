---
name: cenzo-platform-conventions
description: Platform idioms for iOS, Android, Windows desktop and the web — navigation patterns, back behaviour, chrome and menus, gestures, sizing units, permission models, keyboard shortcuts, and the levers available per platform (haptics, badges, deep links, tray, hotkeys). Use when shipping cross-platform, choosing a shell, or when an app "feels wrong" on one OS.
version: 1.0
applies_to: ["mobile app", "web", "desktop"]
pairs_with: ["cenzo-navigation-ia", "cenzo-responsive-adaptive", "cenzo-components-patterns", "cenzo-design-systems-tokens"]
---

# Platform Conventions

Users bring **years of muscle memory** to each OS. Fighting it costs comprehension; matching it costs nothing. Share content and design language across platforms; let the **shell, gestures, and system integration** be native.

---

## 1. Compare at a Glance

| Concern | iOS | Android (Material 3) | Windows | Web |
|---|---|---|---|---|
| Unit | pt (44pt min) | dp (48dp min) | px (32px min) | px (44 recommended) |
| Primary nav | bottom tab bar (≤5) | navigation bar → rail → drawer by width | menu bar / nav view | top nav or sidebar |
| Back | top-left chevron + edge swipe | system back gesture/button | in-app breadcrumb/back button | browser back |
| Title | large title collapsing on scroll | top app bar (small/medium/large) | window title + command bar | document title + h1 |
| Actions | right bar button, toolbar at bottom | FAB / top-bar actions | command bar / context menu | inline + toolbar |
| Menus | action sheet (bottom) | bottom sheet / dropdown menu | menu bar, context menu | dropdown, popover |
| Alerts | `UIAlertController` centred | dialog / snackbar | `ContentDialog` centred | modal dialog |
| Toggles | switch (green) | switch (Material) | checkbox/toggle switch | switch |
| Type | SF, Dynamic Type | Roboto, type scale | Segoe UI Variable | system stack |
| Motion | spring, ~0.35s | Material easing, ~0.3s | quick, 150–250ms | 100–300ms |
| Notifications | permission, then Settings | channel-based, per-channel opt-in | toast + Action Center | Notification API (permission) |
| Haptics | full Taptic vocabulary | `HapticFeedback` (limited) | touchpad haptics only | none |

---

## 2. iOS

- Navigation: `UINavigationController` stack, **back chevron top-left**, edge-swipe back — **never** override the swipe.
- Tab bar at the bottom, 2–5 items, labels always, badge optional. Overflow 5th becomes "More" (avoid).
- **Large titles** collapse into the bar on scroll; keep the title, it is wayfinding.
- Modals are sheets by default; full-screen only for immersive or blocking tasks. Swipe-down dismisses — add a grabber and never a "Cancel" that does nothing.
- Dynamic Type: use text styles, never fixed sizes; support up to AX5 (some layouts must reflow).
- Safe areas: top notch/Dynamic Island, bottom home indicator. Respect both.
- Permission prompts: system-owned, once — pre-permission explainer screens are allowed but must not block.
- Context menus via long-press; swipe actions on rows (leading: destructive conventions vary, trailing: delete by default).
- Haptics: success/warning/error notifications, selection on pickers, light impact on toggles. Respect Reduce Motion **and** the lack of a Taptic Engine (iPad).

---

## 3. Android (Material 3)

- **System back is sacred.** Back may close a sheet, then leave the screen, then the app. Predictive back animation is expected on Android 14+.
- Navigation by window size: bottom bar (<600dp) → navigation rail (600–840dp) → permanent drawer (>840dp). Use the canonical breakpoints or the app feels non-native on tablets/foldables.
- Top app bar: small (default), medium/large (scroll-collapsing). Actions top-right; overflow menu for the rest.
- **FAB** for the single most important create action; extended FAB when the label clarifies. Never a FAB for "share" or "delete".
- Bottom sheets (standard/modal) for filters, actions, pickers; drag handle, detents, `Scrim`.
- Snackbars: bottom, 4–10s, one action (Undo), above the FAB. Never for errors requiring action.
- Ripple on every touch target; no custom press states that fight it.
- Edge-to-edge is mandatory on Android 15+: handle insets with `WindowInsets`, not fixed padding.
- Notification **channels**: group by purpose; users disable per channel. Create channels thoughtfully, or disabling one kills a whole category.
- Theming: Material You dynamic colour is optional; if you opt out, still honour light/dark and contrast settings.
- Predictive back, per-app language, and per-app dark mode are platform features — support them rather than reinventing.

---

## 4. Windows / Desktop

- Chrome: title bar, menu/command bar, status area. **A hamburger as primary nav reads as a mobile app** on Windows.
- Command bar / ribbon for frequent actions; context menu on right-click with **keyboard-accessible equivalents for everything**.
- Window management: resizable from 320px; sensible `minWidth`/`minHeight`; restore last window geometry and split position.
- Multi-window: allow multiple instances/tabs where the work is document-based.
- Shortcuts: `Ctrl+Z/Y`, `Ctrl+S`, `Ctrl+F`, `F5`, `Ctrl+Tab`, `Alt+←`. **`Ctrl+W` closes a tab, not the app.**
- `Escape` closes the topmost transient surface only; `Enter` confirms the default button.
- Drag-and-drop into the window (files), and out of it (export). Expected, not optional.
- System tray/menu bar: passive loops only; never the primary interaction surface.
- Notifications: OS toast, top rung only; do not duplicate in-app banners and OS toasts for one event.

**Web (the fourth platform)**

- Browser back/forward must work; use real history entries; don't hijack scroll.
- `⌘K`/`Ctrl+K` command palette, `/` to focus search — conventions users already try.
- Links open in new tabs on `Ctrl`-click; a div-button breaks this and is a hard bug.
- Never disable browser zoom; never `user-select: none` on body text; never block paste in forms.
- `title` reflects the current view; the favicon/status can carry state (unread), cleaned up on unmount.
- Permission prompts from the Notification/Clipboard/Geolocation APIs need a user gesture and an explainer.

---

## 5. Cross-Platform Strategy

| Layer | Share or diverge |
|---|---|
| Brand, colour, type roles | share |
| Content model, IA, copy | share |
| Component visuals | share within reason; match control sizes and idioms |
| Shell/navigation | **diverge** (bottom bar vs rail vs sidebar) |
| Gestures, back, haptics | **diverge** |
| System integration (notifications, permissions, tray, deep links) | **diverge** |
| Loading idioms | mostly share; iOS uses spinners more, Android uses placeholders |

- **One design language, three shells.** A single responsive shell across all platforms is a tell that nobody tested on the device.
- Test on the **actual device** for gestures, safe areas, keyboard behaviour, and text scaling. Simulators miss most of it.

---

## 6. Levers Worth Knowing

| Platform | Lever |
|---|---|
| iOS | Dynamic Type, widgets, Live Activities, App Intents/Siri, share sheet, Handoff, Taptic |
| Android | notification channels, widgets/Glance, deep links + App Links, Quick Settings tiles, predictive back, per-app language |
| Windows | tray + badge, jump lists, global hotkey, taskbar progress, file association, auto-launch |
| Web | URL as state, deep links, share target, PWA install, service-worker offline, tab-title counter, view transitions |

Each of these is a re-entry hook; each also needs an opt-out (see humane mode).

---

## 7. Platform Audit

1. Shell matches the platform (bottom tabs iOS, rail/drawer Android, sidebar/command bar Windows)?
2. Back behaves natively on each: edge swipe (iOS), system back incl. predictive (Android), browser back (web), in-app back (Windows)?
3. Sizes: 44pt iOS, 48dp Android, 32px Windows, targets and hit areas honoured?
4. Safe areas / insets handled; edge-to-edge correct on Android 15+?
5. Type scales with Dynamic Type / system font size / browser zoom?
6. Permissions requested in platform-appropriate order (pre-prompt then system, or on use)?
7. Notifications use the platform model (channels on Android, one OS toast on desktop)?
8. Standard shortcuts implemented; `Escape`/`Enter` semantics correct?
9. Real links are links; `Ctrl`-click works; URL reflects state on web?
10. Widgets/tray/badges used only as passive loops with an off switch?
11. Defaults follow platform (light/dark, language, contrast) rather than forcing brand settings?
12. Verified on a real device per platform?
