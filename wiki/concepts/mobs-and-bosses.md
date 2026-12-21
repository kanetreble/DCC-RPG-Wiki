---
title: Mobs & Bosses
aliases: [Mobs, Bosses, stat blocks]
type: concept
created: 2026-12-20
updated: 2026-12-21
tags: [dcc-rpg, gamemastering, bestiary]
sources: [carl_rpg_core_rulebook_digital_hi-res_watermarked.md, gamemasters_toolkit_digital_hi-res_watermarked.md, "The Butcher's Masquerade_ Dunge - Matt Dinniman.epub", "The Eye of the Bedlam Bride - Matt Dinniman.epub", "This Inevitable Ruin_ Dungeon C - Matt Dinniman.epub", "A Parade of Horribles_ Dungeon - Matt Dinniman.epub"]
---

# Mobs & Bosses

## Mobs

The dungeon's rank-and-file monsters. **Low-quality Mobs** get 1 Move + 1 Action per round (usually an Attack split across crawlers in range); **high-quality Mobs** (Elites, Bosses) get 1 Action *per crawler* each round. Mobs target by greatest threat, proximity, item/effect provocation, or randomness.

**Stat block format**: Level, Surprise, Evade, Move, DR, the five [[five-core-stats]] with mods, and attacks written as `to-hit = N+F` (N + Floor Number) with damage dice + Stat Mod, range, and Evade-fail effects (e.g. Sepsis or Poisoned Debuffs).

### Stat-Block Anatomy (p. 267, every field)

| Line | Field | Meaning |
|------|-------|---------|
| 1 | **Name; type; size** | The creature's announced name, type line (e.g. *Mob; Large (5), Mutated*), size category with its level equivalent |
| 2 | **Health Bars** | The creature's HB as a percentage row (e.g. `2 / 2 / 2` = Full / Bloodied / Bloodied-1). Track on scratch paper; tell players the percentage remaining |
| 3 | **Level · Surprise · Evade · Move · DR** | Level = difficulty tier; Surprise = difficulty of crawler Stealth/Ambush checks against it (a pre-written INT-Opposed Check); Evade = target number for crawler Evade checks against this creature's attacks; Move = its movement value; DR = Damage Resistance subtracted from every incoming damage value |
| 4 | **Stats** | The five core [[five-core-stats]] with character-level mods in parentheses: STr, INT, CON, DEx, CHA |
| 5 | **Attacks** | `to-hit = N+F` (N + Floor Number), damage dice + Stat Mod, damage type, range. Fail effects in italics below, *in addition to* the universal Major Fail (extra damage equal to the Floor Number) and Critical Fail (double damage) |
| 6 | **Notes** | Special rules, vulnerabilities, flavour — often echoing the AI's announcement text |

The "+F" suffix means **add the current Floor Number** when running the stat block on that floor.

**Mob Advantage/Disadvantage** — the GM doesn't roll: Advantage adds +5 to the Mob's Difficulty, Disadvantage −5; a Disadvantaged Attack grants the target a free Evade Check.

### Sample Mobs (Bogbricks Neighborhood)

- **Gobblin' Gators** (Level 2) — half-size gators with full-size mouths; Bite/Tail Thrash; Sepsis and Take Down on Evade Major Fail; swim double speed.
- **Gnawtria** (Level 3) — possum-beaver with blood-red armor-piercing teeth; Poisoned on fail.
- **Rayzers** (Level 3) — floating stingrays with eyestalks; magic missiles, poison sting (The Taint), wall-cling and flight; ambush patience up to 60 hours.
- **Riff Roughers** (Level 4) — coatimundi-headed pirate swordsmen; acid breath cone; Cutlass.
- **Scat Thugs / Trash Princesses** (Level 3) — raccoon-headed thieves; spear and Scat Pellet (Stank Rot); Thief (pickpocket on adjacent Major Fail) and Trapper abilities.

### Sample Stat Blocks from Chapters 7–9 (verbatim format, p. 267)

