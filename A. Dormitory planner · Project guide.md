# A. Dormitory planner · Project guide

## The dormitory planner project

Work in a **team of two or three students** to build a planner for a university housing officer. Each autumn some residents graduate, some stay longer than expected, and a new class needs rooms. A room that is available today might be in a building scheduled for repairs next summer. The officer needs to see what a decision today would mean for those residents next year.

Your planner should let the officer enter or import last autumn’s assignments, open a colleague’s draft, generate a plan, and inspect and revise individual placements through a graphical user interface (GUI). The office decides which residents have to share a room and authorizes the planner to propose the remaining placements. You may choose your language, framework and algorithm and use AI coding tools. Your team should be able to explain the code it submits.

### Getting started

Sign in to the OJ with your own account to read the contest problems. This guide is worth **0 points** and requires no submission. Open [First autumn](https://oj.cpp.studio/contest/27/problem/163), select **Download project files**, and extract the archive. Inside are that problem’s `input.json`, the floor plan in `campus-layout.json`, and `project-tools.zip`. Extract the tools into the same folder. Start with the small example at the end of this guide to see what your program should export. The included `README.md` defines the file format, and `answer-files.md` shows how to run the checker on your own computer.

### Submitting your plans

Choose **one team member** to make all OJ submissions from the same account. Each of the six scored problems has its own input. Run your planner on that input and export one JSON plan that assigns every resident a room for each autumn they need housing. On the **Submit** tab, choose **Upload from local** in the `output1.json` field. Your local file can have any name.

All six plan submissions are due at the end of **Wednesday, January 13, 2027, Beijing time**. If your team submits after that deadline, use the separate late-submission contest that the TA will link here. Submit only the plans you wish to add or improve, from the same account. The course late-day policy applies.

### How your project is graded

- **Functionality · 60 points.** You can attempt problems B–F independently. A feasible plan earns all the points listed for that problem on the [contest overview](https://oj.cpp.studio/contest/27/), whatever its loss.
- **Solution ranking · 20 points.** In [Problem G, Housing priorities](https://oj.cpp.studio/contest/27/problem/168), feasible plans compete on how well they meet the office’s priorities. The [contest standings](https://oj.cpp.studio/contest/27/standings) record each submitting account’s lowest feasible loss and its place. Students can see the first ten places and their own entry. You can follow the link on your loss to see which submission earned it. For course credit, we use each registered team’s designated account and include eligible late submissions. Equal losses share a place, so two teams tied for second are followed by fourth. A team without a feasible entry earns zero ranking points.
- **GUI defense · 30 points.** You will use your program with a teaching assistant (TA) and discuss how it works. The rubric below gives partial credit in each category.

First and second place in Problem G earn 20 ranking points, third and fourth earn 19, and each successive pair of places earns one point less, down to zero. A three-person team receives the points for its place. A **two-person team receives 20% more ranking points for the same place, up to 20**. For example, ninth place earns a three-person team 16 points and a two-person team 19.2. At third place, the two-person award reaches the cap of 20.

Each project point contributes 0.4 points to your course grade. A project score of 100 earns 40 course points. The 10 bonus points bring the maximum to 44.

### Arranging your defense

Choose a Tuesday slot in the [Dormitory Project Registration sheet](https://docs.qq.com/sheet/DWEhKVHFuTXBhZ1hj?tab=BB08J2). The first defense is **December 22, 2026**. Enter the designated submitter’s name and OJ username in the first member cell (组员1), then enter the other members’ names and OJ usernames in the remaining member cells.

Push an initial version of your code, with instructions for launching the GUI, to your team’s repository on [Tsinghua GitLab](https://git.tsinghua.edu.cn/). Open **Manage → Members → Invite a group** and invite **Yao Class Cpp Studio** (`yao-class-cpp-studio`) with **Planner** access or higher. Make sure the TA can open the source files through that group. Submit the repository link through [Web Learning](https://learn.tsinghua.edu.cn/) **at least two days before your defense**. For a December 22 defense, the link is due on Sunday, December 20. You may continue editing the repository afterward.

### What to demonstrate

Have your application running when your slot begins. The TA will bring a new input file and a draft plan for it. You have about ten minutes to use your GUI and five minutes to discuss your implementation.

- **Generate and inspect a plan · 5 points.** Import the TA’s input, generate a plan from your GUI, and find the room for a resident and autumn the TA selects. For full credit, export a feasible plan whose assignments match what the GUI shows.
- **Revise an existing plan · 5 points.** Explain which assignments or requirements the officer can edit. Open the office’s draft and make a change the TA chooses from those options. Save and reopen the input and plan to show that the edit persisted and unrelated records stayed intact. You can demonstrate editing even if generation failed.
- **Help the officer make decisions · 10 points.** Design features of your own and demonstrate how the officer would use them. For example, an officer choosing between repair dates might want to know which date would force fewer residents to move twice. You may use your own scenario to show those features in action.
- **Discuss the implementation · 10 points.** The TA will read your code in advance and may ask how an existing feature works or how you would implement a related change. For example, how does an edit reach the exported file? What would your program need to remember to undo it? You may consult your code and explain a proposed change orally. The TA awards up to 5 points for locating and explaining the relevant code or data and up to 5 for reasoning through the behavior or change.

### Trying a small example

In the extracted tools, open `example/one-autumn/scenario.json`. Alice (student `202300001`) and Emma (student `202200004`) shared room 101A in Zijing Building 12 last year. Emma’s `end_year` is 2026, so only Alice needs a room that autumn. The office has assigned her to the same room in the input’s `fixed` record. Here is a complete plan for that example.

```json
{
  "case_id": "one-autumn-example",
  "years": [
    {"year": 2026, "placements": {"202300001": "ZJ12-101A"}}
  ]
}
```

Compare your export with `example/one-autumn/assignment.json`. Once it passes the checker, try the full input from First autumn.

# B. Dormitory planner · First autumn

eeds rooms for 11,148 residents this autumn. The attached campus map has 22 buildings. Use the roster and the available housing in this problem’s input to propose a room for each resident whose dates include 2026. Several residents can occupy one room up to the number of open beds, and each resident needs a building designated for their gender.

Submit one JSON plan for autumn 2026.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=163) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)

# C. Dormitory planner · Room constraints

Use the same campus and 2026 intake as in First autumn. The housing office has now closed one room, reduced the usable beds in another and specified how many open beds have to stay vacant in each building. The office also has a higher reserve target that it uses when comparing feasible plans. The installed capacity is four unless the input specifies an exception. This autumn’s bed limits take precedence.

The office also limits each department to two buildings across all its residents. Honor its block assignments, exact room assignments and roommate groups. The people listed in one group need the same room. The office authorizes your planner to propose all remaining placements. Some residents have also answered a building survey. The local checker can tell the officer how well a feasible plan meets those preferences.

Submit the complete 2026 plan.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=164) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)

# D. Dormitory planner · Intake

Materials begins admitting students in 2027. As its first class moves into its second year, the next class also needs housing. Plan five autumns across campus, using each resident’s dates and applying transfers from their effective year onward. Some residents stay beyond their fourth year.

The office limits how often a resident can be asked to move. Start from the previous autumn’s actual assignments and read the maximum from `max_moves_per_resident`. Entering or leaving campus housing costs no move. Apply the office’s room, department, roommate and vacancy requirements in each autumn.

Submit one JSON plan for 2026–2030.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=165) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)

