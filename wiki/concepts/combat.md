---
title: Combat
aliases: [Combat rules, combat rounds]
type: concept
created: 2026-12-20
updated: 2026-12-20
tags: [dcc-rpg, mechanics, combat]
sources: [carl_rpg_core_rulebook_digital_hi-res_watermarked.md]
---

# Combat

## Before Combat

Establish location (terrain features, obvious threats) and surprise. Mobs normally act first; crawlers using Stealth or Ambush to surprise foes gain **one free Action** before the round begins. Maps are optional — square/hex grids (1 inch = 5 ft) or theater-of-the-mind both work; vehicles use 1 inch = 50 ft.

## Round Structure

1. **Mob Action Declaration** — GM announces Mob movement, Actions, and targets. Low-quality Mobs get 1 Move + 1 Action (usually an Attack split across crawlers in range); Elites and Bosses get 1 Action *per crawler* each round.
2. **Crawler Reaction Phase** — Interrupt Actions:
   - **Evade** — separate Evade Check against each incoming Attack (Difficulty = the Mob's Attack value); successful Evade of an Area Attack halves its damage.
   - **Intervene** — roll 1d6 and add it to another crawler's announced result (any d20 Check except Stat Checks); best used to rescue Near Miss Fails.
   - **Catcher** — take the hit for an adjacent ally (cannot Evade that Attack).
   - **Healing** — pre-emptively heal via a healing-trait Spell or item.
   - **Taunt** — INT-opposed Skill Check to redraw a Mob's targeting.
3. **Mob Action Resolution** — GM rolls Mob damage + Stat Mod; crawlers apply Damage Resistance before marking the Health Bar.
4. **Crawler Action Phase** — remaining Actions in any order (no initiative). **Attack**: 1d20 + Skill Rank + Stat Mod vs the Mob's Evade (10 + DEX Mod + Floor). Melee uses STR; ranged uses DEX (Disadvantage within enemy melee reach); Spells use INT and cost Mana. Area Attacks (Blast/Burst) roll once and damage everything in the area, including allies; splash zones deal half damage; Evading halves again.
5. **Clean Up** — end-of-round effects; Actions reset.

## Health Bar & Dying

Damage fills HB slots right-to-left; leftover damage below one slot's value is lost. At 0%: the **Dying Debuff** — no Actions, Move, speech, or HUD; the crawler dies after a number of rounds equal to CON (decremented on damage and at Clean Up). Healing to at least 10% saves them. Mobs die instantly at 0%.

## Healing & Rest

- **Spells/items** — the Heal Spell (learned on entering the dungeon) restores 20% Health (2 slots); healing is always counted in slots.
- **Short Rest (2h)** — 5 HB slots + half total Mana.
- **Long Rest (8h)** — full Health and Mana; removes Fatigued.
- **Full Day's Rest (30h)** — required for long-term injuries.
- **Mending** — every full hour outside combat restores 1 HB slot and 5 Mana.

## Related

- [[core-mechanic]] — the underlying roll
- [[five-core-stats]] — CON health, DEX evade, STR/DEX/INT attack Stats
- [[mobs-and-bosses]] — what crawlers fight
- [[crawler-interface]] — the Health Bar display
- [[gamemastering]] — running combat scenes
- [[carl-rpg-core-rulebook]] — source material
- [[crawler-advancement]] — levels and Stat Points
- [[grinding]] — hour-based advancement
- [[crawlers-customization]] — source material