- **Brain Boiler** (Mob; Medium (4), Beastly — Over City, Level 10) — Surprise 20+F, Evade 21+F, Move 30+S, DR 2; STr 3+2, INT 2+1, CON 3+2, DEx 8+3, CHA 1+1. *Tail Slap:* 21+F, 1d8+3 Bludgeoning, 10ft; Major Fail knocks target Prone. *Notes:* thick skull grants +2 DR vs ranged attacks; brain exposed during Tail Slap — a called shot to the head that round deals double damage.
- **Bugaboo** (Mob; Medium (4), Insectile — Over City, Level 12) — Surprise 22+F, Evade 23+F, Move 40+S, DR 3; STr 4+2, INT 1+1, CON 4+2, DEx 9+3, CHA 2+1. *Pincer Snap:* 23+F, 1d10+4 Slashing, 5ft; Major Fail catches a weapon/shield — Standard Success STR check to wrench free. *Notes:* territorial nest-guarder; won't leave its nest radius even to chase — crawl into it and fight on your terms.
- **Village Guard** (Mob; Large (5), Humanoid — Iron Tangle, Level 15) — Surprise 25+F, Evade 24+F, Move 25, DR 4; STr 5+2, INT 3+1, CON 5+2, DEx 4+2, CHA 3+1. *Spear Thrust:* 24+F, 1d8+5 Piercing, 10ft; Major Fail adds 1d4 sweep damage. *Notes:* fights in formation — two or more Guards adjacent to the same target each gain +1 to hit; isolated Guards lose it.
- **Grulke** (Mob; Large (5), Humanoid — Iron Tangle, Level 18) — Surprise 27+F, Evade 26+F, Move 30, DR 5; STr 7+3, INT 2+1, CON 6+2, DEx 5+2, CHA 1+1. *Club Slam:* 26+F, 2d6+7 Bludgeoning, 5ft; Major Fail knocks target back 10ft + Dazed 1 round. *Notes:* enforcers of the Tangled Branches — slow, dumb, devastating in corridors where crawlers can't manoeuvre around them.
- **City Elf** (Mob; Small (2), Humanoid — Over City, Level 25) — Surprise 30+F, Evade 28+F, Move 35+S, DR 3; STr 2+1, INT 6+3, CON 3+2, DEx 7+3, CHA 5+2. *Shortbow:* 28+F, 1d6+3 Piercing, 60ft; Major Fail inflicts Bleeding (1d2/round until healed). *Notes:* fights from elevated positions, retreats in melee; killing one alerts the nearest 201st Security Group patrol within 1 round.
- **Skyfowl** (Mob; Medium (4), Beastly — Over City, Level 28) — Surprise 32+F, Evade 30+F, Move 50+S, DR 4; STr 4+2, INT 2+1, CON 5+2, DEx 8+3, CHA 3+1. *Dive Bomb:* 30+F, 2d6+4 Bludgeoning, 100ft dive; Major Fail knocks target Prone beneath it. *Notes:* only attacks from altitude — ground the birds or take the nests and the attack is neutralised; eggs are a popular saferoom ingredient.
- **Death-Roller** (Mob; Medium (4), Beastly — Bubbles, Level 30) — Surprise 33+F, Evade 31+F, Move 45+S, DR 5; STr 5+2, INT 1+1, CON 5+2, DEx 7+3, CHA 2+1. *Rolling Charge:* 31+F, 2d8+5 Bludgeoning, 30ft straight-line charge; Major Fail adds 1d6 trample damage. *Notes:* can't turn while rolling — step aside and it charges past, exposing its soft underbelly to attacks of opportunity.
- **Crocodilian Clawpad** (Mob; Large (5), Beastly — Bubbles, Level 20) — Surprise 29+F, Evade 27+F, Move 20, DR 6; STr 6+3, INT 1+1, CON 6+2, DEx 3+2, CHA 1+1. *Claw Rake:* 27+F, 1d10+6 Slashing, 5ft; Major Fail inflicts Maimed (−2 DEx checks) until healed. *Notes:* buries itself under sand and marsh water — the ground before an attack often looks undisturbed. It isn't.
- **Lutin Priest** (Mob; Medium (4), Humanoid — Bubbles, Level 16) — Surprise 26+F, Evade 22+F, Move 25, DR 2; STr 2+1, INT 7+3, CON 3+2, DEx 4+2, CHA 6+3. *Curved Blade:* 22+F, 1d6+2 Slashing, 5ft; Major Fail inflicts Enfeebled (−2 STR checks) 1 minute. *Notes:* casts *Bless* on allied Lutins within 30ft and *Bane* on the highest-CHA crawler before combat; flees at Bloodied, heals at Full.
- **Bounty Hunter** (Mob; Medium (4), Humanoid — Iron Tangle, Level 22) — Surprise 31+F, Evade 29+F, Move 30, DR 4; STr 4+2, INT 4+2, CON 4+2, DEx 6+3, CHA 3+1. *Twin Pistols:* 29+F, 1d8+3 Piercing, 40ft (two shots); Major Fail lands both for combined damage. *Notes:* tracks one marked target across a whole floor; never forgets a crawler who escaped it once.

## Bosses

Tiered by scope, each granting Levels on kill and a tier-matched Boss Box + map:

