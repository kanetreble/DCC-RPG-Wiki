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

The complete combat procedure: before-combat setup, the two Tables of Actions, the five round steps, attack resolution with every modifier, crawler-vs-crawler fights, movement, and the full Health Menu (Health Bar, damage types, Buffs, all 27 Debuffs, injuries, rest tiers).

## Before combat

- **Establish location** — the GM describes obvious terrain features and threats before the scene starts. Players set positions on a battle map or describe positioning theater-of-the-mind.
- **Determine surprise** — normally Mobs go first. Crawlers using Skills like Stealth and Ambush to surprise foes get **one free Action** before the normal round flow. Only one action, only once, at the start.
- **Maps** — square or hex grids, 1-inch = 5 feet (tabletop standard); vehicles/large scale: 1 inch = 50 feet. Diagonal movement costs the same as orthogonal on square maps.
- **No holding actions or waiting** — crawlers can wait until after another crawler acts, but can't hold an Action or prepare for the next round. Combat is quick; snap decisions.
- Track Actions with tokens, coins, cards, or candy, displayed where everyone (especially the GM) can see them.

## Actions

Every Action taken by a crawler also grants a **Step**: up to 10 feet of free movement. Each crawler gets **two Actions per round**.

### Table 3: Actions

| Action | Summary |
| --- | --- |
| Make a Check | Make a Skill Check or Stat Check to do what you want to do in the scene. |
| Cast a Spell | Choose a Spell or scroll in your Hotlist; roll a Spell Check if it's an Attack. If it's a non-scroll Spell, spend Mana to cast it. |
| Move | Move up to your crawler's Move value (default 20 feet). |
| Help | Aid another crawler's non-combat Skill Check, adding 1d2 (without Skill Ranks) or 1d6 (with Skill Ranks) before the roll. |
| Use a Hotlist Item | Use a prepared consumable item or ready another Hotlist Item. |
| Retrieve | Move an item from Inventory to Hotlist or hand. You cannot use that item during your current Action. |

### Table 4: Combat-specific Actions

| Action | Summary |
| --- | --- |
| Attack | Use a Skill, Spell, or other effect requiring an Attack Skill Check; roll damage if Successful. Drawing or swapping a weapon from the Hotlist is free as part of this Action. |
| Call a Play | Plan an Action for an ally, giving them a bonus when they perform it (see below). |
| Catcher (Interrupt) | Take a hit for an adjacent ally. |
| Evade (Interrupt) | Attempt to avoid Attacks against your crawler this round. |
| Heal (typically Interrupt) | Use a healing-trait Spell or item; also usable as a normal Action inside or outside combat. |
| Intervene (Interrupt) | Add 1d6 to another crawler's Check after they roll. |
| Look for Clues | In a Boss encounter, gain information about a foe or environment. |
| Taunt (Interrupt) | Protect an ally by redirecting a Mob's Attacks to yourself. |

Skills, items, and other sources can grant new Actions beyond these.

## Round structure

A round has five steps. **There is no initiative roll in normal combat** — Mobs announce first, crawlers react, then crawlers act in any order.

### Step 1: Mob Action Declaration

The GM announces Mob movement, which Attacks/Actions they'll use, and whom they target.

- **Low-quality Mobs**: 1 Move Action + 1 other Action per round (usually an Attack, typically dividing Attacks evenly between crawlers in range).
- **High-quality Mobs (Elites, Bosses)**: **1 Action per crawler each round** — even if some crawlers are out of commission or dead.
- **Targeting**: greatest-threat perception, proximity, items/effects that dissuade or enrage (e.g. Fairy-class Mobs vs. a crawler with a Goblin Pass), or randomly.

### Step 2: Crawler Reaction Phase

Interrupt Actions spent before Mob resolution (they count against the two Actions per round):