# E. Dormitory planner · Repairs

Zijing Buildings 1, 2 and 3 will close for 2027 and 2028. The school can rent temporary blocks during those two autumns. When the repaired buildings reopen, the temporary blocks close. Find rooms for everyone without asking any resident to move more than the input allows, counting changes from the last recorded autumn.

The school pays for each temporary block it uses for an autumn, whether one bed or every bed is occupied. The office has also collected building requests. A respondent may list several acceptable blocks, and the office gives some requests higher priority. Use the costs in this input when comparing feasible plans.

Submit one JSON plan covering all five autumns.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=166) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)

# F. Dormitory planner · Revised intake

This office serves a different fictional roster on the same campus. Its 2026–2028 assignments have already taken effect. Copy the completed records from each autumn’s `fixed` map. For 2029 the office has sent out room offers, but a leak closes a suite and Materials admits twelve more students. In 2030 you receive the next draft and a second update. Each autumn’s `offered` map contains the rooms the office promised for that autumn before the update. All the records you need are in this input.

Revise each draft while keeping as many offers as possible. A changed offer is an amendment to a promise for the same autumn. A move compares where someone lives in two successive autumns. One can happen without the other. You can use the supplied offer comparison tool to list the residents affected and see which of their original rooms closed.

Submit all five autumns in one JSON plan. The cost of changed offers helps the office compare feasible alternatives.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=167) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)

# G. Dormitory planner · Housing priorities

The housing office has five autumns to plan. Three buildings close in 2028 and 2029, when the school can rent temporary housing by the block. The office has already offered some incoming residents specific rooms. It has also collected an optional resident questionnaire. Your input contains the responses and the office's priorities. Submit one room assignment per resident per autumn in the usual plan format, and aim for the lowest feasible loss.

### Planning a room

A resident who asks for quiet may be happy sharing with someone who stays up later and reads quietly. Others specifically ask to live with people who go to bed within an hour or two of them. Some residents want someone from their own department in the room, while others hope to meet someone from another field. A wish can carry extra weight if the resident marked it as their priority. If the office lists a roommate group, its members must live together. Residents with approved step-free access needs must also receive a suitable room in every autumn they need housing.

During check-in the office works through each department's incoming residents in student-ID order, separately for each housing gender. The list is easiest to use when successive residents share a room or use the next door along the same floor. Keeping that sequence intact may conflict with a resident's wishes or an offer the office has already issued.

### Planning a building

An empty bed can accommodate a late arrival. Several empty beds scattered across a floor may still leave the office without a room for a displaced group. Each autumn therefore includes block-specific targets for immediately available beds and whole rooms. The office also budgets for moves each autumn and coordinates each department across the floors it occupies.

Smaller repairs have flexible dates. Each entry in `repair_windows` lists the rooms a crew needs and the autumns when the work can take place. If all its rooms are empty together in any one of those autumns, the job can go ahead. The checker uses your assignments to determine which jobs the office can complete.

Download this problem's files and unpack `project-tools.zip`. Its `README.md` defines every field and loss term, including which questionnaire answers can conflict. The numerical weights are in `input.json`. Run the supplied checker on your input and plan to see your total after `penalty=` and the breakdown by term. A submission score of 100 means your plan is feasible. The [contest standings](https://oj.cpp.studio/contest/27/standings) rank submitting accounts by their lowest feasible loss, and link your own entry to the plan that earned it. Equal losses share a place.

[Download project files](https://oj.cpp.studio/download.php?type=problem&id=168) · [Project guide and grading rules (Problem A)](https://oj.cpp.studio/contest/27/problem/84)