| Boss tier | Levels | Boss Box |
|---|---|---|
| Neighborhood Boss | 1 | Bronze |
| Borough Boss | 2 | Silver |
| City Boss | 3 | Gold |
| Province Boss | 4 | Platinum |
| Country Boss | 5 | Legendary |
| Floor Boss | 6 | Celestial |

Boss Severity (Table 50) maps size to level: Tiny 1, Small 2, Medium 3–4, Large 5, Huge 6, Gargantuan 7–8, Colossal 8+.

Notable bosses: Grimaldi (Level 85 City Boss, Over City), Heather the Bear, the Station Mimics (Iron Tangle), Shamus Chaindrive (Borough Boss), Lusca (Level 82 City Boss, Bubbles), the Ball of Swine (First Floor Borough Boss), the Hide-Hitter Crib Daddy.

## Create Your Own Mob / Boss (p. 270)

Step-by-step procedure:

1. **Name it** — give the mob a name the System AI would announce; flavour is half the stat block.
2. **Pick Size and Type** — Size sets the level band (Table 50); Type is a flavour tag (Beastly, Humanoid, Monstrous, Aberration, Plant, Mimic, Sasquatch, Killer Whale…).
3. **Set the Level** from the Size column, or from Table 51 for Mobs: Tiny 1, Small 2, Medium 3, Large 4, Huge 5, Gargantuan 6, Colossal 7, Gargantuan/Colossal (Boss) 8+.
4. **Assign Health Bars** — Mobs 1–3 HB; Bosses 2–4 HB. Write them as the percentage row (Full / Bloodied / Bloodied-1).
5. **Set Surprise and Evade** — Surprise ≈ 10–13 + Floor Number; Evade ≈ 12–15 + Floor Number. Bigger/scarier = higher Evade.
6. **Set Move** (typically 15–30 ft; fast mobs higher) **and DR** (typically 1–3; bosses more).
7. **Distribute the five stats** — Mobs are low across the board (1–3); Bosses have at least one stat above 4. Match stats to attack style (STR melee bruisers, DEX skirmishers, INT casters/trap-makers).
8. **Write 1–3 attacks** with to-hit difficulty, damage dice (1d6–2d8 + stat mod), type, range, and a fail effect in italics.
9. **Add Notes** — one vulnerability, one gimmick, one flavour hook; the best notes reward clever crawler play (see Bad Llama below).
10. **Playtest against Table 49** (Adversary Power, [[gamemastering]]) and adjust numbers, not flavour.

## Elites

Powerful one-of-a-kind NPCs — the non-Boss, non-divine hero type. They appear as normal NPCs on the minimap until met, then show a black cross. "Where there's one elite, there's usually more."

## Rival Crawlers

