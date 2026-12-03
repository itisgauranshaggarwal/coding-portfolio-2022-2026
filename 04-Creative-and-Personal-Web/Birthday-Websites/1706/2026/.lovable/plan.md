# Cute Birthday Greeting for Bhondu Ji

A single-page, highly animated birthday experience built on the existing TanStack Start + Tailwind v4 stack, using Framer Motion (`motion`) for all transitions.

## Scope

Everything lives on the home route (`src/routes/index.tsx`) — no new routes needed. Background music file `musiccc.mp3` goes in `public/` as a placeholder (silent fallback if missing — wrapped in try/catch on `play()`).

## Design tokens (added to `src/styles.css`)

- Soft pastel pink/cream gradient background
- Hot magenta primary (`--hot-pink`) for pill buttons
- Glowing magenta utility for the letter footer
- Playful rounded font: Fredoka (loaded via `<link>` in `__root.tsx` head, registered as `--font-display` in `@theme`)

## File plan

1. `src/routes/index.tsx` — orchestrator: phase state machine + meta tags
2. `src/components/birthday/AmbientBackground.tsx` — pastel gradient + floating hearts/stars/sparkles loop + drifting emoji stickers (🧸 🐱 💖 🍰 ✨ 🎀)
3. `src/components/birthday/CuteCard.tsx` — reusable rounded-3xl white card with bouncing ✨ header and pink glow shadow
4. `src/components/birthday/IntroPhase.tsx` — 4-card sequential intro, AnimatePresence bouncy slide-ins, includes Yes/No buttons on card 3 and auto-advance on card 4
5. `src/components/birthday/EvadingNoButton.tsx` — evading mechanic (onMouseEnter desktop, onTouchStart/onPointerDown for mobile — fires BEFORE click), teleports within safe viewport bounds using `window.innerWidth/Height` minus button size
6. `src/components/birthday/DashboardPhase.tsx` — 5-step action button (Play Music → Decorate → Balloons → Cake → Message), renders Garland, Balloons, Cake, Letter as each step unlocks
7. `src/components/birthday/Garland.tsx` — triangular flag garland dropping from top with spring physics spelling "HAPPY BIRTHDAY"
8. `src/components/birthday/Balloons.tsx` — burst of ~40 pill-shaped balloons (red/teal/pink/gold) floating up with randomized x-drift and duration
9. `src/components/birthday/Cake.tsx` — SVG/illustrated cute cream cake with flickering candle (animated flame opacity/scale loop)
10. `src/components/birthday/Letter.tsx` — fades in, header "Dear Bhondu Ji,", body paragraph, glowing magenta footer line
11. `src/hooks/useAudio.ts` — small wrapper around `HTMLAudioElement` with loop + safe play
12. `public/musiccc.mp3` — placeholder note (user supplies actual file; code tolerates 404)

## State machine

```text
phase: 'intro' | 'dashboard'
introStep: 0..3
dashboardStep: 0..5   // 0=before Play Music, 5=letter visible
noAttempts: number    // grows the Yes button slightly each evade
```

## Evading "No" — both platforms

- Desktop: `onMouseEnter` → teleport.
- Mobile/touch: `onPointerDown` with `event.preventDefault()` and `pointerType !== 'mouse'` → teleport, never fires click.
- Teleport uses `position: fixed` with random `top`/`left` clamped to `[16, viewport - buttonSize - 16]`, animated via Framer Motion spring. Recalculated on `resize`.
- Yes button: gentle `scale` pulse loop, `scale` baseline grows `1 + min(noAttempts * 0.05, 0.4)`.

## Responsiveness

- Cards: `w-[min(92vw,520px)]`, padding scales with breakpoints.
- Balloons/garland sized with `vw` units.
- Evading No button clamped to viewport so it never leaves the screen.
- Letter card scrolls internally on small screens.

## Technical notes

- Framer Motion is already idiomatic for TanStack Start (client-only components, no SSR concerns since this is all in route component body).
- Add `motion` via `bun add motion` if not present.
- Update root `head()` title/description to "Happy Birthday, Bhondu Ji 💖".
- No backend, no Cloud needed.

## Out of scope

- Real audio file (placeholder only; user drops `musiccc.mp3` into `public/`)
- Persistence / analytics