- **Evade** — roll a **separate Evade Check against each incoming Attack** (three Attacks = three Evade Checks). Difficulty = the Mob's Attack value. Successful Evade of an Area Attack reduces its damage by 50%.
- **Intervene** — roll 1d6 and add it to another crawler's announced result. Any d20 Check except Stat Checks; best for rescuing Near Miss Fails.
- **Catcher** — take the hit for an adjacent ally (use your Step to get into position if needed). The Catcher cannot Evade the Attack they're catching. Requires Ranks in the Catcher Passive Skill.
- **Healing (Interrupt)** — activate a healing-trait Spell or item before the Mob deals damage. Also usable as a normal Action in Step 4.
- **Taunt** — INT-Opposed Taunt Skill Check against a Mob, redirecting its Attacks to the Taunter; then optionally spend an Action to Evade.

### Step 3: Mob Action Resolution

Mobs deal damage to crawlers who failed (or skipped) Evade. GM rolls damage dice + Stat Mod, applies Attack effects (Debuffs, etc.). Crawlers apply **Damage Resistance first**, then mark the Health Bar.

### Step 4: Crawler Action Phase

Remaining Actions, any order, may be intermingled. Both Actions may go to Attack.

**Attack procedure:**
1. **Choose a Target** in range. Melee Weapon Skills: 5 feet; **Reach** Weapons: 10 feet (can't Attack through occupied spaces, but can Attack diagonally through the corner between two spaces if at least one is unoccupied). Ranged weapons/Spells outside max range automatically fail. Spellcasters spend Mana now.
2. **Determine modifiers** — Buffs, Debuffs, target size, cover, environment (see Attack modifiers below).
3. **Make the Attack** — roll **1d20 + Skill Rank + Stat Mod** vs. the Mob's **Evade = 10 + DEX Mod + Floor**. Some Mob Stat Blocks add modifiers.
4. **Roll damage** on a hit — base damage dice from the Skill (higher Ranks add dice; see [[attack-skills]]) + the appropriate Stat Mod, plus any special effects. Unarmed Attacks deal low inherent damage but allow **1 Damage Effect** (e.g. Powerful Strike, Iron Punch) applied after the damage roll. The GM then applies the target's DR and marks its Health Bar.

**Stat usage:** Melee Attacks use **STR** to hit and damage. Physical Ranged Attacks use **DEX** to hit (some add STR to damage, some no bonus). Spell Attacks use **INT** to hit and damage. **Ranged Attacks suffer Disadvantage if made within an enemy's melee reach** (weapons and Spells alike).

**Area of Effect Attacks** (Fireball, Goblin Dynamite, explosives): make one Attack roll against a chosen foe in range; on Success roll damage once and apply full damage to **everything in the area, allies included** (friendly fire!). On Fail, most misfire with no damage — unless a Critical Fail hits the wrong target, or the Attack references Figure 3 (Throwing, Fireball). A victim who Evades an Area Attack takes 50% damage; Evading inside a Splash zone takes only 25% (rounded down). Evade doesn't outrun an explosion, so you can't duck out of the area with a Step.

Area types: **Blast** (outward in all directions from the target/impact), **Burst** (from the caster), **Line** (5-foot-wide line from caster), **Cone** (60-degree arc from caster), **+Splash** (beyond the full-damage area at half damage — "20ft Cone +10ft Splash" = 30ft Cone, first 20ft full damage, last 10ft half).

**Attack modifiers:**
- **Cover** — objects (crates, terrain, cars, low walls) between attacker and target at greater-than-melee range → Attack with **Disadvantage**. Melee-range Attacks unaffected. If the Attack misses, the cover might be destroyed depending on sturdiness.
- **Environmental** — attacking targets in Cover, Darkness, Severe Weather, Shifting Ground, or similar → **Disadvantage**; attacking from high ground or similar environmental help → **Advantage**.
- **Size** (Table 9) — Attack with **Advantage** against targets **4+ size classes larger**; **Disadvantage** against targets 4+ classes smaller. A big dude hitting a little dude with a Disadvantaged Melee Attack due to size **adds their size value to the damage**.

| Size | Size name | Example |
| --- | --- | --- |
| 1 | Tiny | Scatterer, Rat |
| 2 | Small | Cat, Raccoon |
| 3 | Petite | Goblin, Boar |
| 4 | Medium | Human, Wolf |
| 5 | Large | Horse, Mantaur |
| 6 | Huge | Elephant, Rhino |
| 7 | Colossal | Dinosaur, Dragon |
| 8 | Gargantuan | Kaiju |

- **Unseen Attackers** — Advantage on Attack Skill Checks against targets that can't see them (hidden, invisible, behind a smoke cloud); Disadvantage when attacking a target you can't see.

**Mob vs. mob (Table 8):** when Mobs attack each other or Bosses, the GM may simply decide (pick David or Goliath), compare Attack/Evade Stats (better value wins), or roll 1d12: **1** — attacker outright loses/Major Fail, everyone gains Advantage against it until end of round or a Debuff; **2–4** — attacker misses or loses the fight; **5–8** — attacker hits if its relevant Stat is higher than the defender's opposing Stat; **9–11** — attacker hits and deals damage normally or wins; **12** — Amazing Success, bonus damage equal to twice the Floor Number or a similar Buff, or emerges victorious. Mobs attacking each other and missing still consume their Actions — a huge swing in the crawlers' favor.

**Other Step-4 Actions:**
- **Call a Play** — propose an Action for an ally (e.g. attack a specific target). The caller rolls **2d6 keeping the higher** as the Called Play bonus. When the ally performs the Action, the caller adds the bonus to their Skill Check total; if the Check would succeed without it, the bonus goes to the damage roll instead.
- **Intervene** — also available here (not just Step 2).
- **Move** — travel up to Move (20 ft) + a Step.
- **Retrieve** — Inventory → hand/floor/Hotlist; item unusable this Action.
- **Use a Hotlist Item** — consume a Hotlisted potion/scroll or ready another item (weapon swaps are free with Attack).
- **Make a Check** — use a non-Attack Skill in combat (usually free of an Action cost at GM discretion).
- **Look for Clues** — Unopposed Perception/Investigation-style Check in a **Boss** fight (not regular Mobs). Success reveals one useful clue (vulnerabilities, Resistances, dangerous Attacks, effects of killing a leader, countering Debuffs, useful terrain); Amazing Success+ grants extra clues. Can focus on a specific aspect (the Boss's weapon, armor, brooch). If no clue seems useful, the GM may grant Advantage on the next Attack or Evade instead.
- **Healing** — First Aid Skill or other means via Make a Check.
- **Cast a Spell** — non-Attack Spells cost Mana and follow the Spell's instructions; no limit on Spells cast per combat if you have Actions and Mana. Only Hotlisted Spells are ready-to-go; otherwise Retrieve first.

### Step 5: Clean Up

- Apply end-of-round effects (Buffs, Debuffs, Regeneration Skill, etc.) in the order most beneficial to the crawler.
- Determine end of combat: if one side is fully defeated, combat ends; otherwise return to Step 1.

## Crawler vs. crawler

- **Forced attacks**: if a Mob forces a crawler to Attack a party member, the target gets an **Evade Check at no Action cost**.
- **GMC crawlers** (GM-controlled): fight exactly like Mobs.
- **Killing a crawler**: losing the last HB slot → Dying for CON Mod rounds. If a PC lets them die, they gain a **white Player Killer Skull** above their head, identifying them to everyone. Only the crawler delivering the killing blow gets the title (deflecting damage from a third party counts too). The killer has **10 minutes to loot the body** before anyone else can; unopened loot boxes stay bonded to the owner.
- **PvP (optional rule)** — default **off**; the table must agree. If played: **initiative = d20 + DEX** each round (high rolls first, ties attack simultaneously); **1 Action per round**, the second is Evade; the attacker's Attack Skill Check becomes the Difficulty for the victim's Evade Check. A cowardly sneak Attack rolls first-round initiative with Advantage (not a guarantee — Florin vs. Lucia Mar). Betrayal option: retire the betrayer to NPC status and make a new crawler.
- **Rewards for killing crawlers**: first kill → **Silver Savage Box** (or **Gold Savage Box** if the victim was top ten), typically containing Player vs. Player Coupons naming party members (promise of high-tier rewards for killing them) plus a magic item. Savage Boxes can also be awarded for permanently maiming. Killing a top-ten crawler also yields a **Venison Box** with a very large amount of gold — top-ten crawlers have a **bounty** listed on the daily recap show from the Fourth Floor. When a top-ten crawler dies: HUD message "A champion has fallen" (+ "A bounty has been claimed" / "A hunter has claimed a bounty"). Killing crawlers is also a level-up bonanza (see [[crawler-advancement]]).

## Movement

- **Move**: default **20 feet** per Move Action. **Step**: free 10 feet with each Action.
- **Innate movement types** (no Skill Check needed): **Climb** (vertical surfaces at no extra Move — Giant Spiders), **Fly** (air travel; a knocked-unconscious or prone flyer falls), **Swim** (free water travel). Crawlers gain these from magic items or Race/Class on the Third Floor.
- **Travel pace** (Table 5): **Fast** 400 ft/min, 4 miles/hour, 38 miles/day · **Normal** 300 ft/min, 3 miles/hour, 29 miles/day · **Slow** 200 ft/min, 2 miles/hour, 20 miles/day.

## Health Menu

The **Health Menu** (accessible whenever the HUD is) is an extensive pie chart showing **Health Bar, Mana, Buffs & Debuffs, and Injuries**; drill down for affected areas and healing explanations. If damage is severe enough the whole pie chart may blink red.

### Health Bar

- Every creature has an HB. Each of a crawler's **10 slots** holds their **CON Mod** as its value (common Mobs may have fewer; Bosses, Elites, and some NPCs more).
- Apply damage to HB: sum slot values until the total ≥ the damage; **damage that doesn't meet one slot's value is lost**. Mark slots right-to-left (green to red) with a pencil in the slot's upper-right triangle — don't X through the CON Mod.
- Example: 22 damage against 4-value slots → 5 slots lost (20), leftover 2 ignored; HB now 50%.

### Damage types (Table 10)

| Damage type | Rarity | | Damage type | Rarity |
| --- | --- | --- | --- | --- |
| Acid | Uncommon | | Necrotic | Uncommon |
| Bludgeoning | Common | | Piercing | Common |
| Electric | Uncommon | | Poison | Common |
| Fire | Common | | Psychic | Uncommon |
| Force | Uncommon | | Slashing | Common |
| Holy | Uncommon | | Sonic | Uncommon |
| Ice | Uncommon | | | |

Types have no effect alone — they drive Resistance, Vulnerability, and Immunity.

**Resolution order:**
1. **Damage Resistance (DR)** — reduces *all* damage types first.
2. **Elemental Resistance** — half damage of that specific type (e.g. Fire Resistance).
3. **Damage Vulnerability** — double damage of that type.
4. **Damage Immunity** — zero damage, and Immunity also ignores extra effects like Debuffs.

DR and Elemental Resistance come from Armor (natural or worn), Magic, and Buffs. **Multi-type attacks** (e.g. Rank 10+ Magic Missile: Fire and Force) split damage evenly; resistance/immunity to one type applies only to that portion (Immunity to Fire vs. a 20-damage Magic Missile still takes 10 Force).

### 0% Health Bar & Dying

At 0% HB the crawler gains the **Dying Debuff**: no Actions, no Move, no speech, no HUD. They die after a number of rounds equal to their **CON Mod** — decrement by 1 at the end of each round, and by 1 more each time they would take damage (during Clean Up too). Healing to **at least 10%** saves them. Mobs die instantly at 0% HB; GMC crawlers die as slowly as PCs. A Dying crawler healed in Step 4 of the same round immediately regains their remaining Actions.

### Healing

Healing is always counted in **slots**, never calculated: the Heal Spell (learned on entering the World Dungeon) restores 20% HB = 2 slots. Spells/items state slots or percentages explicitly. Erase lost bars from red to green, stopping at 100%.

### Rest tiers

| Rest | Duration | Effect |
| --- | --- | --- |
| Short Rest | 2 hours | Heal 5 HB slots + half of total Mana (rounded down; INT 15 → regain 7). |
| Long Rest | 8 hours | Full Health Bar and Mana; removes all Fatigued Debuffs. |
| Full Day's Rest | 30 hours | Required for long-term injuries; also full Health Bar and all Mana. |
| Mending | per hour | Every full hour outside combat/stress: 1 HB slot + 5 Mana. |

Resting happens in saferooms (sleeping in a private room, or relaxing/eating/chatting/watching the recap show — no manual labor harder than calming crochet).

### Mana

Mana (the energy for Spells) is accessed through the Health Menu. Regained by resting, Mana Toast ("fuck you") in some saferooms, Mana Potions, and other means. See [[spells]].

### Buffs

Positive effects from potions, Spells, and gear.

- **Internal Buffs** — affect the crawler without interfering with others; usually Stat/Skill increases. From Skill Upgrades, Races, and Classes they're permanent while you have the source; equipment buffs (e.g. Rapier's Evade bonus) apply only while wielding the item. Examples: Anti-Piercing (armor DR applies vs. Armor-Piercing damage), Good Sleep (+Floor to all Stats for 30 hours), Invisible (untargetable by sight; equipment concealed; gains Unseen Attackers benefits), Iron Skin Potion (doubles DR for 30 minutes), Recovery Buff (full Health once per 5 hours), Replenish Buff (gain INT Mana every 10 minutes), Restore Buff (full Mana once per 5 hours), Rooted in Place (cannot be forcibly moved), Sticky Feet (Climb Move for DEX minutes).
- **External Buffs** — activate on a trigger; the player chooses whether to activate (useful with cooldowns). Activating generally costs no Action unless a potent effect specifies one (resolved like an Interrupt). Examples: Damage Reflection (attacker loses 1 HB slot after you lose a set number; some versions redirect damage elsewhere — Florin's least favorite), Resistances & Immunities (instantly reduce damage of a type), Safe Fall (negate fall Bludgeoning damage past a distance; land in a superhero pose).
- **Rule of Three**: maximum **three active External Buffs**; chosen at the start of the crawling day (write them on your sheet), swappable at a short rest if new ones are gained.

### Debuffs (Table 11, complete)

Negative effects: limit options, apply Disadvantage, or deal ongoing damage. **No limit on how many Debuffs** a creature can have. No repeats of the same Debuff unless it says *Stackable* (then effects stack cumulatively). Debuff damage occurs **at the end of each round**, **bypasses DR** (other Resistances/Immunities still apply). If a Debuff would drop a crawler to 0%, they may make a free **CON Stat Check vs. 10 + Floor** (no Action, automatic, before fatal damage): Success ends the Debuff and avoids the damage. Durations can end early via circumstances (drop and roll to extinguish flames, leap into water).

| Debuff | Effect | Duration |
| --- | --- | --- |
| Blinded | Skill Checks requiring sight with Disadvantage. | Until the end of the next round. |
| Blood Trail | 1d6+F damage at end of each round. **Stackable.** | Until cured with a bandage or a First Aid Skill Check. |
| Burned | 1d10+F Fire damage at end of each round. | End of combat or 5 minutes. As an Action: DEX Stat Check to extinguish. |
| Drowning | 1d6+F damage at end of each round. | Until your head is above water. |
| Dying | At 0% HB. Rounds until death = CON Mod; subtract 1 at end of each round and 1 more per damage taken. | Until death or healing at least 1 HB slot. |
| Enraged | Extreme fury: only Attack and Move Actions. | End of 2 rounds or 20 seconds. |
| Fatigued | −1 penalty on all Checks; Move halved. **Stackable.** | Until the end of a long rest. |
| Held | No Move Actions or Steps (can still twist to Evade). Attacks against a Held foe have Advantage. | Until released or escaped (STR-Opposed Escape Artist Check; Unopposed if not physically held). |
| Long-Term Major Injury | −5 penalty to all Checks. | Until the end of a full day of rest. |
| Long-Term Minor Injury | −2 penalty to all Checks. | Until the end of a long rest. |
| Major Injury | −5 penalty to all Checks. A second Major Injury becomes Long-Term Major. | Until the end of a long rest. |
| Minor Injury | −2 penalty to all Checks. A second Minor Injury becomes Long-Term Minor. | Until the end of a short rest. |
| Muted | Can't speak or cast Spells. | End of combat or 5 minutes. |
| Paralyzed | Can't take any Actions. | Until the end of the next round. |
| Poisoned | 1d8+F Poison damage at end of each round. **Stackable.** | Until treated with an antidote. |
| Queasy | Next Action's roll made with Disadvantage. | At the end of the next Action you take. |
| Sepsis | Staggered **and** 1d10+F Poison damage at end of each round. | As Staggered; damage continues until healed. |
| Shit-Faced | All Checks with Disadvantage. | Until the end of 10 minutes. |
| Shocked | Lose your next Action. | Once you forfeit that Action. |
| Sore as Shit | −1 penalty to all rolls. | Until the end of 1 hour. |
| Staggered | Next Action can't be a Move; if an Attack, its Check has Disadvantage. No 10ft Step with next Action. | At the end of the next Action you take. |
| Stiff Legs | Can't take 10ft Steps. | End of combat or 5 minutes. |
| Stunned | Disadvantage on your next Check. | Once you make a Check. |
| Take Down | Fall prone; all Attacks against you have Advantage. | Use your 10ft Step to stand. |
| Terrified | No Move Actions or Steps; all Attacks with Disadvantage. | End of the next round, or after taking ≥1 HB slot damage. |
| The Taint | Can't be healed. | End of combat or 5 minutes. |
| Woozy | Can't add DEX Mod to Attack or Evade Checks. | Until the end of the next round. |

**Fatigued sources**: hunger and thirst — each 30-hour day without food or water requires a Survival Check or costs 3 HB slots and a Fatigue stack.

**Debuffs on Mobs/NPCs** (GMs never roll d20): damage Debuffs tick at end of round; a Disadvantage penalty becomes **−5 Difficulty** against the Mob plus a free Evade Check for the crawler (who may still spend an Action to Evade and try again); a −X Skill penalty reduces the Mob's Difficulty by X.

### Injuries

A specific Debuff type from significant damage (bad Evade fails, vicious Mob Attack effects, catastrophic efforts). Two types — **Minor Injury** (−2 to all Checks; cured by a short rest; a second becomes Long-Term Minor, cured by a long rest) and **Major Injury** (−5 to all Checks; cured by a long rest; a second becomes Long-Term Major, cured by a full 30-hour day's rest). Potent later-floor magic or high-tier loot boxes can accelerate recovery; rare on early Floors.

## Related

- [[core-mechanic]] — the underlying roll, degrees of success, Advantage/Disadvantage
- [[five-core-stats]] — CON health, DEX evade, STR/DEX/INT attack Stats
- [[attack-skills]] — Attack Skills, base damage, Damage Effects
- [[spells]] — Spell Attacks, Area Spells, Mana costs
- [[mobs-and-bosses]] — what crawlers fight, Stat Blocks
- [[crawler-interface]] — the Health Bar display
- [[gamemastering]] — running combat scenes
- [[crawler-advancement]] — levels and Stat Points
- [[grinding]] — hour-based advancement
- [[equipment]] — armor DR, Hotlist items in combat
- [[vehicles]] — vehicle-scale combat (1 inch = 50 feet)
- [[crawlers-customization]] — source material
- [[carl-rpg-core-rulebook]] — source material
- [[character-creation]]
- [[sample-adversaries]]
- [[spell-list-attack]]
- [[spell-list-heal]]
- [[spell-list-passive]]
- [[traps]]
- [[utility-skills]]
- [[overview]]
- [[skills]]