GM-facing adversaries who compete with the party for the leaderboard, sponsors, and viewer affection (Threat Appendix; e.g. Quan Ch's kill-sniping). Running them: treat PC actions involving rivals as Unopposed, Difficulty 12 (First Floor) or 14 (Second Floor), ±5 for expertise/weakness — see [[gamemastering]]. Statted rivals include **Bruiser** (Level 5 crawler, STR 6+3, "Pointy Stick" 13+F for 2d8+3 Piercing — "these schmucks just keep dying") and **Wise-Guy** (Level 5, INT 6+3/CHA 5+2, Magic Missile Spell 13+F for 2d4+3 Force — "they think they're hot shit in a champagne glass").

## Threat Appendix (GM's Campaign Toolkit)

Full stat blocks for monsters *outside* Neighborhoods (like Janitor Mobs) and for recreating scenes from Carl and Donut's story.

### First Floor Mobs

- **Bad Llama** (Level 3, Large) — Lava Spit (30ft, Burning Debuff); *Bad Reflux*: the lava pouch in its throat can be targeted (attacks +2 Evade that round); rupturing it kills the Llama and sets its corpse aflame.
- **Goblin** (Level 2, Petite) — Club with *Pineapple Club* (+1d4, falls off after 3+ HB slots of damage); *Spunk*: melee removes only 1 HB slot per hit unless Amazing Success or better, +1 damage below full Health.
- **Goblin Engineer** (Level 3) — Metal Shard (Stiff Legs Debuff); *Pilot*: builds single-seat scrap vehicles in an hour; unattended boiler relief valves may explode.
- **Goblin Bomb Bard** (Level 5, DEX 10+4) — Bomb/Dynamite with *Unstable Bombs* (roll d20 for how far the bomb travels before exploding); *Explosive Demise*: dies in a 2d8+F blast.
- **Goblin Shamanka** (Level 7, INT 10+4) — Agony Missile (Psychic; Blood Trail/Woozy/Stunned); *Revenge*: enchanted vehicles direct explosion damage at whoever destroyed them.
- **Rat** (Level 1, Tiny) — the First Floor **Janitor Mob**; eats corpses, attacks when provoked or hungry; Poison Debuff on Bite fail.
- **Rot Stickers** (Level 1) — attach to a target and share its space; *Explode* only works while attached; killing the attached sticker hurts the attacker on a fail.
- **Scatterers** (Level 1–4) — wall/ceiling walkers; Spit inflicts The Taint; Hissing Scatterers get Leaping Kick (15ft charge); Brood Guardians give adjacent Scatterers +3 Evade (*Guardian*) and double their Stat Mod to damage in round one (*Riled Up*).

### Second Floor Mobs

- **Brindle Grub** (Level 2, CON 7+3) — the Second Floor **Janitor Mob**: the System AI spawns 1–15 per entity death, capped at 5,000 per quarter; *Overcrowding* (up to 5 share a space; moving through needs a DEX check vs 4 × count or you crush one and spawn more). Eats enough corpses → **Cow-Tailed Brindle Grub** (Level 3, Sting) → pupa 10 hours (+2 DR, can't attack; killing the pupa prevents the next form) → **Brindled Vespa** (Level 8, flight, Acid Goo; *Fragile Wings*: wings targetable at −2, losing HB slots removes Flight and Acid Goo).
- **Kobold** (Level 3) — *Pack Defense*: adjacent pairs form a spear phalanx giving one free Attack per pair. **Kobold Rider** (Level 5) rides Danger Dingoes; lance only while mounted; Capnocytophaga Debuff. **Danger Dingo** (Level 5) — Rabies, Ravage (+20ft straight-line run adds +1d6), *Good Impressions*: an injured Dingo may go non-hostile if healed/fed or played music from metal bands it likes.
- **Rage Elemental** (Level 93!, Colossal, STR 136+7, DR 13) — the bathroom-rule punishment pulled from the 13th floor: immune to non-magical physical damage, *Reverse Gravity* (creatures fall the wrong way, 1d6 per 10ft), Roar paralyzes, *Reincarnation* (revives once per soul claimed), dissipates after 666 souls.
- **Troglodytes** — Basher (Level 6, Venom Spit, *Slimed!* Queasy Debuff on Amazing Success attacks), Pygmy (Level 2, *Dine and Dash* hit-and-run venom packs), Virtuoso (Level 4, Tongue Whip with *Got Your Tongue* Wrasslin' interrupt and *Tongue of War* pull).

### First Floor Bosses

- **Ball of Swine** (Borough Boss, Level 15, Colossal Amalgamation) — a 15-foot rolling ball of 30 Tusking Knights (Level 4) and 30 Tusking Courtesans (Level 5), magic-joined, "bondage-loving." *Constant Momentum* (instant direction changes), *Snagged* (three successful skill checks from different crawlers stop it; then attacks against it gain Advantage). Below half Health it unravels: 60 disoriented individual Tusking Mobs (0 DR, 2 HB slots each) must be killed to finish it.
- **The Hoarder** (Neighborhood Boss, Level 7) — abandoned humanoid guarding her garbage in the Scatterer Neighborhood; *Infested*: Hissing Scatterers or Brood Guardians emerge from her mouth each round (+4 Evade while emerging); killing all emerging Scatterers in a round kills her by choking her on the corpses trying to emerge behind them.
- **Prosperity Prophet** (City Boss, Level 23, Undead) — a Seraphian Vampire grifter swindling his coven-gregation; Sleep Spell (Unconscious), Drain Blood (heals 1 HB slot per round; victims who perish rise as Undead Minions using the Pack Rat stat block with Necrotic damage), Flight. *Money Grubbing*: throwing gold stops him — loses one Action per 100 gold thrown.

### Second Floor Bosses

- **Beloved Mimic** (City Boss, Level 25, Colossal Aberration, Move 5 — rooted in place) — *Heartstrings*: psychically mimics whomever the observer loves most; Mesmerized crawlers can't attack it and must Step toward it (INT check to break). Bite inflicts Swallowed (acid damage each round; attacks from inside hit with Disadvantage but the Mimic has no DR against them, and Slashing deals ×2). Psionic Strike causes Mental Scarring (−1 INT mod).
- **Krakaren Clone** (Neighborhood Boss, Level 10, Gargantuan) — pink tentacles of screaming mouths; Spit Spray inflicts The Taint; *Pyramid Pitch* forces the target to spend their next Action attacking an ally; killed clones are replaced two-for-one by Krakaren Prime. *Bad Hair Day*: Amazing Success clears all Held Debuffs. Strict no-vax zone (Vigorous Measles).
- **The Juicer** (Neighborhood Boss, Level 9) — gym-bro/Troglodyte hybrid with Troglodyte spotters; Fiery Weight exploding barbells; *Get Your Blood Pumping*: −2 DR vs edged weapons, and crawlers may attack with Disadvantage to target his veins (Blood Trail Debuff).
- **Rakish Werehound Shocker** (Borough Boss, Level 19) — all-black-suited Soho alpha; Bite inflicts Lycanthropy (crawler becomes a Werehound next night); Headbutt can Charmed (spend an Action healing the Boss); *Savagely Sexy*: double Str mod damage to cats, royalty, and women 40+; **silver weapons do ×2 damage, bypass DR, and apply The Taint**.
- **Ralph the Frenzied Gerbil** (Neighborhood Boss, Level 11, Tiny!) — champion pit fighter claiming his kin "claimed over 200 million human lives" with the Black Death; *Cuteness Appeal*: INT/CHA check vs 14+F or Disadvantage on all attacks in round one; *Hatred of Humans*: +5 damage vs humans; Frenzied (20ft Step); eaten by a Dingo, he kills his way out in two Actions with Advantage against him.

## In the Novels (Books 5-8)

Bosses and mobs the novels add to the bestiary:

- **Queen Imogen** (Book 5) — High Elf Cleric Sorceress, **Level 145 Country Boss**; a terrified little girl afraid of weakness, ruled by her soul-crystal pendant; plans to zero out the top crawlers at the Masquerade. Dies when Prepotente smashes a potion in her face. Boss music: AC/DC's "Thunderstruck." → [[queen-imogen]]
- **The Bedlam Bride / Reaper Spider** (Books 6-7) — **Level 140 City Boss demi-god**; The Screamer / Shi Maria / The Widow Endless; eats Samantha. → [[bedlam-bride]]
- **Prison Pocket** (Book 8) — Macropus Dominus, **Level 170 Province Boss** gatekeeper of the tenth floor; male marsupials whose pouches starved their joeys; caustic pouch oil. "Your vehicle or mount may not pass past this area until the boss is dead or defeated." → [[prison-pocket]], [[party-foul]]
- **Krakaren Prime** (Book 8) — the mob atop the arena tree on the eleventh floor; banished to the Nothing. → [[krakaren-prime]]
- **Scolopendra** (Book 7-8) — the Dungeon Boss; wakes when the Nothing breaks; the eleventh-floor boss battle. Her nine-tier attack created the Over City's poison land and turned Kiwi into a dinosaur.
- **Vrah** (Books 5-6) — mantis hive warrior/hunter; beheads crawlers and mounts heads on her carapace; death count in the thousands. → [[vrah]]
- **Diwata** (Book 5) — Level 250 Immortal cage-fight team; see [[diwata]].
- **The crawlers' own Levels** (Book 5) — Carl level 63, Katia 60, Donut 55 after the Butchering; Carl levels 55-56 during Vengeance of the Daughter.

## Related

- [[scolopendra]]
- [[queen-imogen]]
- [[prison-pocket]]
- [[party-foul]]
- [[krakaren-prime]]
- [[bedlam-bride]]
- [[combat]] — how Mobs act in rounds
- [[grinding]] — farming low-Level Mobs
- [[tutorial-floors]] — the floors these stat blocks populate
- [[over-city]], [[iron-tangle]], [[the-bubbles]] — floor-specific bosses
- [[gamemastering]] — running encounters
- [[popularity]] — Boss kills as viewer events
- [[gamemasters-toolkit]] — source material
- [[carl-rpg-core-rulebook]] — source material
- [[world-dungeon]] — the setting

- [[floor-neighborhoods-and-quests]]
- [[iron-tangle]]
- [[the-bubbles]]
- [[sample-adversaries]]
- [[novel-5-the-butchers-masquerade]], [[novel-6-the-eye-of-the-bedlam-bride]], [[novel-7-this-inevitable-ruin]], [[novel-8-a-parade-of-horribles]] — novel source pages
- [[grull]]
- [[langley]]
- [[lucia-mar]]
- [[novel-1-dungeon-crawler-carl]]
- [[novel-2-carls-doomsday-scenario]]
- [[novel-3-the-dungeon-anarchists-cookbook]]
- [[novel-4-the-gate-of-the-feral-gods]]
- [[orthrus]]
- [[overview]]
- [[royal-court]]
- [[five-core-stats]]
