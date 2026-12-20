---
title: Combat
aliases: [Combat rules, combat rounds]
type: concept
created: 2026-12-20
updated: 2026-12-21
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

## Health Menu

The **Health Menu** (accessible whenever the HUD is) is an extensive pie chart showing the Health Bar, Mana, Buffs & Debuffs, and Injuries; it can be drilled down for affected areas and healing explanations. If damage is severe enough, the whole pie chart may blink red.

- **Health Bar** — every creature has one; each of a crawler's **10 slots** holds their **CON Mod** as its value (Mobs may have fewer, Bosses/Elites/some NPCs more). Damage below one slot's value is lost; mark slots right-to-left (green to red) with a pencil in the slot's upper-right triangle.
- **Damage types** — physical (Bludgeoning, Piercing, Slashing) and elemental (Acid, Electric, Fire, Force, Holy, Ice, Necrotic, Poison, Psychic, Sonic); types have no effect alone but drive Resistance, Vulnerability, and Immunity. Resolution order: **DR first** (all damage), then **Elemental Resistance** (half of that type), then **Vulnerability** (double), then **Immunity** (zero, including extra effects). Multi-type attacks split damage evenly; resistances apply per portion.
- **Dying Debuff** — at 0%: no Actions, Move, speech, or HUD; rounds remaining = CON Mod, decremented at Clean Up and whenever damage would be taken; healing to ≥ 10% saves them. Mobs die instantly at 0%. Healing a Dying crawler in Step 4 of the same round restores their remaining Actions.
- **Fatigued Debuff** — **−1 penalty on all Checks and Move halved**; *stackable*; lasts until the end of a long rest. Gained from hunger/thirst (each 30-hour day without food or water: Survival Check or lose 3 HB slots + a Fatigue stack).
- **Injuries** — a special Debuff from significant damage: **Minor Injury** (−2 to all Checks; cured by a short rest) or **Major Injury** (−5 to all Checks; cured by a long rest). Suffering the same severity twice makes it **Long-Term** (long rest / full 30-hour day's rest respectively). Potent later-floor magic or high-tier loot boxes can accelerate recovery.
- **Resting tiers** — **Short Rest (2h)**: 5 HB slots + half total Mana (rounded down). **Long Rest (8h)**: full Health and Mana, removes all Fatigued. **Full Day's Rest (30h)**: required for long-term injuries. **Mending**: every full hour outside combat restores 1 HB slot + 5 Mana.
- **Healing** — always counted in slots, never calculated: the Heal Spell restores 20% (2 slots); spells/items state slots or percentages.
- **Buffs** — positive effects from potions, Spells, and gear. *Internal Buffs* apply constantly (e.g. Invisible, Iron Skin Potion doubling DR, Rooted in Place). *External Buffs* activate on a trigger (Damage Reflection, Resistances & Immunities, Safe Fall) — **Rule of Three**: max three active External Buffs, chosen at the start of the crawling day, swappable at a short rest.
- **Debuffs** — unlimited in number; no repeats unless *Stackable* (Fatigued, Blood Trail, Poisoned). On Mobs/NPCs (GMs never roll d20): damage Debuffs tick at end of round; Disadvantage becomes −5 Difficulty plus a free Evade Check. A damage Debuff dropping a crawler to 0% allows a free CON Check vs 10 + Floor to end it. Debuff damage bypasses DR but not other Resistances/Immunities. Notable entries: Blinded, Burned (1d10+F/round), Drowning (1d6+F/round), Enraged (Attack/Move only), Held (Advantage against you), Muted, Paralyzed, Poisoned (1d8+F/round, stackable), Shit-Faced (Disadvantage on all Checks), Shocked, Sepsis, Staggered, Stiff Legs, Stunned, Take Down (prone, Advantage against you), Terrified, The Taint (no healing), Woozy (no DEX Mod on Attack/Evade).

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

- [[equipment]]
- [[spells]]
- [[vehicles]]
