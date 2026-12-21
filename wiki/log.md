# Wiki Log

> Operation log, newest first.

## [2026-12-21] ingest | Novels 5-8 (subagent sa-1)

- Ingested 4 novel EPUBs: The Butcher's Masquerade (Book 5), The Eye of the Bedlam Bride (Book 6), This Inevitable Ruin (Book 7), A Parade of Horribles (Book 8 — THE PATREON UNEDITED VERSION)
- Created 4 source pages: sources/novel-5-the-butchers-masquerade, novel-6-the-eye-of-the-bedlam-bride, novel-7-this-inevitable-ruin, novel-8-a-parade-of-horribles
- Created ~70 entity pages: major characters (quasar, odette, zev, samantha, signet, vrah, queen-imogen, diwata, ferdinand, juice-box, the-popov-brothers, bomo, mongo, kiwi, tina, miriam-dom, justice-light, porthus, york, akuma, grigori-the-placid, dong-quixote, corcunda, stalwart, baroness-victory, tipid, minus, linus, kapitan-fresh, kiki, chandra, sydnee-iglacía, ripper-wonton, hedy, jamal, pontiff, nester, dwight, dr-metcalf, herot, menerva, prison-pocket, party-foul, krakaren-prime, bedlam-bride, theia, yarilo, li-jun, opiee, epitome-tagg, sneaky-tyler-c, sick-ass-worgo, stockade, architect-houston, nurse-yugoslav, rend, britney, katia-grimm, elie-mcgibbons, lucia-mar, florin-dupont, ifechi, li-na, paulie, vinata, sister-ines, miss-beatrice, mordecai, scolopendra…) plus gods (eileithyia, yemaya, ysalte, downward-spiral, emberus, meatus, harpocrates, gula) and locations/factions/objects (larracos, semeru-dwarves, the-hunting-grounds, the-pineapple-cabaret, prime-minister-glory, scavengers-daughter)
- Updated existing pages with novel material: carl, princess-donut, the-system-ai, notable-crawlers, tutorial-floors, over-city, iron-tangle, the-bubbles; concepts: gods-and-worship, mobs-and-bosses, world-dungeon, popularity, achievements-loot-boxes, interview-shows, dungeon-npcs, crawler-advancement, sponsors, plot-artifacts
- Backlink symmetry pass (scripts/fix-backlinks.py: 252 reverse links added across 52 pages); index.md refreshed (all 144 pages listed); lint clean (0 P0 / 0 P1 / 0 P2)

## [2026-12-21] ingest | Granularity pass — quick-reference completeness (subagent fan-out)

- New catalogue pages: concepts/races (all 30 Races with Size/Stat/Skill bonuses), concepts/classes (10 families + Boring Ol' variants + 42 specializations), concepts/spell-list-attack, concepts/spell-list-heal, concepts/spell-list-passive (full 54-spell split with Rank upgrades), concepts/attack-skills, concepts/utility-skills
- New pages: concepts/character-creation (step-by-step), concepts/traps, entities/sample-adversaries (Threat Appendix stat blocks)
- Deepened: combat (round sequence, complete Actions table, all 27 Debuffs), core-mechanic (all Difficulty formulas), equipment (complete Gear Slots + iconic gear entries), loot, crafting, pets-mounts-minions, vehicles (momentum/ramming), crawler-interface (HUD tables), gods-and-worship (9 deities in full + tiers/tithes/boons), five-core-stats (Stat Mod table, creation, Stat Points), crawler-advancement (5 Level sources), race-and-class (rebuilt as hub + Build System), grinding (complication tables), social-interaction
- Backlink symmetry audit (28 files fixed); index.md and overview.md refreshed

## [2026-12-21] ingest | Deep ingest of all four books (subagent fan-out)

- Core Rulebook: created 15 pages — entities/desperado-club, entities/club-vanquisher, entities/royal-court; concepts/spells, equipment, loot, crafting, pets-mounts-minions, social-interaction, vehicles, sponsors, bard-patronage, plot-artifacts, dungeon-npcs, floor-neighborhoods-and-quests
- Core Rulebook: updated concepts/combat (Health Menu), skills (attack/utility catalogue, Rank Damage Dice), popularity (Top Ten), interview-shows (five sample shows), race-and-class (Tutorial-Floor first steps)
- Starter Set: created entities/tutorial-floors; updated concepts/gamemastering (campaign start, traps, Shadow of Carl and Donut, Players and Problems), mobs-and-bosses (Threat Appendix), crawler-advancement, grinding; deepened all three Starter Set source pages
- Updated index.md and overview.md; lint run

## [2026-12-20] ingest | DCC RPG Starter Set + Core Rulebook (initial full ingest)

- Ingested 4 raw books: carl_rpg_core_rulebook (650pp), atlas-tutorial_floors (36pp), crawlers (48pp), gamemasters_toolkit (162pp)
- Created 4 source pages: carl-rpg-core-rulebook, atlas-tutorial-floors, crawlers-customization, gamemasters-toolkit
- Created 8 entity pages: dungeon-crawler-carl, carl, princess-donut, the-system-ai, over-city, iron-tangle, the-bubbles, notable-crawlers
- Created 14 concept pages: core-mechanic, five-core-stats, skills, crawler-interface, combat, popularity, achievements-loot-boxes, world-dungeon, grinding, race-and-class, gods-and-worship, interview-shows, gamemastering, mobs-and-bosses
- Updated index.md and overview.md; lint run

## [2026-12-20] init | Knowledge base initialised

- Created wiki directory structure (sources/, entities/, concepts/, analyses/, raw/assets/)
- Initialised index.md, log.md, overview.md, conventions.md