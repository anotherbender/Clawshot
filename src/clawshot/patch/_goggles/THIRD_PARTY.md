# Goggles of Truth adaptations

Source: [Goggles of Truth by AbyssDragonModding](https://github.com/AbyssDragonModding/Goggles-of-Truth),
commit `523487f37adf5637c28786c752d5124e5865d06e` (0.8.3), Apache License 2.0.
The full upstream licence is [LICENSE.txt](LICENSE.txt); root [NOTICE](../../../../NOTICE) maps
adapted source files and describes Clawshot's changes. Modified source files carry changed-file notices.
The selected upstream files provide no author-specific copyright line; the licence appendix's
`Copyright [yyyy] [name of copyright owner]` is an example, not an attribution to invent.

## Freestanding rupees

The native-rupee adapter follows `src/game/world.zig` (`stageKind`, `scrub_drop_flag`, `scanStages`)
and `src/generator/patches.zig` (`patchActor`): select only green, blue, red and purple placed rupees,
exclude the three scrub-gated drops, retain each placement Hash and every copy, and replace its pickup
actor rather than add a second grant. Clawshot adds strict source, saved-flag, copy and script validation
and uses its own BYML and guarded output writer. Native pickup actors retain their own lifecycle.

The upstream freestanding-rupee guide credits this scan and world-pickup behavior to Goggles of Truth.
The native-only adapter does not port the upstream `$parent` resolver, parameter merge, PouchActorInfo
fallback, key-item, token or shop builders. Those routines are credited to Mozencaz / OotrR in upstream
`THIRD_PARTY.md`; they are not included here. Any later reuse of those routines must preserve their
copyright and full MIT permission notice as well as the Apache licence. Unrelated vendored libraries,
private guides and game data are not part of this adaptation.
