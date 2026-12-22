# Wiki Log

> Operation log, newest first.

## [2026-12-22] gods-pages | Eris (new) + Scolopendra theories (subagent sa-1)

- **Created entities/eris.md** — "Eris, goddess of chaos." Occurrence map verified from the EPUBs (97 hits: 1 each in Books 1/3/4/5, **44 in Book 7, 49 in Book 8**). In-text anchors: the Book 7 stat block (Level 250, "lost her sponsor," summoned by battle-field conditions; Book 8's "summoned by \<Error\>"), the Nami/priestess piloting economy, the Chaos Ritual / Bear Witness / Ceremony of Chaos arc, the Book 8 courtship + five-sided coin + swirl tattoo, Akuma's "Eris knows everything. She doesn't count," the Taranis family quarrel ("Our mom is going to be so pissed…"), and "Every exit is an entrance" ahead of the 18th-floor door. Five tagged theories ([T]/[I]): river's laughter, behind the door, chaos as hidden protagonist, feral-vs-sponsor taxonomy-break, gossip-god as family truth-teller.
- **Enhanced entities/scolopendra.md** — added occurrence map (129 hits: B2:5, B4:2, **B5:23, B7:26, B8:67**), a Book 2–8 in-text evidence section (Grimaldi's cataclysm, Tish's note, Holger's damage-reflect version, the elf-castle mosaic "She's dreaming," Mordecai's soul-filter, "Scolopendra Stirs/has awakened," the AI's nine-part quest, "She doesn't know where she is," Sydnee's Eulogist theory, Rosetta's divine trinity), and five tagged theories: dungeon immune system / damage-reflect; divine trinity (Apito + Scolopendra + Scavenger split); conversion-not-kill ("Sexy Scolopendra. Level 1. Crawler #12,953,456"); Eulogist source of the original attack; feral-god taxonomy problem. Sources field extended to all seven epubs she appears in.
- Backlink symmetry pass (fix-backlinks.py: 23 reverse links across 21 pages); index.md updated with the Eris entry; lint clean (0 P0 / 0 P1 / 0 P2).

## [2026-12-21] ingest | Novel series Books 1-8 (subagent fan-out)

- Both halves of Matt Dinniman's novel series ingested in parallel by two subagents (sa-0: Books 1-4; sa-1: Books 5-8) and merged into main. 35 merge conflicts resolved: 19 content conflicts (both sides had expanded the same shared page — resolved by unioning frontmatter and keeping **both** body sections, so every shared page now carries lore from all eight books) and 16 add/add conflicts (both sides had independently written the same character page — resolved by merging into one coherent page covering the character's origin in Books 1-4 and their later arcs in Books 5-8).
- **8 novel source pages**: sources/novel-1-dungeon-crawler-carl, novel-2-carls-doomsday-scenario, novel-3-the-dungeon-anarchists-cookbook, novel-4-the-gate-of-the-feral-gods, novel-5-the-butchers-masquerade, novel-6-the-eye-of-the-bedlam-bride, novel-7-this-inevitable-ruin, novel-8-a-parade-of-horribles — each linking its raw EPUB.
- **~95 novel-era entity pages** created across the series (Book 1: agatha, brandon-an, chris-andrews, lucia-mar, yolanda, imani, maestro, death-watch cast; Books 2-4: mordecai, mordecai's party, emberus, juice-box, hump-town, larracos, ghazi, psamathe, yarilo, winding-box cast; Books 5-8: quasar, odette, zev, samantha, signet, vrah, queen-imogen, diwata, ferdinand, justice-light, herot, menerva, akuma, scolopendra and more). 160 of 162 entity pages now cite at least one novel EPUB.
- **18 existing reference pages refreshed** with novel material (the 19th conflict was index.md): entities carl, iron-tangle, notable-crawlers, over-city, princess-donut, the-bubbles, the-system-ai, tutorial-floors; concepts gods-and-worship, mobs-and-bosses, world-dungeon, popularity, achievements-loot-boxes, interview-shows, dungeon-npcs, crawler-advancement, sponsors, plot-artifacts.
- index.md rebuilt from disk — every one of the 210 pages now listed by category with a one-line summary; overview.md stats recounted (12 raw materials, 12 source summaries, 162 entity pages, 36 concept pages, 0 analyses); backlink symmetry pass run; lint clean.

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