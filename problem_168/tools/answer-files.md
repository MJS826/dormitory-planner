# From a download to a checked plan

Read the [project guide on Problem A](https://oj.cpp.studio/contest/27/problem/84) for deadlines, grading and the GUI defense. Choose a problem in the [contest](https://oj.cpp.studio/contest/27), select **Download project files**, and extract the attachment into its own folder. Unpack `project-tools.zip` beside `input.json` and `campus-layout.json` so that the commands below can find the files.

## Check a plan locally

For a complete one-resident export, compare the [one-autumn input](example/one-autumn/scenario.json) and [output](example/one-autumn/assignment.json). For an example covering three years, open [the small example input](example/scenario.json) beside [its completed plan](example/assignment.json). The [file reference](README.md) defines the JSON format.

Build the supplied checker with a C++11 or newer compiler. From the directory where you extracted the tools, try the example and then your own export.

```sh
g++ -std=c++11 -O2 tools/check_plan.cpp -o check_plan
./check_plan example/one-autumn/scenario.json example/one-autumn/assignment.json
./check_plan example/scenario.json example/assignment.json
./check_plan input.json my-plan.json
```

On Windows with GCC, use `.\check_plan.exe`. The checker prints `ok` and a loss breakdown for a feasible plan. The one-resident example has a loss of 0, and the three-autumn example has a loss of 4. The number after `penalty=` is the total loss. The other numbers count events before the weights are applied. For an invalid plan it prints the first failed rule. You can run it as often as you like or submit directly to the OJ.

For **Revised intake**, the following command lists every change to an issued offer in a feasible export. It distinguishes an old room that has closed from one that remains open. An open room can still be unsuitable under another constraint.

```sh
python3 tools/offer_changes.py input.json my-plan.json
```

To generate a practice input, run `python3 tools/practice.py input.json practice.json --seed 42`. It withdraws a few uncommitted residents where possible, varies office priorities that have a cost, and may reopen individual rooms in buildings already in use. Check your practice plan against that file. Use the official input when you submit to the OJ.

## Submit on the OJ

Upload the plan on the matching problem’s **Submit** tab. For a late submission, open the same problem letter in the TA’s late contest. If you use the ZIP submission form, put a file named `output1.json` at the root of the archive. For a direct file upload, any local filename works.

The contest reports feasibility. For a failed upload, run the checker on the same input and exported file to see which rule failed. For [Housing priorities](https://oj.cpp.studio/contest/27/problem/168), use that same command to see the loss that enters the ranking.
