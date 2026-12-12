# Dormitory planner · File reference

Read the [project guide on Problem A](https://oj.cpp.studio/contest/27/problem/84) for the assignment. Start with the [one-autumn input](example/one-autumn/scenario.json) and its [one-resident export](example/one-autumn/assignment.json). To see how the same format represents several autumns, open the [example scenario](example/scenario.json) beside its [completed plan](example/assignment.json). These two files are small enough to read in full. The [repair example](example/room-vacancies/README.md) lets you compare two buildings with the same number of vacant beds. The [submission guide](answer-files.md) takes you from that example to the five functionality problems and the separate ranking.

## Files to exchange

The housing office supplies one UTF-8 JSON *scenario*. Your program reads it and exports a separate UTF-8 JSON *plan*. Each official input is named `input.json`. You can give your exported plan any filename when uploading it directly to the OJ. If your GUI lets an officer change the scenario, save the revised scenario alongside the plan so that the officer can reopen both. The OJ always checks your submitted plan against the original scenario for that problem.

### The roster and the rooms

Every problem download includes the same [campus floor plan](campus-layout.json). It gives door numbers in physical order for 22 buildings and 4,324 doors. Each building’s array contains floors in order; within a floor, a single door is a string and a shared suite is an array of doors. Use `buildings[block].property_name` to find the building in that file; append a hyphen and the door number to the block ID to get the scenario room ID. The `rooms` map in each official input lists the 4,253 residential rooms. The other 71 doors are reserved for departmental use. You can calculate placements from the input alone and use the separate layout when displaying them. Names and capacities in the scenario describe a fictional housing program on the real map.

| Scenario field | What your program will find |
| --- | --- |
| `case_id` | A string identifying the scenario. Copy it exactly into the exported plan. |
| `students` | Each key is a nine-digit student ID beginning with `20`. Its value contains the student’s admission `department`, `gender` (`F` or `M`), `first_year` (year of entry) and `end_year` (first autumn the student no longer needs a room). |
| `previous` | A map from student ID to room ID in the autumn before the planning period. It includes residents who leave before the first autumn you plan. |
| `buildings` | Each building ID identifies a block with a designated `gender`, a total number of `installed_beds` and a boolean `temporary` flag. Separately managed parts of a building can have different IDs. The `property_name` key names the physical building. Housing priorities and some small examples also embed `floors`, a map from floor label to suites. Each suite lists its rooms in door order. |
| `rooms` | A map from room ID to building ID. For example, `ZJ2-304B` is room 304B in Zijing Building 2. Use the rooms listed in this scenario when making assignments. |
| `room_capacity` | Rooms have four installed beds unless this map gives a different number. The installed bed counts within a building add up to its `installed_beds`. |
| `max_department_buildings` | The maximum number of distinct blocks a department may occupy in one autumn, counting its residents of both genders together. Several departments may share a block. |
| `years` and `weights` | The calendar of consecutive autumns and the costs the office uses to compare plans. Both are described below. |

All IDs, including student IDs, are JSON strings. Field names and IDs are case-sensitive. Use the student ID for lookups. The small examples include names such as Alice, but official rosters identify residents by ID. Look up each resident’s dates in `students` and each room’s building in `rooms`.

### Reading an autumn record

Start with the residents for whom `first_year <= year < end_year`. An arrival needs a room that autumn, while someone whose `end_year` equals `year` has already left. A map entry such as `"transfers": {"202300001": "Physics"}` changes that resident’s department before rooms are assigned. The new department carries forward until another transfer.

For each room, look first in this autumn’s `beds` map. An entry gives the total number of beds that may be used, so zero closes the room. If the room is absent, use its installed capacity even if it was closed last autumn. A room may house several eligible residents up to its open-bed limit. In each block, subtract the number of residents from the total number of open beds. At least `minimum_vacancy[block]` of these beds must remain empty. A second target, `reserve[block]`, affects the loss described below.

The office may have made commitments before your program runs. A `fixed` entry assigns one student to an exact room. A `pinned_blocks` entry such as `{"Math": {"M": "ZJ11"}}` requires all men in Math to live in ZJ11. Other departments may also use that block. The same entry in `preferred_blocks` expresses a preference that you may leave unmet at a cost. Use each resident's department after transfers. Room assignments, pins and preferences in these maps apply only to the autumn where they appear. In a completed autumn, `fixed` contains the entire recorded plan.

The office may also name residents who are to share a room. An autumn’s optional `roommate_groups` is a list of lists of student IDs. For example, `[["202600006", "202600007"]]` means those two residents must have the **same room ID** that autumn. A group can share spare beds with other eligible residents. Each listed student is active and belongs to at most one group in that autumn. The commitment applies again next autumn only if the office lists it again. An absent or empty list leaves those choices to the planner. Roommates from an earlier plan do not automatically form a binding group.

If the input gives a top-level `max_moves_per_resident`, it is a hard limit on each individual over the entire period. Start with `previous` and count one move each time a continuing resident changes room ID, even within a building or because of repairs. Entry and departure cost no move. Completed autumns contribute to this count.

An autumn’s optional `building_requests` map records questionnaire responses. For example, `{"202600006":{"blocks":["ZJ4","ZJ12"],"priority":3}}` means that either building meets this resident’s request. If the planner places them elsewhere, add 3 to the survey count. The office sets the priority. A resident without a response adds nothing. The office’s binding roommate groups and room assignments still apply.

In **Revised intake**, each future autumn has an `offered` map from student IDs to rooms the office offered for that autumn before its latest update. Use the office’s supplied offers for 2030 even if your own 2029 plan differs from its draft. When counting moves into 2030, use the rooms in your own 2029 plan. Preserve these offers where feasible. A new arrival with no offer needs a room but adds nothing to the changed-offer count. In **Housing priorities**, the office has issued some offers to incoming residents in each autumn. Use the same comparison with that autumn’s proposed rooms. The `fixed` map has a different purpose: a completed assignment or binding room commitment must be kept.

### Forecasts in the GUI

The official scenarios already give you the residents and their departure dates, including confirmed extended stays. The OJ checks placements for those people. The office can also explore a forecast in your GUI. For example, `rates_bp.fifth_year` tells you what fraction of the cohort admitted four years earlier is expected to stay. Rates are in basis points, so a value of 350 gives an estimate of seven students from a cohort of 200. Changing such an estimate leaves the confirmed dates alone. If the officer wants a *placement plan* for a larger intake, the revised scenario needs additional future residents in `students` so that each can receive a room. **Revised intake** is an example of this change. To move a repair, edit the affected years’ `beds` maps and update their bed targets. Save a department’s compulsory destination for a year in `pinned_blocks`. Export the edited input alongside any plan you generate from it.

Each autumn also supplies `rates_bp.minimum_vacancy` and `rates_bp.reserve`. The scenario gives you the resulting bed counts directly in `minimum_vacancy` and `reserve`. When the officer edits capacity or a rate, recalculate the affected block’s target by multiplying its open beds by the rate, dividing by 10,000 and rounding up. The reserve rate is at least the vacancy rate.

### Writing the plan

Copy the scenario’s `case_id`. Include one entry in `years` for **every** listed autumn, including completed ones. Each entry contains the integer `year` and a `placements` object mapping every active student’s ID to their room ID. If an autumn has no residents, use `"placements": {}`. Leave out residents who have not arrived or have already left.

The [completed example plan](example/assignment.json) is a complete export. In its 2027 entry, `"202700003": "ZJ2-304B"` assigns Ben to a room. Occupancy totals, forecasts and loss values can be calculated from the two files, so you only submit the placements. Whitespace, key order and the order of the output years do not affect grading. Duplicate keys, repeated or missing years, a missing resident or an unknown ID make the plan invalid.

### Comparing feasible plans with the local checker

The OJ checks the active roster, housing groups, open-bed limits, minimum vacancies, department limit, move limit, required assignments and office-specified roommate groups for every autumn. A plan that meets all these rules earns full credit on a functionality problem. On the separate ranking problem, each feasible plan enters the comparison by weighted loss. To compare two feasible plans locally, the checker counts the events below across all autumns, multiplies each count by its corresponding integer in `weights`, and adds the products. A lower total loss is better for the housing office.

The five functionality inputs use seven weight keys. Housing priorities adds the office and resident priorities described below. A zero weight makes that term contribute zero loss. In **First autumn**, every weight is zero. **Room constraints** prices reserve-bed shortfalls and unmet individual building requests. **Intake** also prices room changes, repeated moves and missed department preferences. **Repairs** adds rent for occupied temporary blocks, and **Revised intake** adds the cost of changing an issued offer. Read the weight values from the input so the officer can change priorities.

| Weight key | What counts toward the loss |
| --- | --- |
| `move` | Count one whenever a continuing resident changes rooms. For the first autumn compare with `previous`, then compare each autumn with the one before it. An arrival or departure costs nothing. A move due to repairs still counts. |
| `repeated_move` | For each resident with *k* moves, add *k*(*k* − 1)/2. This is charged in addition to the ordinary move cost. Moves in completed autumns count toward that resident’s history. |
| `reserve_shortfall` | The reserve covers emergencies and extended stays. For each block and autumn, subtract both vacant open beds and the number of residents in their fifth autumn or later (`year >= first_year + 4`) from the reserve target. Count the difference if it is positive. The separate minimum vacancy rule always requires empty beds. |
| `temporary_block_year` | Count each rented block once in each autumn it houses at least one resident. Opening another bed in a block already rented adds no rental charge. |
| `unmet_request` | Sum the office priorities of residents placed outside all of their requested buildings, for the autumns when they responded. |
| `changed_offer` | Count entries in an autumn’s `offered` map whose proposed room differs from the offer for that same autumn. |
| `outside_preferred` | Count one for each autumn a resident spends outside the explicitly preferred block for their current department and gender. |

On **Housing priorities**, each entry in `repair_windows` names the rooms that one crew needs together. The crew can do the job if every listed room is empty in the same autumn between `first_year` and `last_year`, inclusive. For example, a crew that needs rooms 301A and 301B cannot work if only 301A is empty this autumn and only 301B is empty next autumn. The checker infers which jobs can go ahead from your placements. Several crews may work in the same autumn. If two jobs share a room, its vacancy can help both crews.

| Ranking weight | What counts toward the loss |
| --- | --- |
| `deferred_repair` | Count each job once if the crew has no autumn in its window when all its rooms are vacant. |
| `move_from_open_room` | When a continuing resident changes rooms, add one if their old room still has at least one usable bed in the new autumn and the office did not list that resident in that autumn’s `transfers`. This also applies to a move from `previous` in the first autumn. The office budgets separately for these individual moves and for evacuating a closed room. |
| `extra_department_floor` | Within each occupied block and autumn, count the number of different numbered floors a department uses beyond its first. |
| `move_overload` | Count moves above that autumn’s campus-wide `move_budget`. Count the same moves as `move`, including evacuations. |
| `standby_shortfall` | In each block, count how many more **vacant open beds** it would take to reach that autumn’s `standby_beds[block]`. The office sets higher targets where it expects displaced residents or a larger intake. |
| `ready_room_shortfall` | In each block, count the shortfall against that autumn’s `ready_room_target[block]`. A room counts once if at least three beds are usable and the entire room is vacant. A vacant open bed counts toward the hard vacancy minimum, the general reserve and the standby target. An entirely vacant room can also meet the whole-room target. |
| `intake_order_break` | In each autumn, group new arrivals by current department and housing gender, then sort each group by increasing student ID. For each consecutive pair, count one break unless the second resident is in the same room or at the immediately following residential door on the same floor of the same block. |
| `peer_distance` | Each pair in `peer_links` belongs to an office peer program. For every autumn when both need housing, count 0 if they share a suite (including a room), 1 if they share only the floor, 2 if they share only the block, or 3 if they live in different blocks. |

For check-in order and peer distance, use `buildings[block].floors[floor]`. It lists suites in the office’s walking order, with the doors of each suite grouped together. For example, given `[["101A","101B"],["103A","103B"]]` (room IDs abbreviated here), going from 101B to 103A keeps the sequence. Going back from 103A to 101B breaks it. A closed residential door keeps its place on the list. The last door of one floor and the first door of another always count as a break.

### Resident survey and access needs in Housing priorities

The office supplies the completed responses in `resident_survey`, keyed by student ID. The answers apply throughout the planning period. A resident may skip the questionnaire or individual questions. Count only conflicts that the recorded answers establish. Someone who skips the survey can still satisfy a roommate’s request for academic company because the office already knows each resident’s department.

For example, `{"sleep_hour":22,"quiet":true,"academic_company":"different_department","priority":"quiet"}` describes a resident who goes to bed at 10 p.m., wants quiet and would like at least one roommate from another department. When a roommate goes to bed at 1 a.m. (`sleep_hour: 25`), that later hour alone costs nothing. If the roommate also reports playing sound until bedtime, it conflicts with the request for quiet. If several roommates cause the same conflict, the checker counts the affected resident once that autumn.

| Ranking weight | When a resident’s wish goes unmet in an autumn |
| --- | --- |
| `bedtime_mismatch` | They specified a `bedtime_tolerance` in hours and at least one roommate’s reported bedtime differs from theirs by more than that many hours in either direction. Both bedtimes must be known. A difference exactly equal to the tolerance is acceptable. |
| `dark_conflict` | They requested `dark`, and a roommate with a known, strictly later `sleep_hour` reports `late_activity` of `light` or `both`. Both residents’ bedtimes must be known. Hours continue past midnight, so 24 means midnight and 25 means 1 a.m. |
| `quiet_conflict` | They requested `quiet`, and a roommate reports recurring nighttime noise (`night_noise: true`, for example snoring), or a roommate with a known, strictly later bedtime reports late activity of `sound` or `both`. Only the bedtime comparison needs both hours. A late activity of `quiet` produces neither light nor sound in this model. |
| `study_conflict` | They requested `private_study`, and a roommate reports that they host study groups in the room (`hosts_study: true`). |
| `academic_mismatch` | They requested `same_department` or `different_department` in `academic_company`, and none of their roommates fits that request after the autumn’s transfers. Living alone leaves either request unmet. The answer `either` expresses no preference. |
| `lost_roommate` | They requested `keep_roommate` and their previous room now has zero usable beds. At least one former roommate still needs housing, but none shares their new room. In the first autumn, use the office’s `previous` placements. |

For each of these six wishes, add one to the term’s count when it goes unmet. The optional `priority` field names one wish: `bedtime_tolerance`, `dark`, `quiet`, `private_study`, `academic_company` or `keep_roommate`. When that wish goes unmet, add `survey_priority_multiplier` instead. For `repeat_dissatisfaction`, add one for each autumn after the first in which that resident has **any** of these six wishes unmet. The autumns need not be consecutive, and the wishes may differ. Building requests and peer links have their own costs.

Separately, the office supplies a list of residents with approved access needs in `needs_step_free`. Whenever one of them needs housing, assign them to a room in `step_free_rooms`. Other residents may use these rooms too. The access designations and survey responses are synthetic.

The [completed example plan](example/assignment.json) has one move and two missed building preferences. Its weights charge 2 for the move and 1 for each missed preference, giving a total loss of **4**. The [submission guide](answer-files.md) shows how to reproduce that result on your computer.

### File limits

A scenario contains 1–5 autumns, at most 30,000 roster entries and at most 5,000 residential rooms. Each room has at most 64 open beds. Building, room and case IDs contain 1–32 ASCII letters, digits, hyphens or underscores. Years are four-digit integers. Rates range from 0 to 10,000 basis points and weights from 0 to 1,000. The uncompressed placement file may be up to 4 MiB (4,194,304 bytes).
