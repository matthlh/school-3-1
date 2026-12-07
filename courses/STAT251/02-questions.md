# STAT251 — Question Bank

Claude's source of truth for quizzing. Grows every lecture.
Tag each question with its topic so the ledger and the bank stay linked.

Format:
```
### Q: <question>
**Topic:** <topic name>  **Lec:** <n>  **Type:** recall | apply | derive | critique
**A:** Key:
1. <the core: what the question asks for; missing it makes the answer wrong>
2. <each other point a full-marks answer needs, one checkable fact or step per line>

<the explanation: working, reasons, sources>
```

A question that asks for several separate answers of equal weight (classify each item, name three things, give each part) opens with `**A:** Parts:` instead, one numbered point per part in the order the stem asks them, and it is graded O when every part is right, ~ when at least half are, and X when fewer than half are.

A problem that needs paper goes under `## Long problems` at the end of this file instead of its lecture's section: a table or tree to build, an integral, a list of ten or more values, or a chain of three or more results that feed each other. It keeps its usual **Lec:** tag, and its answer opens with a numbered Steps list, which is what a normal quiz grades it on. The bus deck never shows it. New lecture and WeBWorK sections go above it.

---

## Lec 1–2 — Ch 1: data types, descriptive vs inferential, basic displays (logged 2026-09-11)

### Q: Classify each variable as categorical-nominal, categorical-ordinal, discrete, or continuous: (a) number of siblings (b) height in cm (c) blood type.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** cbef1775
**A:** Parts:
1. (a) Number of siblings is discrete.
2. (b) Height in cm is continuous.
3. (c) Blood type is nominal.

- (a) discrete
- (b) continuous
- (c) nominal.

### Q: Classify each variable as categorical-nominal, categorical-ordinal, discrete, or continuous: (a) letter grade (b) postal code (c) time to run 100 m.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 1b94ce09
**A:** Parts:
1. (a) Letter grade is ordinal.
2. (b) Postal code is nominal.
3. (c) Time to run 100 m is continuous.

- (a) ordinal
- (b) nominal — the digits are labels, arithmetic on them is meaningless
- (c) continuous.

### Q: State the test that decides whether a numerical variable is discrete or continuous.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** derive  **Id:** c14871cc
**A:** Key:
1. Discrete means the possible values are countable, so they can be listed as 0, 1, 2, and so on, typically counts.
2. Continuous means there is always another possible value between any two, so it can take any value in an interval, typically measurements.

- Discrete: the possible values are countable (you can list them 0, 1, 2, …), typically counts.
- Continuous: between any two possible values there is always another, so it can take any value in an interval. Typically measurements.

Rounding height to whole cm does not make it discrete; the underlying quantity decides.

### Q: A poll of 1,000 Canadians finds 52% support a policy; the headline says "a majority of Canadians support it". Which part is descriptive, which is inferential, and what does the inferential part need that the descriptive part doesn't?
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** apply  **Id:** db431ecf
**A:** Parts:
1. The "52% of the 1,000" part is descriptive.
2. The "majority of Canadians" part is inferential.
3. Inference needs a statement of uncertainty, such as a margin of error or a confidence level.
4. Inference needs an assumption about how the sample was drawn.

"52% of the 1,000" is descriptive — it summarises the data in hand. "Majority of Canadians" is inferential — it generalises from sample to population. Inference needs a statement of uncertainty (margin of error / confidence, Ch 8) and an assumption about how the sample was drawn; description needs neither.

### Q: Define descriptive and inferential statistics in one line each, and name the object each one makes claims about.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** recall  **Id:** c8daa976
**A:** Parts:
1. Descriptive statistics are methods to organise, display and summarise the data you actually have.
2. Descriptive claims are about the sample or data set.
3. Inferential statistics are methods to draw conclusions, predictions or decisions from a sample.
4. Inferential claims are about the population and its parameters, estimated from sample statistics.

- Descriptive: methods to organise, display and summarise the data you actually have. Claims about the sample or data set.
- Inferential: methods to draw conclusions, predictions or decisions from a sample. Claims about the population (its parameters), estimated from sample statistics.

### Q: Bar chart vs histogram — name two structural differences and the data type each is for.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** recall  **Id:** dc2fd519
**A:** Parts:
1. Bar chart bars have gaps between them, while histogram bars touch.
2. Bar chart order is arbitrary unless ordinal, while histogram order is fixed by the number line.
3. A bar chart is for categorical data, with one bar per category.
4. A histogram is for numerical data grouped into bins.

- Bar chart: categorical data. One bar per category, gaps between bars, category order arbitrary unless ordinal.
- Histogram: numerical data grouped into bins. Bars touch, order fixed by the number line, bin width is a choice you make.

### Q: You have 25 integer scores ranging from 1 to 12. Dot plot or histogram? Justify.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** apply  **Id:** 4eff1de4
**A:** Key:
1. A dot plot.
2. Small $$n$$ and only about 12 distinct values let every observation be shown, so repeats, gaps and outliers stay visible.
3. A dot plot imposes no binning decision, while a histogram would merge values or become a dot plot drawn with bars.

Dot plot. Small n and only ~12 distinct values, so every observation can be shown individually — repeats, gaps and outliers stay visible and no binning decision is imposed. A histogram would either merge values (losing information) or degenerate into a dot plot drawn with bars.

### Q: What can you read off a stem-and-leaf plot that you cannot read off a histogram of the same data? What's the cost?
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** recall  **Id:** f4396e78
**A:** Key:
1. A stem-and-leaf plot shows the actual data values, so the exact median, minimum, maximum and any observation can be read.
2. Its cost is that it is only practical for small data sets.
3. Its cost is that the stem unit fixes the bin width, so the resolution cannot be tuned freely.

The actual data values — hence the exact median, min, max and any individual observation — while still seeing shape (skew, modes, outliers). Cost: only practical for small data sets, and the stem unit fixes the bin width so you can't tune resolution freely.

### Q: Build a stem-and-leaf plot for 23, 27, 31, 34, 34, 38, 42, 45, 51 and read off the median.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** derive  **Id:** 94b3e4a0
**A:** Key:
1. Stems are tens and leaves are units, giving rows 2 | 3 7, 3 | 1 4 4 8, 4 | 2 5 and 5 | 1.
2. The plot carries a key saying 2 | 3 means 23.
3. With $$n = 9$$ the median is the 5th ordered value.
4. The median is 34.

Stem = tens, leaf = units.

| Stem | Leaves |
|---|---|
| 2 | 3 7 |
| 3 | 1 4 4 8 |
| 4 | 2 5 |
| 5 | 1 |

Key: 2 | 3 = 23. With $$n = 9$$ the median is the 5th ordered value, which is 34.

### Q: When is a pie chart defensible, and when is a bar chart strictly better?
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** critique  **Id:** a03818b0
**A:** Parts:
1. A pie is defensible for one categorical variable whose categories are parts of a single whole, when the message is share of total.
2. A pie needs few categories, about 5 or fewer.
3. A bar chart wins when sizes must be compared precisely, there are many categories, or groups are compared.

- Pie: one categorical variable, categories are parts of a single whole, few categories (about 5 or fewer), and the message is "share of total".
- Bar chart wins when you must compare category sizes precisely, there are many categories, or you compare across groups. People judge lengths far more accurately than angles or areas.

### Q: A frequency table has a relative-frequency column. How is it computed, what must it sum to, and why bother when you already have counts?
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** apply  **Id:** 84cb941c
**A:** Parts:
1. Relative frequency is the count divided by $$n$$.
2. The column sums to 1, or 100%.
3. It puts data sets of different sizes on one scale so their distributions can be compared.

Relative frequency is the count divided by n, and the column sums to 1 (100%). It puts data sets of different sizes on one scale so distributions can be compared. It is also the empirical version of a probability distribution, which Ch 3–4 use directly.

### Q: Write the two-step decision procedure for classifying any variable, then apply it to: marital status, finishing position in a race (1st/2nd/3rd), finishing time.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** derive  **Id:** 9aa600eb
**A:** Parts:
1. Step 1: if arithmetic on the values means nothing, it is categorical, nominal with no natural order and ordinal with one.
2. Step 2: if arithmetic means something, it is numerical, discrete for a countable list and continuous for any value in an interval.
3. Marital status is nominal.
4. Race position is ordinal.
5. Finishing time is continuous.

1. Does arithmetic on the values (differences, averages) mean anything? If no, it is categorical: nominal if there is no natural order, ordinal if there is.
2. If yes, it is numerical: discrete if the possible values form a countable list (counts), continuous if it can take any value in an interval (measurements).

Marital status: nominal. Race position: ordinal (ordered, but the gap from 1st to 2nd is not a fixed quantity). Finishing time: continuous.

### Q: Why is a postal code categorical even though it is made of letters and digits, and which kind of categorical? Give two other "numbers that are really labels".
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 331555ce
**A:** Parts:
1. Arithmetic on a postal code is meaningless, because its characters identify an area rather than measure anything.
2. It is nominal, since there is no natural order.
3. Two other examples from: student number, phone number, jersey number, SIN, product ID.

Arithmetic on it is meaningless — an "average postal code" or V6T + V5K has no interpretation; the characters identify an area, they don't measure anything. Nominal (no natural order). Others: student number, phone number, jersey number, SIN, product ID.

### Q: A student classifies "number of stars in a product review (1–5)" as discrete "because it's a count". What is the better classification and why?
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** critique  **Id:** 6af0c1ac
**A:** Key:
1. Star ratings are ordinal categorical, not discrete.
2. The stars are ranks, not counts of anything, so 4 stars is not twice 2 stars.
3. The gap from 1 to 2 stars need not equal the gap from 4 to 5.

Ordinal categorical. The stars are ranks, not counts of anything: 4 stars is not "twice" 2 stars, and the gap from 1 to 2 need not equal the gap from 4 to 5. Same for Likert scales (strongly disagree … strongly agree). Rule: numbers used as ordered labels are ordinal, not discrete.

### Q: Classify: (a) T-shirt size (S/M/L/XL) (b) phone number (c) temperature in °C.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 4d6fe49d
**A:** Parts:
1. (a) T-shirt size is ordinal.
2. (b) Phone number is nominal.
3. (c) Temperature in °C is continuous.

- (a) ordinal
- (b) nominal
- (c) continuous.

### Q: Classify: (a) number of goals in a match (b) eye colour (c) pain rating 0–10.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 9218e3ae
**A:** Parts:
1. (a) Number of goals in a match is discrete.
2. (b) Eye colour is nominal.
3. (c) Pain rating 0–10 is ordinal.

- (a) discrete
- (b) nominal
- (c) ordinal — a rating scale, ranks not counts.

### Q: For each variable name the display you would reach for and why: letter grade (A/B/C/D/F), study time in hours, pass/fail.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 268f3b26
**A:** Parts:
1. Letter grade is ordinal, so a bar chart with the bars in grade order.
2. Study time is continuous, so a histogram, or a dot plot if $$n$$ is small.
3. Pass/fail is nominal and binary, so a bar chart, or a pie since there are only two parts of one whole.

- Letter grade: ordinal, so a bar chart with bars in grade order (order matters, gaps between bars).
- Study time: continuous, so a histogram (bins on a number line, bars touch), or a dot plot if n is small.
- Pass/fail: nominal and binary, so a bar chart. A pie is defensible with only two parts of one whole.

### Q: For each statement, descriptive or inferential? Name the word that gives away each inferential one. (a) "The mean height of the 40 students in this class is 172 cm." (b) "Based on this class, UBC students average about 172 cm." (c) "Of 500 sampled bulbs, 3 were defective." (d) "The factory's defect rate is about 0.6% ± 0.7%."
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** apply  **Id:** 04da1ee8
**A:** Parts:
1. (a) is descriptive.
2. (b) is inferential: "UBC students" names a population larger than the 40 measured.
3. (c) is descriptive.
4. (d) is inferential: "the factory's rate" is a population parameter, and the $$\pm$$ is the uncertainty inference carries.

- (a) descriptive — a fact about the data in hand.
- (b) inferential — "UBC students" names a population larger than the 40 measured.
- (c) descriptive.
- (d) inferential — "the factory's rate" is a population parameter, and the ± is the uncertainty inference must carry. Giveaway: the claim reaches beyond the units actually measured, or attaches a margin of error.

### Q: Define population, sample, parameter and statistic.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** recall  **Id:** 6d1b83fe
**A:** Parts:
1. A population is the whole group of interest.
2. A sample is the subset actually measured.
3. A parameter is a number describing the population, such as $$\mu$$, $$p$$ or $$\sigma$$, usually unknown.
4. A statistic is a number computed from the sample, such as $$\bar{x}$$, $$\hat{p}$$ or $$s$$.

- Population: the whole group of interest.
- Sample: the subset actually measured.
- Parameter: a number describing the population ($$\mu$$, $$p$$, $$\sigma$$), usually unknown.
- Statistic: a number computed from the sample ($$\bar{x}$$, $$\hat{p}$$, $$s$$).

### Q: Of population, sample, parameter and statistic, which pair does descriptive statistics work with, and which pair does inference connect?
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** recall  **Id:** aa84ee94
**A:** Parts:
1. Descriptive statistics works with the sample and its statistics.
2. Inference uses a statistic to make a claim about the parameter, from sample to population.

Descriptive statistics works with the sample and its statistics. Inference uses a statistic to make a claim about the parameter, from sample to population.

### Q: A student says "descriptive statistics are the objective facts; inferential statistics are guesses." Correct each definition in one sentence, and name what inference adds so that it is not a guess.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** critique  **Id:** 24f53215
**A:** Parts:
1. Descriptive statistics organise, display and summarise the data you have, and claim things only about that data.
2. Inferential statistics draw conclusions about a population from a sample.
3. Inference is not a guess because it quantifies its own uncertainty, with a margin of error and confidence level or a p-value.
4. That uncertainty is computed under an explicit assumption about how the sample was drawn, such as random sampling.

- Descriptive: methods to organise, display and summarise the data you have (tables, graphs, mean, SD). Claims only about that data.
- Inferential: methods to draw conclusions about a population from a sample.

It is not a guess because it quantifies its own uncertainty (a margin of error and confidence level, or a p-value), computed under an explicit assumption about how the sample was drawn, such as random sampling.

### Q: Give an example where the descriptive summary is perfectly correct but any inference from it is worthless, and say what that shows inference depends on.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** apply  **Id:** beeca1e8
**A:** Parts:
1. An example with a self-selected sample, such as 52% of 1,000 visitors to a party's website supporting the party: the description of those 1,000 is exact, but generalising to Canadians is worthless.
2. Inference depends on how the sample was collected; random sampling justifies generalising and lets you compute the uncertainty.

A poll of 1,000 visitors to a political party's website finds 52% support the party. "52% of these 1,000" is exactly right as a description; "52% of Canadians" is worthless because the sample is self-selected, not representative. Inference depends on how the sample was collected — random sampling is what justifies generalising and what lets you compute the uncertainty.

### Q: If a census measures every member of the population, is there any inferential statistics left to do about that population? Explain.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** critique  **Id:** 0c56c87d
**A:** Key:
1. No, there is no inference left to do about that population.
2. The sample is the population, so each statistic is the parameter and there is no sampling uncertainty.
3. Inference reappears only to generalise beyond the census, such as to next year, a process or a larger population.

No. The "sample" is the population, so each statistic *is* the parameter and there is no sampling uncertainty — it is all descriptive. Inference reappears only if you want to generalise beyond the census (to next year, to a process, to a larger population).

### Q: You have 25 observations with minimum 175 and maximum 265 and want 5 intervals. Walk through building the histogram: range, interval width, what goes in the frequency table, and how the bars are drawn.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** derive  **Id:** 2b3cda0e
**A:** Parts:
1. The range is maximum minus minimum, $$265 - 175 = 90$$.
2. The width is the range over 5 intervals, $$\frac{90}{5} = 18$$.
3. The frequency table counts the observations in each equal-width interval.
4. Each interval gets one bar with height equal to its frequency or relative frequency, and the bars touch because the axis is a number line.

$$\text{Range} = 265 - 175 = 90$$. $$\text{Width} = 90 \div 5 = 18$$ (the deck then rounds to convenient equal-width bins 170–190, 190–210, … 250–270). Cut the range into equal-width intervals, count the observations in each to make the frequency table, then draw one bar per interval with height equal to its frequency (or relative frequency); bars touch because the axis is a number line. Label both axes and give a heading. A value that sits exactly on a boundary is counted in the interval where it is the upper end, so 230 goes in 210–230; lecture 3 gave that rule.

### Q: The lecture-2 slides split variables into categorical and quantitative. Give both definitions.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** recall  **Id:** b84c2bef
**A:** Parts:
1. Categorical: each observation belongs to one of a set of categories.
2. Quantitative: observations take numerical values that represent different magnitudes of the variable.

Categorical: each observation belongs to one of a set of categories. Quantitative: observations take numerical values that represent different magnitudes of the variable. The deck says "quantitative" where the notes say "numerical"; same thing.

### Q: Using the lecture-2 split into categorical (nominal or ordinal) and quantitative (discrete or continuous), classify: (a) number of siblings (b) county of residence (c) commute distance in km (d) blood type.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 4f0df74e
**A:** Parts:
1. (a) Number of siblings is quantitative discrete.
2. (b) County of residence is categorical nominal.
3. (c) Commute distance in km is quantitative continuous.
4. (d) Blood type is categorical nominal.

Siblings: quantitative, discrete. County: categorical, nominal. Commute km: quantitative, continuous. Blood type: categorical, nominal.

### Q: Give the three one-line characterisations of statistics from the "What is Statistics?" slide.
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** recall  **Id:** fa2482ac
**A:** Parts:
1. Statistics is a science involving study design, data collection, summarising and analysing data, interpreting results and drawing conclusions.
2. Statistics is the science of learning from data and of measuring, controlling and communicating uncertainty.
3. Statistics is a branch of applied mathematics dealing with data collection, organisation, analysis, interpretation and presentation.

Statistics is (1) a science involving the design of studies, data collection, summarising and analysing data, interpreting results and drawing conclusions; (2) the science of learning from data and of measuring, controlling and communicating uncertainty; (3) a branch of applied mathematics dealing with data collection, organisation, analysis, interpretation and presentation.

### Q: State the deck's definitions of a discrete and a continuous quantitative variable.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** recall  **Id:** 7e7c349e
**A:** Parts:
1. Discrete: the possible values form a set of separate numbers, such as 0, 1, 2, 3.
2. Continuous: the possible values form an interval.

Discrete: the possible values form a set of separate numbers, such as 0, 1, 2, 3, …. Continuous: the possible values form an interval.

### Q: Construct a dot plot for the midterm scores 10, 90, 95, 100, 65, 50, 60, 50, 90, 55, 60, 70 and read off the mode or modes.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** derive  **Id:** 4a5d4746
**A:** Key:
1. A number line labelled Grade from 0 to 100, with one dot per score stacked above its value.
2. The stacks are 10 (1), 50 (2), 55 (1), 60 (2), 65 (1), 70 (1), 90 (2), 95 (1) and 100 (1), with $$n = 12$$.
3. There are three modes, 50, 60 and 90, each appearing twice.

Horizontal number line labelled "Grade" from 0 to 100, one dot per score stacked above its value: 10 (1), 50 (2), 55 (1), 60 (2), 65 (1), 70 (1), 90 (2), 95 (1), 100 (1). $$n = 12$$. Three modes: 50, 60 and 90, each twice.

### Q: Give the symbols for the population mean, standard deviation and proportion, and for each one's sample version. Which are parameters, which are statistics, and which can you usually compute?
**Topic:** Descriptive vs inferential  **Lec:** 1–2  **Type:** recall  **Id:** 053918fc
**A:** Parts:
1. The population mean, standard deviation and proportion are $$\mu$$, $$\sigma$$ and $$p$$.
2. The sample versions are $$\bar{x}$$, $$s$$ and $$\hat{p}$$.
3. The population values are parameters.
4. The sample values are statistics.
5. You can always compute the statistics from the data in hand, while the parameters are usually unknown.

- The population mean $$\mu$$, the population standard deviation $$\sigma$$ and the population proportion $$p$$ are parameters. They describe the population.
- The sample mean $$\bar{x}$$, the sample standard deviation $$s$$ and the sample proportion $$\hat{p}$$ are statistics. They are computed from the sample.
- You can always compute the statistics from the data in hand. The parameters are usually unknown, because the population is too large, or infinite, to measure in full, and inference uses the statistics to estimate them.

### Q: Which of these is continuous? (a) the number of people waiting in a line (b) the number of speeding tickets a driver has (c) the weight of a dog (d) shoe size, sold in half sizes. Justify each.
**Topic:** 1a Types of data  **Lec:** 1–2  **Type:** apply  **Id:** 0772d0d9
**A:** Key:
1. Only (c), the weight of a dog, is continuous.
2. (a) and (b) are discrete because they are counts.
3. A weight can take any value in an interval; recording it to one decimal only reflects the scale's precision.
4. (d) Shoe size is discrete because 6, 6.5 and 7 are separate values with no size in between.

- (a) Discrete, because it is a count.
- (b) Discrete, because it is a count.
- (c) Continuous. A weight can take any value in an interval, and recording it to one decimal only reflects the scale's precision.
- (d) Discrete. The sizes 6, 6.5 and 7 are separate values with no size in between, even though some are not whole numbers.
- Only (c) is continuous. This was the lecture 2 iClicker, and (d) is his example of a discrete variable with fractions.

### Q: A stem-and-leaf plot says the leaf unit is 10. What value does the row 5 | 7 stand for, and can the value 692 be shown exactly? What does 5 | 7 mean if the leaf unit is 0.1?
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** apply  **Id:** a198bec1
**A:** Parts:
1. With a leaf unit of 10, the row 5 | 7 is 570.
2. 692 cannot be shown exactly: it goes on stem 6 with leaf 9, which stands for 690.
3. With a leaf unit of 0.1, the row 5 | 7 is 5.7.

- With a leaf unit of 10, the leaf counts tens and the stem counts hundreds, so 5 | 7 is 570.
- 692 cannot be shown exactly. It goes on stem 6 with leaf 9, which stands for 690, so the last digit is lost.
- With a leaf unit of 0.1, the row 5 | 7 is 5.7.
- When no leaf unit is stated, it is 1.

### Q: A survey question has 25 possible answers. Pie chart or bar chart, and how would you make the bars easiest to compare? Then say how exam percentages, which are numerical, could be shown in a pie chart at all.
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** apply  **Id:** 76292204
**A:** Parts:
1. A bar chart.
2. Sort the bars from tallest to shortest, which makes a Pareto chart.
3. Exam percentages must first be grouped into categories, such as letter-grade bands.
4. Each band then gets a slice sized by its percentage of students, and the percentages add to 100%.

- A bar chart. A pie with 25 slices cannot be read, while bar heights are easy to compare. This was the lecture 2 iClicker.
- Sort the bars from tallest to shortest. A sorted bar graph is called a Pareto chart.
- Exam percentages must first be grouped into categories, such as letter-grade bands. Each band then gets a slice sized by its percentage of students, and the percentages add to 100%.

## Lec 3 — Ch 1: histograms, shape, mean and median, range (logged 2026-09-14)

### Q: A histogram of household incomes peaks near $60k and has a tail stretching out to $500k. Name the shape, say which side the tail is on and where the peak sits, and state whether the mean is above or below the median. Justify the last part.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** f6482419
**A:** Key:
1. The shape is right-skewed.
2. The long tail is on the right, toward the high values, and the peak sits on the left.
3. The mean is above the median.
4. The few very large incomes drag the mean into the tail, while the median depends only on the middle of the ordered list.

Right-skewed (skewed to the right). The long tail is on the right, toward the high values, and the peak sits on the left. Mean > median: the few very large incomes add a lot to the sum, so the mean is dragged into the tail, while the median depends only on the middle of the ordered list and barely moves.

### Q: A student says "right-skewed means the hump is on the right side of the histogram." Correct the statement and give the rule for naming a skew.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** critique  **Id:** f527f9aa
**A:** Key:
1. Wrong way round: a right-skewed histogram has its long tail pointing right and its hump on the left.
2. Rule: the skew is named after the side with the longer, thinner tail, not after the peak.

Wrong way round. Skew is named after the long tail, not the peak: a right-skewed histogram has its long tail pointing right and its hump on the left. Rule: find the side with the longer, thinner tail; that side names the skew. Symmetric means the two sides are mirror images.

### Q: Define unimodal, bimodal and multimodal. Heights of all UBC students, men and women pooled, come out bimodal. Why, and what does that suggest you should do before summarising with one mean?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** 799b013f
**A:** Parts:
1. Unimodal has one clear peak.
2. Bimodal has two clear peaks.
3. Multimodal has more than two clear peaks.
4. Two peaks mean two subpopulations with different centres were mixed, here men and women.
5. Split the groups and summarise each one separately.

The type of mound counts the clear peaks: unimodal one, bimodal two, multimodal more than two. Two peaks usually mean two subpopulations with different centres have been mixed, here men and women. A single mean would land between the two peaks and describe almost nobody, so split the groups and summarise each.

### Q: A frequency table for five equal-width intervals reads 1, 2, 0, 10, 5. Do you drop the empty interval when you draw the histogram? What must the bar heights add to, and why do the bars touch?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** d35d0f44
**A:** Parts:
1. No, the empty interval stays on the axis with a bar of height zero.
2. The heights add to $$n = 18$$, or to 1 with relative frequencies.
3. The bars touch because the horizontal axis is a continuous number line and adjacent intervals share an endpoint.

No. The interval stays on the axis with a bar of height zero, so the gap in the data is visible, the same reason an empty stem stays in a stem-and-leaf plot. The heights add to $$n = 18$$ (or to 1 if you plotted relative frequencies). Bars touch because the horizontal axis is a continuous number line and adjacent intervals share an endpoint.

### Q: Exam scores: 95, 92, 90, 88, 85, 84, 80, 60, 40. Without drawing anything, say which way this is skewed, then compute the mean and median and check that they agree with your answer.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** derive  **Id:** acdc7fef
**A:** Key:
1. Left-skewed.
2. The mean is the sum over $$n$$: $$\bar{x} = \frac{714}{9}$$.
3. $$\bar{x} \approx 79.3$$.
4. The median is the 5th ordered value, 85.
5. The mean below the median confirms a left tail.

Most scores are high with two stragglers far below, so the long tail is on the left: left-skewed. The sum is 714 and $$n = 9$$, so $$\bar{x} = \frac{714}{9} \approx 79.3$$. The median is the 5th ordered value, 85. $$\text{Mean} < \text{median}$$, which is the signature of a left tail.

### Q: 40 observations run from 3.2 to 9.8 and you want 6 intervals. Compute the width, propose convenient equal-width intervals that cover the data, and state what the frequency column must sum to. What changes if you use 12 intervals instead?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** derive  **Id:** e6de22d7
**A:** Parts:
1. $$\text{Range} = 9.8 - 3.2 = 6.6$$, so the width is $$\frac{6.6}{6} = 1.1$$.
2. Round to a convenient width that covers the data, such as 1.2 from 3.0: 3.0–4.2, 4.2–5.4, up to 9.0–10.2.
3. The frequency column sums to $$n = 40$$.
4. With 12 intervals the width halves to about 0.55, giving more detail but bumpier bars and more near-empty intervals.

$$\text{Range} = 9.8 - 3.2 = 6.6$$, so $$\text{width} = \frac{6.6}{6} = 1.1$$. Round to a convenient width that still covers the data, for example 1.2 starting at 3.0: 3.0–4.2, 4.2–5.4, 5.4–6.6, 6.6–7.8, 7.8–9.0, 9.0–10.2, and say which endpoint each interval includes so a boundary value is counted once. The counts sum to $$n = 40$$. With 12 intervals the width halves to about 0.55: more detail but bumpier bars and more near-empty intervals. The number of intervals is a choice, and it changes how the shape looks.

### Q: State the median rule for odd and even n. Apply it to 12, 14, 15, 17, 20, 24, 24, 27, 29, then to the same list with 30 appended.
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** 3  **Type:** derive  **Id:** 1b61107a
**A:** Parts:
1. Order the data; for odd $$n$$ the median is the $$\frac{n+1}{2}$$-th value.
2. For even $$n$$, average the $$\frac{n}{2}$$-th and $$\left(\frac{n}{2}+1\right)$$-th values.
3. For $$n = 9$$ the median is the 5th value, 20.
4. With 30 appended, $$n = 10$$ and the median is $$\frac{20 + 24}{2} = 22$$.

Order the data first. Odd $$n$$: the median is the $$\frac{n+1}{2}$$-th value. Even $$n$$: average the $$\frac{n}{2}$$-th and $$\left(\frac{n}{2}+1\right)$$-th values. For $$n = 9$$ the median is the 5th value, 20. With 30 appended $$n = 10$$, so average the 5th and 6th values: $$\frac{20 + 24}{2} = 22$$.

### Q: The deck's example 4, 6, 8, 7, 5 hours has mean 6. Replace the 8 with 80 and recompute the mean and the median. What property of the median does this show, and what are the sample mean's symbol and formula?
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** 3  **Type:** derive  **Id:** ff2aa593
**A:** Parts:
1. The new mean is the new sum over $$n$$: $$\bar{x} = \frac{4 + 5 + 6 + 7 + 80}{5} = \frac{102}{5} = 20.4$$, up from 6.
2. The median stays 6, the middle of 4, 5, 6, 7, 80.
3. The median is resistant to extreme values and the mean is not.
4. The sample mean is $$\bar{x} = \frac{x_1 + \dots + x_n}{n}$$, the sum of the observations over how many there are.

Original: ordered 4, 5, 6, 7, 8, mean $$\frac{30}{5} = 6$$, median 6. After: 4, 5, 6, 7, 80, mean $$\frac{102}{5} = 20.4$$, median still 6. The median is resistant to extreme values; the mean is not. The sample mean is $$\bar{x} = \frac{x_1 + \dots + x_n}{n}$$, the sum of the observations divided by how many there are.

### Q: "The median is preferred for skewed data because it is the relative mean." Fix the reason, then give two situations where the mean is the better choice.
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** 3  **Type:** critique  **Id:** b1a8b21e
**A:** Key:
1. The median is preferred because it is resistant; there is no "relative mean".
2. Extreme values in the long tail drag the mean toward them, while the median stays near a typical observation.
3. The mean is better for roughly symmetric data with no outliers, where it is close to the median and uses every value.
4. The mean is better when you need a total, since $$\text{mean} \times n$$ gives the sum.

There is no "relative mean". The median is preferred because it is resistant: extreme values in the long tail drag the mean toward them, so the median stays closer to a typical observation. The mean is better when the distribution is roughly symmetric with no outliers (then $$\text{mean} \approx \text{median}$$ and the mean uses every value), and when you need a total, since $$\text{mean} \times n$$ gives the sum (total revenue, total hours).

### Q: A real-estate board reports that detached houses sold last month had a mean price of $2.4M and a median of $1.7M. What does the gap tell you about the shape of the price distribution, what causes it, and which number describes a typical house?
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** 3  **Type:** apply  **Id:** d5143ef5
**A:** Parts:
1. A mean well above the median means a long right tail, so the prices are right-skewed.
2. A few very expensive houses add a lot to the sum and pull the mean up, while the median only tracks the middle sale.
3. The median describes the typical house.

Mean well above median means a long right tail: right-skewed. A few very expensive houses add a lot to the sum and pull the mean up, while the median only tracks the middle sale. The median describes the typical house; the mean is inflated by the top end. Symmetric data would show $$\text{mean} \approx \text{median}$$, and $$\text{mean} < \text{median}$$ would mean a left tail.

### Q: Compute the mean, median and range of 48, 49, 50, 51, 52 and of 30, 40, 50, 60, 70. What does the comparison prove about describing a distribution?
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** derive  **Id:** bbf99540
**A:** Parts:
1. First set: mean 50, median 50, range 4.
2. Second set: mean 50, median 50, range 40.
3. Centre and spread are separate features, so a measure of centre alone does not describe a distribution.

First set: mean 50, median 50, range 4. Second set: mean 50, median 50, range 40. Centre and spread are separate features: two data sets can share a centre and differ completely in spread, so a measure of centre alone does not describe a distribution.

### Q: Define an outlier as the deck does. Compute the range of 70, 46, 62, 64, 15, 78, 56, 64, 69, 49, then recompute it with the 15 removed. What does that show, and which of mean and median reacts the same way?
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** apply  **Id:** 3a657e3f
**A:** Parts:
1. An outlier is an observation far from the rest of the data, unusually large or unusually small.
2. The range is maximum minus minimum, $$78 - 15 = 63$$.
3. Without the 15 the range is $$78 - 46 = 32$$.
4. One observation halved the range, because the range uses only the two extremes.
5. The mean reacts the same way, pulled toward the outlier, while the median barely moves.

An outlier is an observation far from the rest of the data, unusually large or unusually small. $$\text{Range} = 78 - 15 = 63$$. Without the 15 the minimum is 46 and the range is $$78 - 46 = 32$$. One observation halved it, because the range uses only the two extremes. The mean reacts the same way, pulled toward the outlier; the median barely moves.

### Q: Define centre and spread in one sentence each, name every measure of each you have so far, and say which measures and which display come next class.
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** recall  **Id:** 85f1550e
**A:** Parts:
1. Centre is a single value standing for a typical observation, where the data cluster.
2. The measures of centre so far are the mean and the median.
3. Spread is how far the observations sit from each other or from the centre, also called variability or dispersion.
4. The only measure of spread so far is the range.
5. Next class adds variance, standard deviation, the interquartile range and the boxplot.

Centre is a single value standing for a typical observation, where the data cluster: the measures so far are the mean and the median. Spread is how far the observations sit from each other or from the centre, also called variability or dispersion: the only measure so far is the range. Next class adds variance, standard deviation and the interquartile range, plus the boxplot that displays the median, quartiles and outliers.


### Q: A lab reports "range: 12 to 41". Is that the range as the course defines it? Give the correct value and say what a range of 0 would mean.
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** apply  **Id:** 30692fa2
**A:** Key:
1. No: the range is a single number, maximum minus minimum.
2. The range here is $$41 - 12 = 29$$.
3. A range of 0 means every observation is identical, so there is no spread.

No. The range is a single number, maximum minus minimum, so here it is $$41 - 12 = 29$$. "12 to 41" is the span of the data, not the range. A range of 0 means every observation is identical, so there is no spread at all.

### Q: Data: 3, 5, 5, 6, 7, 8, 40. Compute the mean, the median and the range. Then drop the 40 and recompute all three. Which measures changed a lot, which barely moved, and what is the word the course uses for a measure that barely moves?
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** derive  **Id:** b728b115
**A:** Parts:
1. With the 40: $$\bar{x} = \frac{74}{7} \approx 10.6$$, median 6, range 37.
2. Without the 40: $$\bar{x} = \frac{34}{6} \approx 5.7$$, median 5.5, range 5.
3. The mean and the range change a lot.
4. The median barely moves.
5. A measure that barely moves is called resistant.

With the 40: $$\bar{x} = \frac{74}{7} \approx 10.6$$, median 6, range 37. Without it: $$\bar{x} = \frac{34}{6} \approx 5.7$$, median 5.5, range 5. The mean and the range are pulled hard by the single extreme value, because the mean uses every value in its sum and the range uses only the two ends. The median barely moves because it only depends on the middle position. A measure that is not much affected by an outlier is called resistant, so the median is resistant and the mean and range are not.

### Q: Give the deck's definition of an outlier in one sentence, and say why the $$1.5 \times \text{IQR}$$ rule is not the definition.
**Topic:** 1d Centre vs spread (what each measures · range · same centre, different spread)  **Lec:** 3  **Type:** recall  **Id:** bd27276b
**A:** Parts:
1. An outlier is an observation that lies far from the rest of the data, unusually large or unusually small.
2. The $$1.5 \times \text{IQR}$$ fence is a later working rule for flagging candidates once quartiles exist, not the definition.

An outlier is an observation that lies far from the rest of the data, unusually large or unusually small. The $$1.5 \times \text{IQR}$$ fence is a later working rule for flagging candidates once quartiles are available, not the definition, and the deck introduces the idea before any fence: an outlier is identified by its distance from the bulk of the data, whatever tool is used to decide "far". On an exam, though, the $$1.5 \times \text{IQR}$$ rule from lecture 4 is how you decide which values count as outliers.

### Q: iClicker from lecture 3: the distribution of prices of detached houses sold in a city is (a) symmetric (b) left-skewed (c) right-skewed (d) bimodal. Pick one and justify it using the tail and the position of the mean relative to the median.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** aa1aa9c4
**A:** Key:
1. (c) right-skewed.
2. A small number of very expensive houses stretch the tail far to the right, toward the high values.
3. Those few pull the mean above the median, the signature of a right tail.

(c) right-skewed. Prices cannot go below zero and most houses cluster in a middle band, but a small number of very expensive houses stretch the tail far to the right, toward the high values. Those few pull the mean above the median, the signature of a right tail. Left-skewed would need a long tail of very cheap houses, and bimodal would need two separate clusters of prices.

### Q: The 25 hours-worked values include 230 and 250, and the intervals are 170–190, 190–210, 210–230, 230–250 and 250–270. Which interval gets each of those two values under the course's rule, and why must the rule stay the same at every boundary?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** faa8ade0
**A:** Parts:
1. A boundary value goes in the interval where it is the upper end, so 230 goes in 210–230.
2. 250 goes in 230–250, not 250–270.
3. The rule must be the same at every boundary, or some values get pushed up and others down and the counts stop describing the data.

- A value on a boundary goes in the interval where it is the upper end. So 230 goes in 210 to 230, and 250 goes in 230 to 250, not in 250 to 270.
- The rule must be the same at every boundary. Otherwise some boundary values get pushed up and others down, and the counts stop describing the data. The deck's counts of 1, 2, 7, 10 and 5 only come out with this rule.

### Q: You have 25 observations. Why would a histogram with 2 intervals, or with 10, be a poor choice, and what is the course's rule of thumb for the number of intervals?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** critique  **Id:** 320303c5
**A:** Parts:
1. Two bars cannot show a shape, a centre or a spread.
2. Ten intervals spread 25 values so thinly that most bars hold only 0 to 3 values and the shape gets lost.
3. The rule of thumb is 5 to 15 intervals, with more only for large data sets.

- Two bars cannot show a shape, a centre or a spread, which is the whole point of the graph.
- Ten intervals spread 25 values so thinly that most bars hold only 0 to 3 values, and the shape gets lost.
- The rule of thumb is 5 to 15 intervals, with more only for large data sets. For 25 values, 5 or 6 is about right, and the two give a similar picture.

### Q: A relative frequency histogram of resting heart rates for 400 people has intervals 50–60, 60–70, 70–80, 80–90 and 90–100 with bar heights 0.05, 0.20, 0.40, 0.25 and 0.10. Using the course's boundary rule, how many people had a rate of at most 80, and how many had a rate above 80?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** apply  **Id:** cde88afb
**A:** Key:
1. At most 80 is the first three bars, because 80 ends the 70–80 interval: $$(0.05 + 0.20 + 0.40) \times 400$$.
2. That is $$0.65 \times 400 = 260$$ people.
3. Above 80 is the last two bars: $$(0.25 + 0.10) \times 400 = 140$$ people.

- A rate of exactly 80 is in the 70–80 interval, the one it ends, so the people with a rate of at most 80 are the first three bars.

$$
\begin{aligned}
0.05 + 0.20 + 0.40 &= 0.65 \\
0.65 \times 400 &= 260
\end{aligned}
$$

- The people above 80 are the last two bars: $$0.25 + 0.10 = 0.35$$, and $$0.35 \times 400 = 140$$. As a check, $$260 + 140 = 400$$.
- This is the method from the lecture 3 iClicker: add the relative frequencies, then multiply by the number of people.

### Q: True or false, and justify: a bar chart of the number of students in each faculty, with the tallest bar on the right and the bars shrinking toward the left, shows a left-skewed distribution.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** 3  **Type:** critique  **Id:** d7671d60
**A:** Key:
1. False.
2. Skewness describes a numerical variable on a number line, so it is read from a histogram.
3. Faculties are categories with no fixed order, so the bars could be rearranged into any shape and the bar chart's shape means nothing.

False. Skewness describes a numerical variable on a number line, so it is read from a histogram. Faculties are categories with no fixed order, so the same bars could be rearranged into any shape, and the shape of a bar chart means nothing. This was the lecture 3 iClicker, and the answer was "none of these".

### Q: True or false, and justify: the median is always one of the data values.
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** 3  **Type:** critique  **Id:** 2c17eebb
**A:** Key:
1. False.
2. With an odd number of values the median is the middle value, so it is a data value.
3. With an even number it is the average of the two middle values, a data value only when those two are equal.

False. With an odd number of values the median is the middle value, so it is a data value. With an even number it is the average of the two middle values, which is a data value only when those two are equal. The list 12, 14, 15, 17, 20, 24, 24, 27, 29, 30 has median $$\frac{20 + 24}{2} = 22$$, and 22 is not in the list.

## Lec 4 — Ch 1: variability, percentiles and quartiles, box plots (logged 2026-09-16)

### Q: The deck's example: the hours five students spent studying per week are 4, 6, 8, 7, 5. From a blank page, compute the sample variance and the sample standard deviation, showing every deviation, and give the units of each.
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** 4  **Type:** derive  **Id:** b80ab733
**A:** Key:
1. Sample variance with $$\bar{x} = 6$$: $$s^2 = \frac{(-2)^2 + 0^2 + 2^2 + 1^2 + (-1)^2}{5 - 1}$$.
2. $$s^2 = \frac{10}{4} = 2.5$$.
3. $$s = \sqrt{2.5} \approx 1.58$$.
4. The variance is in $$\text{hours}^2$$ and the standard deviation is in hours.

$$\bar{x} = \frac{30}{5} = 6$$. Deviations $$-2, 0, 2, 1, -1$$; squares 4, 0, 4, 1, 1; sum 10.

$$
\begin{aligned}
s^2 &= \frac{10}{5 - 1} = 2.5 \text{ hours}^2 \\
s &= \sqrt{2.5} \approx 1.58 \text{ hours}
\end{aligned}
$$

The formula is $$s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1}$$. The shortcut $$\sum x_i^2 - n\bar{x}^2 = 190 - 180 = 10$$ gives the same sum.

### Q: Which statement about the sample standard deviation $$s$$ is false, and why? (a) $$s \ge 0$$, with $$s = 0$$ only when every observation is the same value. (b) $$s$$ has the same units as the data, and $$s^2$$ has those units squared. (c) $$s$$ is resistant: one extreme observation moves it about as little as it moves the median. (d) Strong skew or a few outliers can inflate $$s$$ a great deal.
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** 4  **Type:** critique  **Id:** c531c3a8
**A:** Key:
1. (c) is false: $$s$$ is not resistant.
2. $$s$$ squares every deviation, so one far-out value adds a huge term to the sum and also shifts $$\bar{x}$$ toward it.
3. The median only counts positions, so it barely moves.

(c) is false. $$s$$ squares every deviation from the mean, so one far-out value adds a huge term to the sum and also shifts $$\bar{x}$$ toward it; the median only counts positions, so it barely moves. (a), (b) and (d) are the deck's stated properties.

### Q: A sample of daily temperatures has mean 20 °C and variance 9. Every value is converted to Fahrenheit by $$y = \frac{9}{5}x + 32$$. Give the mean, variance and standard deviation in Fahrenheit, then state the general rule for $$y = a + bx$$ and say which constant affects which.
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** 4  **Type:** derive  **Id:** 2c008912
**A:** Key:
1. Use $$y = a + bx$$ with $$a = 32$$, $$b = 1.8$$: $$\bar{y} = 1.8(20) + 32$$, $$s_y^2 = 1.8^2(9)$$, $$s_y = 1.8(3)$$.
2. The mean is 68 °F.
3. The variance is 29.16 and the standard deviation is 5.4 °F.
4. The general rule is $$\bar{y} = a + b\,\bar{x}$$, $$s_y^2 = b^2 s_x^2$$ and $$s_y = |b|\,s_x$$.
5. The constant $$a$$ shifts the mean only, while $$b$$ scales the mean and scales the spread by $$|b|$$.

Mean $$1.8 \times 20 + 32 = 68$$ °F. Variance $$1.8^2 \times 9 = 29.16$$. $$s = 1.8 \times 3 = 5.4$$ °F. The general rule:

$$
\begin{aligned}
\bar{y} &= a + b\,\bar{x} \\
s_y^2 &= b^2 s_x^2 \\
s_y &= |b|\,s_x
\end{aligned}
$$

The added constant $$a$$ shifts the mean only; the multiplier $$b$$ scales the mean and scales the spread by $$|b|$$. Derivation: $$\bar{y} = \frac{1}{n}\sum (a + b x_i) = a + b\bar{x}$$, and each deviation $$y_i - \bar{y} = b(x_i - \bar{x})$$ gets squared.

### Q: Household incomes in a city are strongly right-skewed, with a handful of billionaires. Which pair should a report use for centre and spread? (a) mean and $$s$$ (b) median and IQR (c) mean and IQR (d) median and range. Justify, and say what happens to each of $$s$$, the median and the IQR if one billionaire's income doubles.
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** 4  **Type:** apply  **Id:** 485e2fa5
**A:** Key:
1. (b) median and IQR.
2. The median and the IQR are set by positions in the sorted data, so the tail cannot drag them.
3. The mean and $$s$$ use every value's distance from the mean and are inflated by the tail.
4. If one billionaire's income doubles, $$s$$ rises sharply.
5. The median and the IQR do not change at all.

(b). The median and the IQR are set by positions in the sorted data, so the tail cannot drag them; the mean and $$s$$ use every value's distance from the mean and are inflated by the tail. The range is worse still, built from the two extremes. If one billionaire's income doubles, $$s$$ rises sharply because of the larger squared deviation, while the median and the IQR do not change at all.

### Q: Sorted data from the deck ($$n = 20$$): 12 14 17 22 22 24 25 26 27 29 30 31 33 34 35 35 39 40 42 59. Using the deck's $$np + 0.5$$ rule, compute $$Q_1$$, the median and $$Q_3$$, then the IQR. Show the value of $$np + 0.5$$ each time.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** derive  **Id:** 243ff6ba
**A:** Key:
1. For $$Q_1$$, $$np + 0.5 = 20 \times 0.25 + 0.5 = 5.5$$, so $$Q_1 = \frac{x_{(5)} + x_{(6)}}{2}$$.
2. $$Q_1 = \frac{22 + 24}{2} = 23$$.
3. The median's position is 10.5, so it is $$\frac{29 + 30}{2} = 29.5$$.
4. The position for $$Q_3$$ is 15.5, so $$Q_3 = \frac{35 + 35}{2} = 35$$.
5. $$\text{IQR} = 35 - 23 = 12$$.

For $$p = 0.25$$, $$np + 0.5 = 20 \times 0.25 + 0.5 = 5.5$$, not an integer, so average the 5th and 6th values. For $$p = 0.5$$ it is 10.5, and for $$p = 0.75$$ it is 15.5.

$$
\begin{aligned}
Q_1 &= \frac{x_{(5)} + x_{(6)}}{2} = \frac{22 + 24}{2} = 23 \\[4pt]
\text{median} &= \frac{x_{(10)} + x_{(11)}}{2} = \frac{29 + 30}{2} = 29.5 \\[4pt]
Q_3 &= \frac{x_{(15)} + x_{(16)}}{2} = \frac{35 + 35}{2} = 35
\end{aligned}
$$

$$\text{IQR} = 35 - 23 = 12$$.

### Q: Sorted data, $$n = 15$$: 3 5 7 8 10 12 14 15 18 20 22 25 27 30 33. Find $$Q(0.3)$$, $$Q(0.35)$$ and $$Q(0.9)$$ by the deck's rule. Then say in words what the value of $$Q(0.3)$$ means and check it against the data.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** apply  **Id:** 94225260
**A:** Parts:
1. $$Q(0.3)$$: $$15 \times 0.3 + 0.5 = 5$$, an integer, so $$Q(0.3) = x_{(5)} = 10$$.
2. $$Q(0.35)$$: the position is 5.75, so $$Q(0.35) = \frac{x_{(5)} + x_{(6)}}{2} = \frac{10 + 12}{2} = 11$$.
3. $$Q(0.9)$$: the position is 14, so $$Q(0.9) = x_{(14)} = 30$$.
4. $$Q(0.3) = 10$$ means about 30% of the observations are smaller than 10.
5. Check: four of fifteen values (3, 5, 7, 8) are below 10, which is 27%.

$$Q(0.3)$$: $$15 \times 0.3 + 0.5 = 5$$, an integer, so $$Q(0.3) = x_{(5)} = 10$$. $$Q(0.35)$$: $$5.25 + 0.5 = 5.75$$, between 5 and 6, so $$Q(0.35) = \frac{x_{(5)} + x_{(6)}}{2} = \frac{10 + 12}{2} = 11$$, the plain average, not a weighted value like 11.5. $$Q(0.9)$$: $$13.5 + 0.5 = 14$$, so $$Q(0.9) = x_{(14)} = 30$$. $$Q(0.3) = 10$$ means about 30% of the observations are smaller than 10: four of fifteen are (3, 5, 7, 8), which is 27%, close to 30%.

### Q: Sorted data: 4, 7, 9, 12, 15, 18, 22, 30, 41. Using the course's $$np + 0.5$$ rule:
- Find the position and value of the 40th percentile.
- Find $$Q_1$$ and $$Q_3$$, then the IQR.
- Say what you do when $$np + 0.5$$ lands on a whole number versus a half.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** derive  **Id:** 4291075d
**A:** Parts:
1. The 40th percentile's position is $$9 \times 0.40 + 0.5 = 4.1$$, between the 4th and 5th values, so it is $$\frac{12 + 15}{2} = 13.5$$.
2. $$Q_1$$ has position 2.75, so $$Q_1 = \frac{7 + 9}{2} = 8$$.
3. $$Q_3$$ has position 7.25, so $$Q_3 = \frac{22 + 30}{2} = 26$$.
4. $$\text{IQR} = 26 - 8 = 18$$.
5. A whole-number position takes that ordered value; any other position averages the two ordered values on either side.

$$n = 9$$. 40th percentile: $$9 \times 0.40 + 0.5 = 4.1$$, between the 4th and 5th values, so $$\frac{12 + 15}{2} = 13.5$$ by the course's averaging rule for any non-integer position. $$Q_1$$: $$9 \times 0.25 + 0.5 = 2.75$$, so $$\frac{7 + 9}{2} = 8$$. $$Q_3$$: $$9 \times 0.75 + 0.5 = 7.25$$, so $$\frac{22 + 30}{2} = 26$$. $$\text{IQR} = 26 - 8 = 18$$. A whole-number position means take that ordered value; anything else means average the two ordered values on either side.

### Q: For the same $$n = 15$$ data, compute $$Q_1$$ two ways: with the $$np + 0.5$$ rule, and as the median of the lower half of the data (the seven values below the median). Do they agree? What does the deck say about this, and which rule do you use on a computation question?
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** apply  **Id:** d8ec254b
**A:** Parts:
1. By the rule the position is $$15 \times 0.25 + 0.5 = 4.25$$, so $$Q_1 = \frac{x_{(4)} + x_{(5)}}{2} = \frac{8 + 10}{2} = 9$$.
2. The lower half 3, 5, 7, 8, 10, 12, 14 has median 8.
3. The two methods disagree.
4. Different textbooks and software use slightly different quartile rules, so sources can differ.
5. Use the $$np + 0.5$$ rule unless the question fixes another rule.

$$np + 0.5$$ rule: $$15 \times 0.25 + 0.5 = 4.25$$, so $$Q_1 = \frac{x_{(4)} + x_{(5)}}{2} = \frac{8 + 10}{2} = 9$$. The lower half 3, 5, 7, 8, 10, 12, 14 has median 8. They disagree. The deck says different textbooks and software use slightly different quartile rules, so sources can differ. The $$np + 0.5$$ rule is the procedure the deck states, so use it unless the question fixes another rule. For the deck's own 20-value example the two rules happen to agree.

### Q: The 75th percentile of a data set is (a) the value three quarters of the way from the minimum to the maximum (b) a value with 75% of the observations at or below it (c) the mean of the top quarter of the data (d) the same thing as $$Q_1$$. Pick one, show with the data 1, 2, 3, 4, 5, 6, 7, 100 why (a) is wrong, and name the three quartiles as percentiles.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** apply  **Id:** 3f77523e
**A:** Key:
1. (b), a value with 75% of the observations at or below it.
2. Percentiles count observations, not distance along the range, and three quarters of the way from 1 to 100 is about 75.
3. By the rule the position is $$8 \times 0.75 + 0.5 = 6.5$$, so the 75th percentile is $$\frac{6 + 7}{2} = 6.5$$.
4. $$Q_1$$ is the 25th percentile, $$Q_2$$ (the median) the 50th and $$Q_3$$ the 75th.

(b). Percentiles count observations, not distance along the range. For 1, 2, 3, 4, 5, 6, 7, 100 the point three quarters of the way from 1 to 100 is about 75, but by the $$np + 0.5$$ rule the position is $$8 \times 0.75 + 0.5 = 6.5$$, so the 75th percentile is $$\frac{x_{(6)} + x_{(7)}}{2} = \frac{6 + 7}{2} = 6.5$$. $$Q_1$$ is the 25th percentile, $$Q_2$$ (the median) is the 50th and $$Q_3$$ is the 75th.

### Q: Twenty marks have $$Q_1 = 23$$ and $$Q_3 = 35$$. Compute the fences for the $$1.5 \times \text{IQR}$$ rule, state the rule in words, and say which of the marks 4, 5, 52, 53, 59 are outliers.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** apply  **Id:** e7afbd5c
**A:** Key:
1. $$\text{IQR} = 35 - 23 = 12$$ and $$1.5 \times \text{IQR} = 18$$, so the fences are $$23 - 18$$ and $$35 + 18$$.
2. The lower fence is 5 and the upper fence is 53.
3. An outlier lies more than $$1.5 \times \text{IQR}$$ below $$Q_1$$ or more than $$1.5 \times \text{IQR}$$ above $$Q_3$$.
4. 4 and 59 are outliers.
5. 5, 52 and 53 are not outliers, since 5 and 53 sit exactly on the fences rather than beyond them.

$$\text{IQR} = 12$$ and $$1.5 \times \text{IQR} = 18$$, so the fences are:

$$
\begin{aligned}
\text{lower fence} &= 23 - 18 = 5 \\
\text{upper fence} &= 35 + 18 = 53
\end{aligned}
$$

An observation is an outlier if it falls more than $$1.5 \times \text{IQR}$$ below $$Q_1$$ or more than $$1.5 \times \text{IQR}$$ above $$Q_3$$. 4 is an outlier (more than 18 below $$Q_1$$); 5 is not (exactly 18 below, not more); 52 and 53 are not; 59 is (more than 18 above $$Q_3$$).

### Q: Build the box plot for the deck's 20 values (12 14 17 22 22 24 25 26 27 29 30 31 33 34 35 35 39 40 42 59). Give the five-number summary, the fences, where each whisker ends, and any point plotted separately. Then say what the plot shows about shape.
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** derive  **Id:** 4ce6fb12
**A:** Key:
1. The five-number summary is min 12, $$Q_1 = 23$$, median 29.5, $$Q_3 = 35$$ and max 59.
2. $$\text{IQR} = 12$$, so the fences are $$23 - 18 = 5$$ and $$35 + 18 = 53$$.
3. 59 is above 53, so it is plotted separately beyond the whisker as an outlier.
4. The left whisker ends at 12 and the right whisker at 42, the most extreme values inside the fences.
5. The median sits almost centrally in the box, so the middle is roughly symmetric, with the single high outlier the only sign of a right tail.

Five-number summary: min 12, $$Q_1$$ 23, median 29.5, $$Q_3$$ 35, max 59. IQR 12, fences 5 and 53. 59 is above 53, so it is drawn as a star beyond the whisker. The left whisker ends at 12, the smallest value inside the fences; the right whisker ends at 42, the largest value at or under 53. The box runs from 23 to 35 with a line at 29.5. The median sits almost centrally in the box and the left whisker (11 long) is a little longer than the right (7 long), so the middle of the data is roughly symmetric; the single high outlier is the only sign of a right tail.

### Q: "The whiskers of a box plot always run to the minimum and the maximum of the data, and the median line always sits in the middle of the box." Correct both halves. Then: a box plot's right whisker ends at 42 but the data's maximum is 59. What must be true?
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** critique  **Id:** 75f7ce0a
**A:** Parts:
1. Whiskers end at the most extreme observations still inside the fences $$Q_1 - 1.5 \times \text{IQR}$$ and $$Q_3 + 1.5 \times \text{IQR}$$, so they reach the minimum and maximum only when there are no outliers.
2. The median line sits wherever the median falls, so it is central only when the middle half of the data is symmetric.
3. 59 lies above the upper fence and is an outlier plotted on its own.
4. 42 is the largest observation inside the upper fence.

Whiskers end at the most extreme observations still inside the fences $$Q_1 - 1.5 \times \text{IQR}$$ and $$Q_3 + 1.5 \times \text{IQR}$$; they reach the minimum and maximum only when there are no outliers, and they never extend to the fences themselves. The median line sits wherever the median falls between $$Q_1$$ and $$Q_3$$, so it is central only when the middle half of the data is symmetric. If the whisker stops at 42 while the maximum is 59, then 59 lies above the upper fence and is an outlier plotted on its own, and 42 is the largest observation inside the fence.

### Q: A box plot has its median line close to $$Q_1$$, the left edge of the box, and a right whisker much longer than the left one. The distribution is most likely (a) symmetric (b) left-skewed (c) right-skewed (d) bimodal. Pick one, say what in the plot tells you, and explain why (d) can never be read off a box plot.
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** apply  **Id:** a9fa7744
**A:** Key:
1. (c) right-skewed.
2. The median near $$Q_1$$ means the lower half of the data is crammed into a short interval below the median.
3. The upper half stretches far to the right, so the long tail is on the high side.
4. A box plot cannot show bimodality because it collapses the data to five numbers and hides the shape between them.

(c). The lower half of the data is crammed into a short interval below the median while the upper half stretches far to the right, so the long tail is on the high side: right-skewed. Outliers do not move the median line; the crowding of the middle half does. A box plot cannot show bimodality because it collapses the data to five numbers and hides the shape between them; that is what a histogram is for.

### Q: The deck shows side-by-side box plots of chemistry and physics grades. Name three things you can compare directly from them, one thing you cannot see, and the situation where a histogram is the better choice.
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** apply  **Id:** 923ba9ed
**A:** Parts:
1. You can compare the centres, from the median lines.
2. You can compare the spreads, from the box length (the IQR) and the whisker span.
3. You can compare the skew and the outliers of each group, all on one scale.
4. You cannot see the shape between the five numbers: modality, gaps, or how many observations each group has.
5. Use a histogram when the shape of one distribution is the point, especially to check for two humps.

You can compare the centres (median lines), the spreads (box length, which is the IQR, and whisker span), and the skew and outliers of each group, all on one scale. You cannot see the shape between the five numbers: modality, gaps, or how many observations each group has. Use a histogram when the shape of one distribution is the point, especially to check for two humps.

### Q: Every score in a class gets 5 bonus points. Say what happens to the mean, the median, $$Q_1$$, $$Q_3$$, the IQR, the range and the standard deviation. Then answer again for multiplying every score by 1.1 instead.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 4  **Type:** apply  **Id:** bc41eefe
**A:** Parts:
1. Adding 5 moves the mean, the median, $$Q_1$$ and $$Q_3$$ up by 5.
2. Adding 5 leaves the IQR, the range and the standard deviation unchanged.
3. Multiplying by 1.1 multiplies every measure of position by 1.1.
4. Multiplying by 1.1 also multiplies the IQR, the range and the standard deviation by 1.1.

- Adding 5 moves every value up by 5, so every measure of position moves up by 5: the mean, the median, $$Q_1$$ and $$Q_3$$.
- The measures of spread stay the same, because the distances between values do not change: the IQR, the range and the standard deviation. This was the lecture 4 iClicker, with answer (e).
- Multiplying by 1.1 multiplies every measure of position by 1.1, and every measure of spread by 1.1 too, since every distance grows by 10%. The variance is multiplied by $$1.1^2 = 1.21$$.

### Q: Two smooth density curves on the same axes have the same centre, and one is much narrower than the other. Which one must have the higher peak, and why? Which has the larger standard deviation?
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** 4  **Type:** apply  **Id:** 49745e65
**A:** Parts:
1. The narrower curve must have the higher peak.
2. The area under each curve is the total probability, 1, so a curve squeezed into a narrower range must rise higher.
3. The wider curve has the larger standard deviation.

- The narrower curve must have the higher peak. The area under each curve is the total probability, 1, so a curve squeezed into a narrower range has to rise higher to keep the same area.
- The wider curve has the larger standard deviation, because its values spread farther from the centre.
- Drawing the narrow curve with the lower peak on the same scale is wrong. He made this point in lecture 4, ahead of Chapter 4.

### Q: From a box plot alone, which of these can you read: the median, the mean, the IQR, the range, and whether there are outliers? Say why for any you cannot.
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** recall  **Id:** 2a1915a5
**A:** Key:
1. Everything but the mean can be read: the median, the IQR, the range and the outliers.
2. The mean cannot be read, because a box plot is built from the five-number summary and the fences, none of which uses it.

- The median is the line inside the box.
- The IQR is the length of the box, from $$Q_1$$ to $$Q_3$$.
- The range is the distance from the lowest point drawn to the highest, counting any outliers plotted beyond the whiskers.
- Outliers are the stars or circles beyond the whiskers.
- The mean cannot be read. A box plot is built from the five-number summary and the fences, and none of them uses the mean.

## WeBWorK 1 — Ch 1 (opened Sep 14, due Tue Sep 22; banked 2026-09-16, numbers changed)

### Q: WeBWorK-style. A histogram of exam scores has bins 40–50: 1, 50–60: 2, 60–70: 4, 70–80: 9, 80–90: 17, 90–100: 12. Is the data skewed right, symmetric or skewed left, and is the mean bigger than the median, smaller, or about equal? Answer in the WeBWorK form (SKEWED LEFT, MEDIAN, and so on) and justify from the tail.
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** WW1  **Type:** apply  **Id:** 314b15b1
**A:** Key:
1. SKEWED LEFT.
2. The peak is at 80–90 and the counts fade slowly toward the low scores (4, 2, 1), so the long tail points left.
3. MEDIAN is the bigger one, because a left tail drags the mean below the median.

SKEWED LEFT and MEDIAN. The peak sits at 80–90 and the counts fade slowly toward the low scores (4, 2, 1), so the long tail points left. A left tail drags the mean below the median, so the median is the bigger one. WeBWorK 1's version showed the mirror image: a right-skewed histogram with the mean bigger.

### Q: WeBWorK-style. 120 students report how much cash they are carrying. Bins in dollars: 0–10: 48, 10–20: 37, 20–30: 22, 30–40: 6, 40–50: 2, 50–60: 0, 60–70: 1, 70–80: 2, 80–90: 1, 90–100: 1. (a) How many students carry under $10? (b) Is the histogram symmetric, skewed right, skewed left, or none of these? (c) Is the share carrying over $30 above 30%, between 20% and 30%, about 10%, or less than 3%?
**Topic:** 1d Shape of a histogram (construction · empty bins · mounds · symmetric vs skewed · outliers)  **Lec:** WW1  **Type:** apply  **Id:** b41e4a50
**A:** Parts:
1. (a) 48 students, the first bar.
2. (b) Skewed right.
3. (c) Over 30 dollars is every bar from 30–40 up: $$\frac{6 + 2 + 0 + 1 + 2 + 1 + 1}{120} = \frac{13}{120} = 10.8\%$$, so about 10%.

(a) 48, the first bar. (b) Skewed right: the tallest bars are at the low end and a thin tail of bars runs out to $100. (c) About 10%: over $30 means every bar from 30–40 up, $$6 + 2 + 0 + 1 + 2 + 1 + 1 = 13$$ students, and $$\frac{13}{120} = 10.8\%$$. Read the bar heights, add the ones in the range, then divide by the class size; do not eyeball the width of the tail.

### Q: WeBWorK-style. Forty rivets have mean length 7.240 and standard deviation 0.312, both in hundredths of an inch. Head office wants millimetres, and one inch is 2.54 cm. Give the mean and the standard deviation in mm to three significant figures, and name the rule you used.
**Topic:** 1b Variance and standard deviation (n − 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** WW1  **Type:** derive  **Id:** d10f3fee
**A:** Key:
1. Multiply by $$b = 0.254$$ mm per hundredth of an inch with $$a = 0$$: mean $$7.240 \times 0.254$$, SD $$0.312 \times 0.254$$.
2. The mean is 1.84 mm.
3. The standard deviation is 0.0792 mm.
4. The rule: for $$y = a + bx$$, $$\bar{y} = a + b\,\bar{x}$$ and $$s_y = |b|\,s_x$$.

One hundredth of an inch is $$\frac{25.4}{100} = 0.254$$ mm, so every value is multiplied by $$b = 0.254$$ with no shift ($$a = 0$$). Mean $$7.240 \times 0.254 = 1.84$$ mm. Standard deviation $$0.312 \times 0.254 = 0.0792$$ mm. Rule: for $$y = a + bx$$, $$\bar{y} = a + b\,\bar{x}$$ and $$s_y = |b|\,s_x$$, with the variance scaling by $$b^2$$. A shift alone would leave $$s$$ unchanged.

### Q: WeBWorK-style. A boxplot of the lifetimes in months of 30 light bulbs has its lower whisker ending at 2.1, a box from 10.2 to 43.7 with the heavy line at 25.0, and its upper whisker ending at 89.6, with no separate points. Which of 10.2, 25.0, 30.3, 43.7, 89.6 is the median? Give the IQR, say whether 89.6 is an outlier, and say what the 30.3 could be.
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** WW1  **Type:** apply  **Id:** 755f7910
**A:** Parts:
1. The median is the heavy line inside the box, 25.0.
2. $$\text{IQR} = 43.7 - 10.2 = 33.5$$.
3. The upper fence is $$43.7 + 1.5 \times 33.5 = 93.95$$, so 89.6 is inside it and is not an outlier.
4. 30.3 could be the mean, which a boxplot never shows.

The median is the heavy line inside the box, 25.0. The box edges are $$Q_1 = 10.2$$ and $$Q_3 = 43.7$$, and the whisker ends are the minimum and the maximum. $$\text{IQR} = 43.7 - 10.2 = 33.5$$. The upper fence is $$43.7 + 1.5 \times 33.5 = 93.95$$, so 89.6 is inside it and is not an outlier, which is why the whisker reaches it. 30.3 appears nowhere on the plot. It could be the mean, which a boxplot never shows: here the mean sits above the median because the upper half is stretched out, and 30.3 is above 25.0.

### Q: WeBWorK-style, three quick MC. (a) If a distribution is skewed to the left, is the mean less than, greater than, or equal to the median? (b) What percent of the observations lie at or below the third quartile? (c) Which is most affected when an extreme high outlier is added: the standard deviation, the median, or the IQR?
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** WW1  **Type:** apply  **Id:** f6f4d915
**A:** Parts:
1. (a) The mean is less than the median.
2. (b) 75%.
3. (c) The standard deviation.

(a) Less than: the left tail pulls the mean down. (b) 75%, since Q3 is the 75th percentile; the box between Q1 and Q3 holds the middle 50%. (c) The standard deviation, because it squares the outlier's distance from the mean; the median and the IQR depend only on positions in the sorted data and barely move. WeBWorK 1 asked the mirror versions: right skew, the 50% between Q1 and Q3, and the least affected measure.

### Q: WeBWorK-style. A survey asks Vancouver renters from different neighbourhoods and building types what they pay in monthly rent. What is the variable of interest: (A) the renters, (B) the neighbourhood, (C) the building type, (D) the monthly rent paid by a renter? Say what the other three are, and classify the variable.
**Topic:** 1a Types of data (categorical nominal/ordinal · numerical discrete/continuous)  **Lec:** WW1  **Type:** apply  **Id:** 4d45cdef
**A:** Key:
1. (D), the monthly rent paid by a renter.
2. The renters are the individuals, the units the data are collected on.
3. Neighbourhood and building type are other variables describing them, both categorical.
4. Monthly rent is numerical and continuous.

(D). The variable of interest is the quantity the survey measures on each individual. The renters are the individuals, the units the data are collected on; neighbourhood and building type are other variables describing them, both categorical. Monthly rent is numerical and continuous, a dollar amount that can take any value in a range.

### Q: WeBWorK-style. Four people's weekly incomes are $1450, $2100, $1700 and $212000. Compute the mean and the median, then say which better represents these people's income and why.
**Topic:** 1b Mean and median (median rule for odd and even n · skew pulls the mean · which to report)  **Lec:** WW1  **Type:** derive  **Id:** ffab2d7c
**A:** Parts:
1. The mean is the sum over 4: $$\frac{1450 + 2100 + 1700 + 212000}{4} = \frac{217250}{4} = \$54{,}312.50$$.
2. With even $$n = 4$$ the median averages the 2nd and 3rd sorted values: $$\frac{1700 + 2100}{2} = \$1{,}900$$.
3. The median better represents these people's income.
4. Three of the four earn near $$\$1{,}900$$, while the one outlier drags the mean to a figure nobody earns.

The mean:

$$
\begin{aligned}
\text{mean} &= \frac{1450 + 2100 + 1700 + 212000}{4} \\
&= \frac{217250}{4} = \$54{,}312.50
\end{aligned}
$$

Sorted: 1450, 1700, 2100, 212000; $$n = 4$$ is even, so the median is the average of the 2nd and 3rd values, $$\frac{1700 + 2100}{2} = \$1{,}900$$. The median: three of the four people earn near $1,900, while the one outlier drags the mean to a figure nobody earns.

### Q: WeBWorK-style. A stemplot of nine physics point totals out of 200 reads 12 | 3 7, 13 | 0 4 9, 14 | 2 5, 15 | (empty), 16 | 1, 17 | 8. (a) Write out the data set. (b) This stemplot is most like which display: a time plot, a histogram with classes 120–130, 130–140 and so on, a boxplot, or the five-number summary? (c) Give the lowest score as a percentage of the total possible.
**Topic:** 1b–c Displays: freq table, pie, bar, dot plot, stem-and-leaf  **Lec:** WW1  **Type:** apply  **Id:** 8ffcad05
**A:** Parts:
1. (a) The data are 123, 127, 130, 134, 139, 142, 145, 161, 178.
2. (b) A histogram with classes 120–130, 130–140 and so on.
3. (c) $$\frac{123}{200} = 61.5\%$$.

(a) 123, 127, 130, 134, 139, 142, 145, 161, 178: the stem is the hundreds and tens digits, the leaf the ones digit. (b) A histogram with classes 120–130, 130–140 and so on: each stem is a class and the row length is its bar, only with the actual values kept, and the empty stem 15 is an empty bin. (c) $$\frac{123}{200} = 61.5\%$$.

## Lec 5 — Ch 3: sets and probability, the addition rule (logged 2026-09-19 from the posted deck)

### Q: A fair coin is flipped three times. Write the sample space, list the outcomes of $$A$$ = "at least two tails" and $$B$$ = "exactly two heads", say whether $$A$$ and $$B$$ are disjoint, and find $$P(A \cup B)$$.
**Topic:** 2b Sample space and events (random experiment · S as a set · event as a subset · discrete, continuous and bivariate S · equally likely counting)  **Lec:** 5  **Type:** apply  **Id:** 35286dce
**A:** Parts:
1. $$S$$ is eight equally likely outcomes: HHH, HHT, HTH, HTT, THH, THT, TTH, TTT.
2. $$A$$ is {TTT, TTH, THT, HTT}.
3. $$B$$ is {HHT, HTH, THH}.
4. $$A$$ and $$B$$ are disjoint.
5. Because they are disjoint, $$P(A \cup B) = \frac{4}{8} + \frac{3}{8} = \frac{7}{8}$$.

$$S$$ = {HHH, HHT, HTH, HTT, THH, THT, TTH, TTT}, eight equally likely outcomes. $$A$$ = {TTT, TTH, THT, HTT} and $$B$$ = {HHT, HTH, THH}. An outcome with exactly two heads has exactly one tail, so nothing is in both and $$A$$ and $$B$$ are disjoint. Then:

$$
P(A \cup B) = P(A) + P(B) = \frac{4}{8} + \frac{3}{8} = \frac{7}{8}
$$

The only outcome left out is HHH, which checks: $$1 - \frac{1}{8}$$.

### Q: Write the sample space for (i) the number of auto accidents in BC next year and (ii) the lifetimes in hours of two components, $$(X_1, X_2)$$. For each, say whether $$S$$ is discrete or continuous, finite or infinite, and univariate or bivariate. Then write the events "more than 100 accidents" and, for a system that runs only while both components run, "the system fails within 10 hours".
**Topic:** 2b Sample space and events (random experiment · S as a set · event as a subset · discrete, continuous and bivariate S · equally likely counting)  **Lec:** 5  **Type:** apply  **Id:** 4b28b2a7
**A:** Parts:
1. (i) $$S = \{0, 1, 2, 3, \dots\}$$, which is discrete, infinite and univariate.
2. (ii) $$S = \{(x_1, x_2) : x_1 \ge 0,\ x_2 \ge 0\}$$, which is continuous, infinite and bivariate.
3. More than 100 accidents is $$\{101, 102, 103, \dots\}$$.
4. The system fails within 10 hours as soon as either component does: $$\{(x_1, x_2) : 0 \le x_1 < 10 \text{ or } 0 \le x_2 < 10\}$$.

(i) $$S = \{0, 1, 2, 3, \dots\}$$: discrete, infinite, univariate. More than 100 accidents is $$\{101, 102, 103, \dots\}$$. (ii) $$S = \{(x_1, x_2) : x_1 \ge 0,\ x_2 \ge 0\}$$: continuous, infinite, bivariate. The system fails within 10 hours as soon as either component does, so the event and its complement (the system still running at 10 hours) are:

$$
\begin{aligned}
\text{fails} &= \{(x_1, x_2) : 0 \le x_1 < 10 \text{ or } 0 \le x_2 < 10\} \\
\text{runs} &= \{x_1 \ge 10 \text{ and } x_2 \ge 10\}
\end{aligned}
$$

The "or" in the event becomes "and" in the complement.

### Q: Two fair dice are rolled. Describe the sample space and its size, then find $$P(\text{the sum is } 7)$$ and $$P(\text{the sum is at least } 10)$$.
**Topic:** 2b Sample space and events (random experiment · S as a set · event as a subset · discrete, continuous and bivariate S · equally likely counting)  **Lec:** 5  **Type:** apply  **Id:** 2c6c48ec
**A:** Parts:
1. $$S$$ is the 36 equally likely ordered pairs (first die, second die).
2. Sum 7 has six outcomes, (1,6) through (6,1), so $$P = \frac{6}{36} = \frac{1}{6}$$.
3. Sum at least 10 has $$3 + 2 + 1 = 6$$ outcomes, so $$P = \frac{6}{36} = \frac{1}{6}$$.

$$S$$ is the 36 ordered pairs (first die, second die), all equally likely. Sum 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), six outcomes, so $$P = \frac{6}{36} = \frac{1}{6}$$. Sum at least 10: three outcomes give 10, two give 11, one gives 12, six in all, so $$P = \frac{6}{36} = \frac{1}{6}$$. Order matters: (3,4) and (4,3) are different outcomes, which is what makes the 36 outcomes equally likely.

### Q: A jar holds three red marbles and two blue ones. Two marbles are drawn without replacement. Set up a sample space of equally likely outcomes and use it to find $$P(\text{both red})$$ and $$P(\text{one of each colour})$$.
**Topic:** 2b Sample space and events (random experiment · S as a set · event as a subset · discrete, continuous and bivariate S · equally likely counting)  **Lec:** 5  **Type:** apply  **Id:** b91e7616
**A:** Parts:
1. Label the marbles R1, R2, R3, B1, B2 and record the draws in order: $$5 \times 4 = 20$$ equally likely ordered pairs.
2. $$P(\text{both red}) = \frac{3 \times 2}{20} = 0.3$$.
3. $$P(\text{one of each}) = \frac{3 \times 2 + 2 \times 3}{20} = 0.6$$.

Label the marbles R1, R2, R3, B1, B2 and record the draws in order: $$5 \times 4 = 20$$ ordered pairs, all equally likely.

$$
\begin{aligned}
P(\text{both red}) &= \frac{3 \times 2}{20} = \frac{6}{20} = 0.3 \\
P(\text{one of each}) &= \frac{3 \times 2 + 2 \times 3}{20} = \frac{12}{20} = 0.6 \\
P(\text{both blue}) &= \frac{2 \times 1}{20} = 0.1
\end{aligned}
$$

Check: $$0.3 + 0.6 + 0.1 = 1$$. Unordered pairs also work (10 equally likely pairs, 3 of them both red). Colours alone do not, because "red red" and "blue blue" are not equally likely.

### Q: Two circles $$A$$ and $$B$$ overlap inside a rectangle $$S$$. Name the region for each of $$A \cap B^c$$, $$A^c \cap B$$, $$(A \cup B)^c$$ and $$A^c \cup B^c$$, and write each probability in terms of $$P(A)$$, $$P(B)$$ and $$P(A \cap B)$$.
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** apply  **Id:** 45108513
**A:** Parts:
1. $$A \cap B^c$$ is the part of $$A$$ outside the overlap, with probability $$P(A) - P(A \cap B)$$.
2. $$A^c \cap B$$ is the part of $$B$$ outside the overlap, with probability $$P(B) - P(A \cap B)$$.
3. $$(A \cup B)^c$$ is the rectangle outside both circles, with probability $$1 - P(A) - P(B) + P(A \cap B)$$.
4. $$A^c \cup B^c$$ is everything except the overlap, with probability $$1 - P(A \cap B)$$.

$$A \cap B^c$$ is the part of $$A$$ outside the overlap. $$A^c \cap B$$ is the part of $$B$$ outside the overlap. $$(A \cup B)^c$$ is the rectangle outside both circles. $$A^c \cup B^c$$ is everything except the overlap, because an outcome fails to be in both exactly when it is outside at least one of them.

$$
\begin{aligned}
P(A \cap B^c) &= P(A) - P(A \cap B) \\
P(A^c \cap B) &= P(B) - P(A \cap B) \\
P\big((A \cup B)^c\big) &= 1 - P(A) - P(B) + P(A \cap B) \\
P(A^c \cup B^c) &= 1 - P(A \cap B)
\end{aligned}
$$

That last step is De Morgan's law, $$(A \cap B)^c = A^c \cup B^c$$.

### Q: Translate each phrase into set notation for events $$A$$ and $$B$$.
- "A happens but B does not"
- "neither happens"
- "at least one happens"
- "not both happen"
- "both fail to happen"
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** apply  **Id:** 731c3506
**A:** Parts:
1. "A but not B" is $$A \cap B^c$$.
2. "Neither" is $$A^c \cap B^c$$, which by De Morgan equals $$(A \cup B)^c$$.
3. "At least one" is $$A \cup B$$.
4. "Not both" is $$(A \cap B)^c$$, which equals $$A^c \cup B^c$$.
5. "Both fail" is $$A^c \cap B^c$$.

"A but not B" is $$A \cap B^c$$, also written $$A \setminus B$$. "Neither" is $$A^c \cap B^c$$. "At least one" is $$A \cup B$$. "Not both" is $$(A \cap B)^c$$, which equals $$A^c \cup B^c$$. "Both fail" is $$A^c \cap B^c$$, the same event as "neither", and by De Morgan it equals $$(A \cup B)^c$$.

### Q: Of the phrases "A happens but B does not", "neither happens", "at least one happens", "not both happen" and "both fail to happen", which two are the same event by De Morgan?
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** apply  **Id:** 1fc1df69
**A:** Key:
1. The two that are the same event are "neither" and "both fail to happen".

Both are $$A^c \cap B^c$$, and by De Morgan that equals $$(A \cup B)^c$$. "Not both" is a different event: $$(A \cap B)^c = A^c \cup B^c$$.

### Q: $$P(A) = 0.3$$, $$P(B) = 0.5$$ and $$P(A \cap B) = 0.1$$. Which of these are true? Justify each. (i) $$A$$ and $$B$$ are disjoint. (ii) $$P(A \cup B) = 0.7$$. (iii) $$P(A^c \cap B) = 0.4$$. (iv) $$P(A^c) = 0.7$$. (v) $$B \subset A$$.
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** critique  **Id:** d8d42f95
**A:** Parts:
1. (i) is false, because disjoint events have $$P(A \cap B) = 0$$, and here it is 0.1.
2. (ii) is true by the addition rule, $$0.3 + 0.5 - 0.1 = 0.7$$.
3. (iii) is true: $$0.5 - 0.1 = 0.4$$.
4. (iv) is true: $$1 - 0.3 = 0.7$$.
5. (v) is false, because $$B \subset A$$ would force $$P(B) \le P(A)$$, but $$0.5 > 0.3$$.

(i) False: disjoint events have $$P(A \cap B) = 0$$, and here it is 0.1. (ii) True: $$0.3 + 0.5 - 0.1 = 0.7$$. (iii) True: the part of $$B$$ outside $$A$$ is $$0.5 - 0.1 = 0.4$$. (iv) True: $$1 - 0.3$$. (v) False: if $$B \subset A$$ then $$P(A \cap B)$$ would equal $$P(B) = 0.5$$, and $$P(B) \le P(A)$$ would have to hold, but $$0.5 > 0.3$$.

### Q: Suppose $$A \subset B$$. Show that $$P(A \cap B) = P(A)$$ and that $$P(A) \le P(B)$$, and give a die-roll example.
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** derive  **Id:** 4949b186
**A:** Parts:
1. Every outcome of $$A$$ is in $$B$$, so $$A \cap B = A$$ and $$P(A \cap B) = P(A)$$.
2. Split $$B$$ into the disjoint pieces $$A$$ and $$B \cap A^c$$, so $$P(B) = P(A) + P(B \cap A^c) \ge P(A)$$ by additivity, since the second term is at least 0.
3. Example: $$A$$ is rolling a 6 and $$B$$ is rolling an even number, so $$\frac{1}{6} \le \frac{3}{6}$$.

Every outcome of $$A$$ is in $$B$$, so $$A \cap B$$ is $$A$$ itself and $$P(A \cap B) = P(A)$$. Split $$B$$ into the disjoint pieces $$A$$ and $$B \cap A^c$$. By additivity:

$$
P(B) = P(A) + P(B \cap A^c) \ge P(A)
$$

since the second term is at least 0. Example: $$A$$ = roll a 6, $$B$$ = roll an even number. $$A \subset B$$, $$P(A \cap B) = P(A) = \frac{1}{6}$$, and $$\frac{1}{6} \le \frac{3}{6}$$.

### Q: A student argues: "odd and even on a die are disjoint and they are complements, so any two disjoint events are complements of each other." Fix the claim, and say where independence fits.
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** 5  **Type:** critique  **Id:** 4d7a4d93
**A:** Key:
1. Complementary means disjoint and together filling $$S$$, so disjoint events need not be complements.
2. Independence is a separate idea, defined by $$P(A \cap B) = P(A)\,P(B)$$.
3. Disjoint events with positive probability are never independent, because one occurring rules the other out.

Disjoint means the events share no outcome, so $$P(A \cap B) = 0$$. Complementary means disjoint and together filling $$S$$, so $$P(A) + P(B) = 1$$. Odd and even satisfy both. $$A = \{1\}$$ and $$B = \{2\}$$ are disjoint, but $$P(A) + P(B) = \frac{1}{3}$$, so they are not complements. Independence is a third idea, defined next lecture through $$P(A \cap B) = P(A)\,P(B)$$. Disjoint events with positive probability are never independent, because one occurring rules the other out.

### Q: From a blank page, state the general addition rule for $$P(A \cup B)$$, explain from a Venn diagram why the last term is subtracted, and state the disjoint special case.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 5  **Type:** derive  **Id:** 4d029bbe
**A:** Key:
1. $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$.
2. Adding $$P(A)$$ and $$P(B)$$ counts the overlap twice, once in each circle, so its probability is subtracted once.
3. For disjoint events $$P(A \cap B) = 0$$, so $$P(A \cup B) = P(A) + P(B)$$.

The rule:

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

Adding $$P(A)$$ and $$P(B)$$ counts every outcome in the overlap twice, once in each circle, so the overlap's probability is subtracted once. If $$A$$ and $$B$$ are disjoint the overlap is empty, $$P(A \cap B) = 0$$, and $$P(A \cup B) = P(A) + P(B)$$.

### Q: In a survey, 78% of respondents follow soccer or basketball, 52% follow soccer and 40% follow basketball. Find the probability that a randomly chosen respondent (a) follows both, (b) follows neither, (c) follows soccer but not basketball.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 5  **Type:** apply  **Id:** 3548df3f
**A:** Parts:
1. (a) The addition rule: $$0.78 = 0.52 + 0.40 - P(\text{both})$$, so $$P(\text{both}) = 0.14$$.
2. (b) Neither is the complement of the union: $$1 - 0.78 = 0.22$$.
3. (c) Soccer but not basketball is soccer minus both: $$0.52 - 0.14 = 0.38$$.

(a) The addition rule gives $$P(\text{both})$$. (b) Neither is the complement of the union. (c) Soccer but not basketball is soccer minus both.

$$
\begin{aligned}
\text{(a)}\quad 0.78 &= 0.52 + 0.40 - P(\text{both}) \\
P(\text{both}) &= 0.14 \\
\text{(b)}\quad P(\text{neither}) &= 1 - 0.78 = 0.22 \\
\text{(c)}\quad P(\text{soccer only}) &= 0.52 - 0.14 = 0.38
\end{aligned}
$$

Check: basketball only is $$0.40 - 0.14 = 0.26$$, and $$0.38 + 0.14 + 0.26 + 0.22 = 1$$.

### Q: A loaded die has $$P(1) = P(2) = P(3) = 0.1$$ and $$P(4) = P(5) = 0.2$$. Find $$P(6)$$, then $$P(\text{even})$$, $$P(\text{at least } 5)$$ and $$P(\text{not a } 6)$$, naming the rule each step uses.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 5  **Type:** apply  **Id:** 2866f9a7
**A:** Key:
1. Outcome probabilities sum to 1: $$P(6) = 1 - (0.1 + 0.1 + 0.1 + 0.2 + 0.2)$$.
2. $$P(6) = 0.3$$.
3. An event's probability is the sum over its outcomes: $$P(\text{even}) = 0.1 + 0.2 + 0.3 = 0.6$$.
4. $$P(\text{at least } 5) = 0.2 + 0.3 = 0.5$$.
5. The complement rule gives $$P(\text{not a } 6) = 1 - 0.3 = 0.7$$.

Outcome probabilities sum to 1, so $$P(6) = 1 - 0.7 = 0.3$$. An event's probability is the sum over its outcomes: $$P(\text{even}) = 0.1 + 0.2 + 0.3 = 0.6$$ and $$P(\text{at least } 5) = 0.2 + 0.3 = 0.5$$. Complement rule: $$P(\text{not a } 6) = 1 - 0.3 = 0.7$$. Every value sits between 0 and 1, as the properties require.

### Q: Derive the three-event addition rule $$P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(A \cap C) - P(B \cap C) + P(A \cap B \cap C)$$ from the two-event rule.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 5  **Type:** derive  **Id:** 00067300
**A:** Key:
1. Write $$A \cup B \cup C$$ as $$(A \cup B) \cup C$$ and apply the two-event rule: $$P(A \cup B) + P(C) - P\big((A \cup B) \cap C\big)$$.
2. Expand $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$.
3. Distribute the intersection: $$(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$$.
4. Those pieces overlap in $$A \cap B \cap C$$, so $$P\big((A \cup B) \cap C\big) = P(A \cap C) + P(B \cap C) - P(A \cap B \cap C)$$.

Write $$A \cup B \cup C$$ as $$(A \cup B) \cup C$$ and apply the two-event rule:

$$
\begin{aligned}
P(A \cup B \cup C) &= P(A \cup B) + P(C) \\
&\quad - P\big((A \cup B) \cap C\big)
\end{aligned}
$$

Expand $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$. Distribute the intersection: $$(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$$, and these two pieces overlap in $$A \cap B \cap C$$, so:

$$
\begin{aligned}
P\big((A \cup B) \cap C\big) &= P(A \cap C) + P(B \cap C) \\
&\quad - P(A \cap B \cap C)
\end{aligned}
$$

Substituting gives the rule. This is the slide 15 exercise, left for lecture 6.

## Lec 6 — Ch 3: conditional probability and independence (logged 2026-09-21 from the posted deck and the recording)

### Q: From a blank page, define $$P(A \mid B)$$, say why $$P(B)$$ must be positive, and say what the ratio measures on a Venn diagram. Then derive both forms of the multiplication rule.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** 6  **Type:** derive  **Id:** d363b386
**A:** Parts:
1. $$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$.
2. $$P(B)$$ must be positive because dividing by zero is undefined, and $$P(B) = 0$$ leaves nothing to condition on.
3. On a Venn diagram it is the fraction of $$B$$'s region that lies inside $$A$$.
4. Multiplying through gives $$P(A \cap B) = P(A \mid B)\,P(B)$$.
5. Starting from $$P(B \mid A) = \frac{P(A \cap B)}{P(A)}$$ gives $$P(A \cap B) = P(B \mid A)\,P(A)$$.

The definition:

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

The given event is the denominator, and dividing by zero is undefined; $$P(B) = 0$$ would also mean $$B$$ cannot happen, so there is nothing to condition on. On the diagram it is the fraction of $$B$$'s region that lies inside $$A$$. Multiplying through, and starting from $$P(B \mid A) = \frac{P(A \cap B)}{P(A)}$$ for the second form:

$$
\begin{aligned}
P(A \cap B) &= P(A \mid B)\,P(B) \\
P(A \cap B) &= P(B \mid A)\,P(A)
\end{aligned}
$$

### Q: $$P(A) = 0.5$$, $$P(B) = 0.3$$ and $$P(B \mid A) = 0.4$$. Find $$P(A \cap B)$$, $$P(A \mid B)$$ and $$P(A \cup B)$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** 6  **Type:** apply  **Id:** e295ab93
**A:** Key:
1. The multiplication rule: $$P(A \cap B) = P(B \mid A)\,P(A) = 0.4 \times 0.5$$.
2. $$P(A \cap B) = 0.20$$.
3. $$P(A \mid B) = \frac{0.20}{0.3} = \frac{2}{3}$$.
4. $$P(A \cup B) = 0.5 + 0.3 - 0.2 = 0.6$$.

Work in this order:

$$
\begin{aligned}
P(A \cap B) &= P(B \mid A)\,P(A) = 0.4 \times 0.5 = 0.20 \\
P(A \mid B) &= \frac{0.20}{0.3} = \frac{2}{3} \\
P(A \cup B) &= 0.5 + 0.3 - 0.2 = 0.6
\end{aligned}
$$

$$P(B \mid A) = 0.4$$ and $$P(A \mid B) = \frac{2}{3}$$ differ because they share the numerator 0.20 but divide by different given events.

### Q: A student writes $$P(A \mid B) = \frac{P(A \cap B)}{P(A)}$$. What is wrong? With $$P(A) = 0.6$$, $$P(B) = 0.4$$ and $$P(A \cap B) = 0.36$$, give the correct $$P(A \mid B)$$ and $$P(B \mid A)$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** 6  **Type:** critique  **Id:** 502dbb68
**A:** Key:
1. The denominator must be the given event, $$B$$; the student's formula computes $$P(B \mid A)$$.
2. $$P(A \mid B) = \frac{0.36}{0.4} = 0.9$$.
3. $$P(B \mid A) = \frac{0.36}{0.6} = 0.6$$.

The denominator must be the given event, which is $$B$$. $$P(A \mid B) = \frac{0.36}{0.4} = 0.9$$ and $$P(B \mid A) = \frac{0.36}{0.6} = 0.6$$. The student's formula computes $$P(B \mid A)$$ and labels it $$P(A \mid B)$$.

### Q: Two cards are drawn without replacement from a standard 52-card deck. Use the multiplication rule to find $$P(\text{both are aces})$$ and $$P(\text{the first is an ace and the second is a king})$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** 6  **Type:** apply  **Id:** 847e15c1
**A:** Key:
1. The multiplication rule: $$P(A_1 \cap A_2) = P(A_1)\,P(A_2 \mid A_1) = \frac{4}{52} \cdot \frac{3}{51}$$.
2. $$P(\text{both aces}) = \frac{1}{221} \approx 0.0045$$.
3. $$P(\text{ace, then king}) = \frac{4}{52} \cdot \frac{4}{51} = \frac{4}{663} \approx 0.0060$$.

Let $$A_1$$ = first card is an ace and $$A_2$$ = second card is an ace.

$$
\begin{aligned}
P(A_1 \cap A_2) &= P(A_1)\,P(A_2 \mid A_1) \\
&= \frac{4}{52} \cdot \frac{3}{51} = \frac{12}{2652} \\
&= \frac{1}{221} \approx 0.0045 \\[4pt]
P(\text{ace, then king}) &= \frac{4}{52} \cdot \frac{4}{51} = \frac{16}{2652} \\
&= \frac{4}{663} \approx 0.0060
\end{aligned}
$$

The second factor is conditional because the first draw changed the deck.

### Q: State the three equivalent conditions for $$A$$ and $$B$$ to be independent, and show that $$P(A \cap B) = P(A)\,P(B)$$ implies $$P(A \mid B) = P(A)$$.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** derive  **Id:** 46dfdb5f
**A:** Parts:
1. $$A$$ and $$B$$ are independent when $$P(A \mid B) = P(A)$$.
2. Equivalently, when $$P(B \mid A) = P(B)$$.
3. Equivalently, when $$P(A \cap B) = P(A)\,P(B)$$.
4. With $$P(B) > 0$$, $$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{P(A)\,P(B)}{P(B)} = P(A)$$.

The three conditions are $$P(A \mid B) = P(A)$$, $$P(B \mid A) = P(B)$$, and $$P(A \cap B) = P(A)\,P(B)$$. From the third, when $$P(B) > 0$$:

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{P(A)\,P(B)}{P(B)} = P(A)
$$

Independence is checked with one of these equations and never read off a Venn diagram, which only shows whether events overlap.

### Q: "These two events are disjoint, so they are independent." Correct this with the one-line reason and a die example.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** critique  **Id:** 238a80c3
**A:** Key:
1. Disjoint events with positive probability are never independent.
2. Disjoint means $$P(A \cap B) = 0$$, so independence would need $$P(A)\,P(B) = 0$$, making one event impossible.
3. Die example: odd and even are disjoint, and $$P(\text{odd} \mid \text{even}) = 0$$ while $$P(\text{odd}) = \frac{1}{2}$$.

Disjoint means $$P(A \cap B) = 0$$. Independence would need $$P(A)\,P(B) = 0$$, so one of the events would have to be impossible. Disjoint events with positive probability are never independent: knowing $$A$$ happened tells you $$B$$ did not. Die: $$A$$ = odd and $$B$$ = even are disjoint, and $$P(A \mid B) = 0$$ while $$P(A) = \frac{1}{2}$$.

### Q: Flip a fair coin and roll a fair die. Let $$A$$ = head and $$B$$ = the die shows 1 or 2. List $$A \cap B$$ and use the product test to decide whether $$A$$ and $$B$$ are independent.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** apply  **Id:** a3471fd2
**A:** Key:
1. The product test: compare $$P(A \cap B) = \frac{2}{12}$$ with $$P(A)\,P(B) = \frac{1}{2} \cdot \frac{1}{3}$$.
2. $$A \cap B$$ is {(H,1), (H,2)}, 2 of the 12 equally likely outcomes.
3. Both equal $$\frac{1}{6}$$, so $$A$$ and $$B$$ are independent.

The 12 outcomes (coin, die) are equally likely. $$A$$ has 6 outcomes, $$B$$ = {(H,1), (H,2), (T,1), (T,2)} has 4, and $$A \cap B$$ = {(H,1), (H,2)} has 2.

$$
\begin{aligned}
P(A \cap B) &= \frac{2}{12} = \frac{1}{6} \\
P(A)\,P(B) &= \frac{1}{2} \cdot \frac{1}{3} = \frac{1}{6}
\end{aligned}
$$

They agree, so $$A$$ and $$B$$ are independent. The test needs an intersection to check; here it has one.

### Q: Twelve smoke detectors each work with probability 0.98, independently. Find $$P(\text{all work})$$ and $$P(\text{at least one fails})$$, and say why the complement is the only sensible route.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** apply  **Id:** c2544e87
**A:** Key:
1. By independence, $$P(\text{all work}) = 0.98^{12}$$.
2. $$P(\text{all work}) \approx 0.785$$.
3. By the complement, $$P(\text{at least one fails}) = 1 - 0.785 = 0.215$$.
4. "At least one fails" splits into 1 to 12 failures in many arrangements, while "all work" is one intersection of independent events.

Define $$A_i$$ = detector $$i$$ works. By independence:

$$
\begin{aligned}
P(\text{all work}) &= P(A_1 \cap \dots \cap A_{12}) \\
&= 0.98^{12} \approx 0.785 \\
P(\text{at least one fails}) &= 1 - 0.785 \\
&= 0.215
\end{aligned}
$$

"At least one fails" splits into exactly 1, 2, …, 12 failures, each in many arrangements, while "all work" is a single intersection of independent events.

### Q: A question gives $$P(A) = 0.3$$ and $$P(B) = 0.6$$ and asks for $$P(A \cap B)$$. A student answers 0.18. What did they assume, when is that allowed, and what can be said otherwise?
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** critique  **Id:** 43a3bec7
**A:** Key:
1. They assumed independence and multiplied, $$0.3 \times 0.6$$.
2. That is allowed only when the question states independence or the events are physically independent, like a coin and a die.
3. Otherwise you need more, such as $$P(A \mid B)$$, $$P(B \mid A)$$ or $$P(A \cup B)$$.
4. Without that, all you can say is $$0 \le P(A \cap B) \le 0.3$$.

They assumed independence and multiplied. That is allowed only when the question states independence or the events are physically independent, like a coin and a die. Otherwise $$P(A \cap B)$$ is not determined by $$P(A)$$ and $$P(B)$$ alone; you need $$P(A \mid B)$$, $$P(B \mid A)$$ or $$P(A \cup B)$$. Without that, all you can say is $$0 \le P(A \cap B) \le 0.3$$.

### Q: If $$A$$ and $$B$$ are independent, prove that $$A^c$$ and $$B$$ are independent, then name the other two pairs the deck lists.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** derive  **Id:** aae8baa6
**A:** Key:
1. The product test: $$P(A^c \cap B) = P(B) - P(A \cap B) = P(B) - P(A)\,P(B)$$.
2. That factors as $$\big(1 - P(A)\big)P(B) = P(A^c)\,P(B)$$, so $$A^c$$ and $$B$$ are independent.
3. The other two pairs are $$A$$ and $$B^c$$, and $$A^c$$ and $$B^c$$.

The product test for $$A^c$$ and $$B$$:

$$
\begin{aligned}
P(A^c \cap B) &= P(B) - P(A \cap B) \\
&= P(B) - P(A)\,P(B) \\
&= \big(1 - P(A)\big)P(B) \\
&= P(A^c)\,P(B)
\end{aligned}
$$

The same argument gives $$A$$ and $$B^c$$, and applying it twice gives $$A^c$$ and $$B^c$$.

### Q: $$P(D) = 0.4$$, $$P(E) = 0.5$$ and $$P(D \cup E) = 0.7$$. Find $$P(E \mid D)$$ and decide whether $$D$$ and $$E$$ are independent, two ways.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** apply  **Id:** 161bb3f5
**A:** Key:
1. The addition rule gives the intersection: $$P(D \cap E) = 0.4 + 0.5 - 0.7 = 0.2$$.
2. $$P(E \mid D) = \frac{0.2}{0.4} = 0.5$$.
3. $$P(E \mid D) = P(E)$$, so $$D$$ and $$E$$ are independent.
4. The product test agrees: $$0.4 \times 0.5 = 0.2 = P(D \cap E)$$.

The addition rule gives the intersection first:

$$
\begin{aligned}
P(D \cap E) &= 0.4 + 0.5 - 0.7 = 0.2 \\
P(E \mid D) &= \frac{0.2}{0.4} = 0.5 = P(E)
\end{aligned}
$$

So they are independent. Product test: $$0.4 \times 0.5 = 0.2 = P(D \cap E)$$. Compare the deck's numbers 0.5, 0.6 and 0.65, where $$P(D \cap E) = 0.45$$ is not 0.3 and the events are not independent.

### Q: A fair coin gives 2 heads in 10 flips. Does that contradict $$P(\text{heads}) = 0.5$$? Describe the graph the lecture used of the proportion of heads against the number of flips.
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** recall  **Id:** 88c6181d
**A:** Key:
1. No: 0.5 is the long-run relative frequency, not a promise about ten flips.
2. The graph plots $$\frac{\text{heads}}{n}$$ against $$n$$.
3. It starts at 0 or 1, wanders, and settles near 0.5 as $$n$$ grows.

No. 0.5 is the long-run relative frequency, not a promise about ten flips. The graph plots $$\frac{\text{heads}}{n}$$ against $$n$$. At $$n = 1$$ it is 0 or 1, then it wanders, and it settles near 0.5 as $$n$$ grows, close by 10,000 flips but not necessarily by 100. Short-run outcomes are random.

### Q: In 400 rolls of a die a student sees 80 sixes and says the probability of a six is 0.2. What is right and what is wrong in that claim?
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** critique  **Id:** 7ed01c1f
**A:** Parts:
1. Right: $$\frac{80}{400} = 0.2$$ is an observed relative frequency, an estimate from a finite run.
2. Wrong: the probability is the long-run limit of the proportion, $$\frac{1}{6} \approx 0.167$$ for a fair die, not the observed 0.2.

$$\frac{80}{400} = 0.2$$ is an observed relative frequency, an estimate from a finite run. The probability is the long-run limit of that proportion, $$\frac{1}{6} \approx 0.167$$ for a fair die. At 400 rolls, 0.2 is within ordinary variation. If the proportion stayed near 0.2 as $$n$$ grew, that would be evidence the die is not fair, not a redefinition of the probability.

### Q: Multiple choice. A simulation flips a fair coin and records the proportion of heads: 0.30 after 10 flips, 0.46 after 100, 0.507 after 1,000 and 0.4992 after 10,000. Which statement is correct? (a) The coin is biased toward tails, since 10 flips gave 0.30. (b) The proportion wanders in the short run and settles near 0.5 as $$n$$ grows. (c) After the low start, the coin produced extra heads to catch up. (d) By 10,000 flips the number of heads must be exactly 5,000.
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** apply  **Id:** 1d3a860d
**A:** Key:
1. (b): probability is the long-run relative frequency, and the short run is random.

(b). This is the lecture's proportion-of-heads graph: $$\frac{\text{heads}}{n}$$ starts far from 0.5, wanders, and settles near 0.5 as $$n$$ grows. Ten flips say almost nothing about the coin. The coin has no memory, so it never "catches up"; the early shortfall of heads just becomes a smaller and smaller share of the total. The count of heads does not have to hit 5,000: 4,992 heads in 10,000 flips is a proportion of 0.4992, which is what "settles near 0.5" means. So (a) is wrong because 3 heads in 10 flips is ordinary short-run variation for a fair coin, (c) is wrong because flips are independent and the low start is diluted rather than cancelled, and (d) is wrong because only the proportion settles near 0.5.

### Q: A roulette wheel has 18 red, 18 black and 2 green pockets. After 8 blacks in a row, a player says red is now "due", because in the long run red comes up $$\frac{18}{38}$$ of the time. What is wrong with the reasoning, and what does the long-run frequency actually promise?
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** critique  **Id:** 35f10d03
**A:** Key:
1. The reasoning is wrong: spins are independent, so $$P(\text{red}) = \frac{18}{38} \approx 0.474$$ on the next spin, whatever came before.
2. The long-run frequency promises only that the proportion of reds settles near $$\frac{18}{38}$$ as the number of spins grows.
3. The proportion settles because a short streak is swamped by many later spins, not because later spins make up for it.

The wheel has no memory. Each spin is independent of the last, so the conditional probability of red given 8 blacks equals the plain probability of red:

$$
\begin{aligned}
P(R \mid 8\text{ B}) &= P(R) \\
&= \frac{18}{38} \approx 0.474
\end{aligned}
$$

"In the long run" describes the proportion over a very large number of spins. Eight blacks are a short run, which is random. Over the next 10,000 spins they barely move the proportion, so it can settle near $$\frac{18}{38}$$ without any spin favouring red.

### Q: A simulation of a network runs 5,000 independent trials and the link fails in 1,240 of them. A second run of 40 trials gives 14 failures. (a) Estimate $$P(\text{failure})$$ from each run. (b) Which estimate do you trust more, and why? (c) What do you expect the proportion to do if the first run is extended to 50,000 trials?
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** apply  **Id:** b5edf92e
**A:** Parts:
1. (a) The first run gives $$\frac{1240}{5000} = 0.248$$.
2. (a) The second run gives $$\frac{14}{40} = 0.35$$.
3. (b) Trust 0.248, because a relative frequency settles near the probability only as $$n$$ grows, and 40 trials can wander far.
4. (c) It should stay close to 0.248 and wander less, settling nearer the true probability, without being guaranteed to hit any exact value.

Each estimate is an observed relative frequency:

$$
\begin{aligned}
\hat{p}_1 &= \frac{1240}{5000} = 0.248 \\
\hat{p}_2 &= \frac{14}{40} = 0.35
\end{aligned}
$$

Probability is the long-run proportion, so the estimate from 5,000 trials is far closer to the long run than the one from 40. A short run of 40 is exactly the part of the proportion-of-heads graph that still wanders. Extending to 50,000 trials moves further right on that graph, where the proportion changes little from one trial to the next.

### Q: Give the long-run relative-frequency meaning of each statement. (a) A forecast says there is a 70% chance of rain tomorrow. (b) A part has probability 0.002 of being defective. (c) Why does neither statement tell you what will happen tomorrow or to the next part?
**Topic:** 2c Probability as long-run relative frequency (short-run proportions wander · the proportion of heads settles near 0.5 as n grows)  **Lec:** 6  **Type:** apply  **Id:** b08e60d4
**A:** Parts:
1. (a) Over many days with conditions like tomorrow's, it rains on about 70% of them.
2. (b) Over a long run of parts, about 2 in every 1,000 are defective.
3. (c) A probability describes the long run, and a single day or a single part is one short-run outcome, which is random.

(a) The 70% is the proportion of rainy days among a very large number of days like tomorrow, not a claim that it will rain 70% of tomorrow. (b) $$0.002 = \frac{2}{1000}$$, so in a long production run about 2 parts per 1,000 fail. (c) Tomorrow is one day and the next part is one part. The long-run proportion says nothing certain about a single trial, just as $$P(\text{heads}) = 0.5$$ does not stop ten flips from giving two heads.

## WeBWorK 2 — Ch 1 and Ch 3 (opened Sep 22, due Tue Sep 29; banked 2026-09-22, numbers changed)

### Q: WeBWorK-style. Side-by-side boxplots of daily hits on a website give this five-number summary, in hits. (a) Which days had outliers? (b) Which day had the largest median? (c) Which day had the largest third quartile? (d) True or false: less than 25% of Thursdays had more hits than the busiest Saturday.

| Day | Min | $$Q_1$$ | Median | $$Q_3$$ | Max | Points outside the whiskers |
|---|---|---|---|---|---|---|
| Sun | 120 | 180 | 210 | 250 | 300 | — |
| Mon | 260 | 330 | 400 | 470 | 540 | — |
| Tue | 240 | 300 | 355 | 410 | 480 | 620 |
| Wed | 250 | 320 | 370 | 430 | 500 | — |
| Thu | 300 | 380 | 450 | 520 | 600 | — |
| Fri | 230 | 290 | 340 | 400 | 460 | — |
| Sat | 150 | 200 | 240 | 285 | 330 | 90 |
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** WW2  **Type:** apply  **Id:** db63fd7d
**A:** Parts:
1. (a) Tuesday and Saturday, the only days with points plotted outside the whiskers.
2. (b) Thursday, with median 450.
3. (c) Thursday, with $$Q_3 = 520$$.
4. (d) False.

(a) Tuesday and Saturday, the only two rows with a point drawn outside the whiskers. A whisker end is never an outlier; whiskers stop at the most extreme value still inside the $$1.5 \times \text{IQR}$$ fences, so only the separately plotted dots count. (b) Thursday, 450. (c) Thursday, 520. It does not have to be the same day as the largest median, so check the column you were asked about. (d) False. The busiest Saturday is 330. Thursday's $$Q_1$$ is 380, and $$Q_1$$ is the 25th percentile, so about 75% of Thursdays are above 380 and therefore above 330 — far more than 25%, not fewer. The trap is reading "less than 25%" off the medians instead of off a quartile.

### Q: Events $$A$$ and $$B$$ are mutually exclusive with $$P(A) = 0.35$$ and $$P(B) = 0.45$$. Find $$P(A \cup B)$$. Then say what would have to be true for $$P(A) = 0.6$$ and $$P(B) = 0.5$$ to describe two mutually exclusive events.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** WW2  **Type:** apply  **Id:** 3b5b4a00
**A:** Parts:
1. Mutually exclusive means $$P(A \cap B) = 0$$, so $$P(A \cup B) = P(A) + P(B) = 0.35 + 0.45 = 0.8$$.
2. The second pair is impossible, because $$P(A \cup B)$$ would be 1.1 and no probability exceeds 1.

Mutually exclusive means $$A \cap B = \emptyset$$, so $$P(A \cap B) = 0$$ and the general addition rule collapses:

$$
\begin{aligned}
P(A \cup B) &= P(A) + P(B) - P(A \cap B) \\
&= 0.35 + 0.45 = 0.8
\end{aligned}
$$

The second pair is impossible: $$P(A \cup B)$$ would have to be 1.1, and no probability exceeds 1. So two disjoint events can never have probabilities summing past 1 — a quick sanity check worth running before you answer.

### Q: A two-stage tree has first-stage branches $$A$$ and $$B$$ with $$P(A) = 0.6$$ and $$P(B) = 0.4$$. From $$A$$ the second-stage branches are $$C$$ with probability 0.3 and $$D$$ with probability 0.7; from $$B$$ they are $$C$$ with probability 0.8 and $$D$$ with probability 0.2. Find (a) $$P(C \mid A)$$, (b) $$P(D \mid B)$$, (c) $$P(A \cap C)$$, (d) $$P(B \cap D)$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** WW2  **Type:** apply  **Id:** db3b14c1
**A:** Parts:
1. (a) 0.3, read straight off the second-stage branch.
2. (b) 0.2, read straight off the second-stage branch.
3. (c) Multiply along the path: $$P(A \cap C) = 0.6 \times 0.3 = 0.18$$.
4. (d) $$P(B \cap D) = 0.4 \times 0.2 = 0.08$$.

(a) 0.3 and (b) 0.2 are read straight off the second-stage branches: a branch label in a tree already *is* a conditional probability, given everything upstream of it. For the rest, multiply along a path:

$$
\begin{aligned}
\text{(c)}\ P(A \cap C) &= P(A)\,P(C \mid A) \\
&= 0.6 \times 0.3 = 0.18 \\
\text{(d)}\ P(B \cap D) &= 0.4 \times 0.2 = 0.08
\end{aligned}
$$

### Q: A two-stage tree has first-stage branches $$A$$ and $$B$$ with $$P(A) = 0.6$$ and $$P(B) = 0.4$$. From $$A$$ the second-stage branches are $$C$$ with probability 0.3 and $$D$$ with probability 0.7; from $$B$$ they are $$C$$ with probability 0.8 and $$D$$ with probability 0.2. Find (a) $$P(C)$$ and (b) $$P(D)$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** WW2  **Type:** apply  **Id:** 4827d8bb
**A:** Parts:
1. (a) Add across paths: $$P(C) = 0.6 \times 0.3 + 0.4 \times 0.8 = 0.50$$.
2. (b) $$P(D) = 0.6 \times 0.7 + 0.4 \times 0.2 = 0.50$$.

Multiply along each path and add across the paths that end in the event:

$$
\begin{aligned}
\text{(a)}\ P(C) &= 0.6 \times 0.3 + 0.4 \times 0.8 \\
&= 0.18 + 0.32 = 0.50 \\
\text{(b)}\ P(D) &= 0.6 \times 0.7 + 0.4 \times 0.2 \\
&= 0.42 + 0.08 = 0.50
\end{aligned}
$$

$$P(D)$$ also equals $$1 - P(C)$$ because $$C$$ and $$D$$ partition the second stage. Multiply along a branch, add across branches — and note that $$P(C) = 0.50$$ is not either branch probability, so you cannot read a second-stage marginal off the tree without doing the sum.

### Q: Events $$A$$ and $$B$$ are independent with $$P(A) = 0.5$$ and $$P(B) = 0.2$$. Find $$P(A \cup B)$$ to two decimals. Then explain why the answer would be bigger, not smaller, if $$A$$ and $$B$$ were mutually exclusive instead.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** WW2  **Type:** apply  **Id:** 1da5b347
**A:** Key:
1. Independence gives the overlap: $$P(A \cap B) = 0.5 \times 0.2 = 0.10$$.
2. $$P(A \cup B) = 0.5 + 0.2 - 0.10 = 0.60$$.
3. If they were mutually exclusive the overlap would be 0, so the union would be 0.70.
4. Independence puts a real overlap in, and subtracting it shrinks the union.

Independence gives the overlap:

$$
\begin{aligned}
P(A \cap B) &= P(A)\,P(B) = 0.5 \times 0.2 = 0.10 \\
P(A \cup B) &= 0.5 + 0.2 - 0.10 = 0.60
\end{aligned}
$$

If they were mutually exclusive the overlap would be 0 instead of 0.10 and the union would be 0.70. Independence is the stronger claim here: it puts a real overlap in, and subtracting it shrinks the union. The two conditions are not variations on each other — with both probabilities positive, disjoint events are never independent, because $$P(A \cap B) = 0 \ne P(A)\,P(B)$$.

### Q: Two quick multiple-choice items. (a) $$P(A) = 0.25$$, $$P(B) = 0.40$$ and $$P(A \text{ and } B) = 0.10$$. Are $$A$$ and $$B$$ mutually exclusive, dependent, independent, or complementary? (b) Which is the useful graphical method for constructing the sample space of a multi-stage experiment: a histogram, an ogive, a pie chart, or a tree diagram? Justify each.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** WW2  **Type:** apply  **Id:** a099bd88
**A:** Parts:
1. (a) Independent, by the product test: $$P(A)\,P(B) = 0.25 \times 0.40 = 0.10 = P(A \cap B)$$.
2. (b) A tree diagram, since its complete set of paths through the stages is the sample space.

(a) Independent. Run the product test: $$P(A)\,P(B) = 0.25 \times 0.40 = 0.10$$, which matches $$P(A \cap B)$$, so the events are independent. They are not mutually exclusive, since the intersection has probability $$0.10 > 0$$. They are not complementary, since $$P(A) + P(B) = 0.65 \ne 1$$ and $$B \ne A^c$$. "Dependent" is exactly what the product test just ruled out. (b) A tree diagram. It enumerates every path through the stages, so the complete set of paths is the sample space and the branch labels are the conditional probabilities. The other three are displays for data you already have, not tools for building a sample space. This problem gives no partial credit, so both halves have to be right.

### Q: Two components sit in parallel, and the system works as long as at least one of them works. Let $$F_1$$ be the event that component 1 fails during the day and $$F_2$$ that component 2 fails. (a) Which set is the event that the system fails? (b) Which set is the event that the system works throughout the day? The options for each are $$F_1 \cap F_2$$, $$F_1^c \cap F_2^c$$, $$F_1 \cup F_2$$, $$(F_1 \cup F_2)^c$$ and $$F_1^c \cup F_2^c$$. Say what each of the losing options would describe.
**Topic:** 2g Events as sets and Venn diagrams (complement · intersection · union · disjoint events have no overlap · subsets · De Morgan)  **Lec:** WW2  **Type:** apply  **Id:** 582e367c
**A:** Parts:
1. (a) $$F_1 \cap F_2$$.
2. (b) $$F_1^c \cup F_2^c$$, at least one component works.
3. $$F_1 \cup F_2$$ is "at least one fails", the failure condition for a series system.
4. $$F_1^c \cap F_2^c$$ is "both work", which is stricter than a parallel system needs.
5. $$(F_1 \cup F_2)^c$$ equals $$F_1^c \cap F_2^c$$ by De Morgan, the same wrong answer.

(a) $$F_1 \cap F_2$$. A parallel system survives on one working component, so it fails only when both fail. (b) $$F_1^c \cup F_2^c$$, that is, at least one component works. It is the complement of the answer to (a), and De Morgan turns $$(F_1 \cap F_2)^c$$ into $$F_1^c \cup F_2^c$$. The losing options: $$F_1 \cup F_2$$ is "at least one fails", which is the failure condition for a *series* system, not a parallel one. $$F_1^c \cap F_2^c$$ is "both work", which is stricter than a parallel system needs. $$(F_1 \cup F_2)^c$$ is the same set as $$F_1^c \cap F_2^c$$ by De Morgan, so it is the same wrong answer written the other way round — a good check that you are applying De Morgan rather than guessing.

### Q: Components $$A$$ and $$B$$ sit in parallel, and that whole block sits in series with component $$C$$. The components fail independently, with $$P(A \text{ fails}) = 0.2$$, $$P(B \text{ fails}) = 0.15$$ and $$P(C \text{ fails}) = 0.1$$. Find the reliability of the system to three decimal places.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** WW2  **Type:** derive  **Id:** e64bf5f7
**A:** Key:
1. Parallel block first, then series with $$C$$: $$P(\text{works}) = (1 - 0.2 \times 0.15)(1 - 0.1)$$.
2. The block fails with probability 0.03, so it works with probability 0.97.
3. The reliability is $$0.97 \times 0.9 = 0.873$$.

Do the parallel block first. It fails only if both fail, and independence lets you multiply. The block and $$C$$ are in series, so the system works only if both work:

$$
\begin{aligned}
P(\text{block fails}) &= 0.2 \times 0.15 = 0.03 \\
P(\text{block works}) &= 0.97 \\
P(\text{system works}) &= 0.97 \times 0.9 = 0.873
\end{aligned}
$$

Two rules, one each way: parallel means multiply the *failure* probabilities, series means multiply the *working* probabilities. Multiplying is legitimate here only because the problem states the components are independent — it is never an assumption to make on your own.

### Q: Two parts, same setup each time. (a) $$P(A) = 0.3$$, $$P(B) = 0.5$$ and $$P(A \cap B) = 0.2$$. Find $$P(A \mid B^c)$$ as a fraction. (b) Now $$P(A) = 0.3$$, $$P(B) = 0.3$$ and $$P(A \cap B) = 0.3$$. Find $$P(A \mid B^c)$$, and say what the three numbers force to be true about $$A$$ and $$B$$.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** WW2  **Type:** derive  **Id:** bb93b8e2
**A:** Parts:
1. (a) $$P(A \mid B^c) = \frac{P(A \cap B^c)}{P(B^c)} = \frac{0.3 - 0.2}{1 - 0.5} = \frac{0.1}{0.5} = \frac{1}{5}$$.
2. (b) $$A \cap B^c = \emptyset$$, so $$P(A \mid B^c) = \frac{0}{0.7} = 0$$.
3. (b) $$P(A \cap B) = 0.3$$ equals both $$P(A)$$ and $$P(B)$$, so $$A$$ and $$B$$ are the same event.

(a) The given event is the denominator. Split $$A$$ along $$B$$:

$$
\begin{aligned}
P(A \cap B^c) &= P(A) - P(A \cap B) = 0.3 - 0.2 = 0.1 \\
P(B^c) &= 1 - 0.5 = 0.5 \\
P(A \mid B^c) &= \frac{P(A \cap B^c)}{P(B^c)} = \frac{0.1}{0.5} = \frac{1}{5}
\end{aligned}
$$

(b) $$P(A \cap B) = 0.3$$ equals both $$P(A)$$ and $$P(B)$$, and an intersection can never be larger than either event, so $$A \subseteq B$$ and $$B \subseteq A$$ — the two events are the same event. Then $$A \cap B^c = \emptyset$$ and $$P(A \mid B^c) = \frac{0}{0.7} = 0$$. Knowing $$B$$ did not happen rules $$A$$ out completely. The trap in (b) is reaching for the product rule and reporting $$0.3 \times 0.3$$ or similar; $$A$$ and $$B$$ here are as far from independent as events get.

### Q: Factory $$A$$ produces three times as many computers as factory $$B$$. An item from $$A$$ is defective with probability 0.025, and one from $$B$$ with probability 0.04. A computer is picked at random and found to be defective. What is the probability it came from $$A$$, to four decimal places?
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** WW2  **Type:** derive  **Id:** 576f3c01
**A:** Key:
1. Bayes with priors $$\frac{3}{4}$$ and $$\frac{1}{4}$$: $$P(A \mid D) = \frac{0.75(0.025)}{0.75(0.025) + 0.25(0.04)}$$.
2. $$P(D) = 0.01875 + 0.01 = 0.02875$$.
3. $$P(A \mid D) = \frac{0.01875}{0.02875} = 0.6522$$.

"Three times as many" fixes the priors: $$P(A) = \frac{3}{4} = 0.75$$ and $$P(B) = 0.25$$, since $$A$$ and $$B$$ are the only two producers. Then:

$$
\begin{aligned}
P(A \cap D) &= 0.75 \times 0.025 = 0.01875 \\
P(B \cap D) &= 0.25 \times 0.04 = 0.01 \\
P(D) &= 0.02875 \\
P(A \mid D) &= \frac{0.01875}{0.02875} = 0.6522
\end{aligned}
$$

Two traps worth naming. The ratio "3 times as many" is not a probability — convert it to $$\frac{3}{4}$$ and $$\frac{1}{4}$$ first. And the posterior 0.6522 is *below* the prior 0.75, because $$A$$ is the better factory: a defect is evidence against $$A$$ even though most defects still come from $$A$$.

## Lec 7 — Ch 3: Bayes' theorem, tree diagrams, system reliability (logged 2026-09-28 from the posted deck and the recording)

### Q: Starting from the definition of conditional probability, derive Bayes' theorem for a partition $$A_1, \dots, A_n$$ and an event $$B$$, and say where the law of total probability enters.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** derive  **Id:** 7ff20f73
**A:** Key:
1. Start from $$P(A_i \mid B) = \frac{P(A_i \cap B)}{P(B)}$$.
2. The numerator is $$P(B \mid A_i)\,P(A_i)$$ by the multiplication rule.
3. $$B$$ is the union of the disjoint pieces $$A_k \cap B$$, so $$P(B) = \sum_{k=1}^{n} P(B \mid A_k)\,P(A_k)$$.
4. That denominator is where the law of total probability enters.
5. The result is $$P(A_i \mid B) = \frac{P(B \mid A_i)\,P(A_i)}{\sum_{k=1}^{n} P(B \mid A_k)\,P(A_k)}$$.

Start from $$P(A_i \mid B) = \frac{P(A_i \cap B)}{P(B)}$$. The numerator is $$P(B \mid A_i)\,P(A_i)$$ by the multiplication rule. For the denominator, $$B$$ is the union of the disjoint pieces $$A_1 \cap B, \dots, A_n \cap B$$, so $$P(B)$$ is the sum of $$P(B \mid A_k)\,P(A_k)$$ over $$k$$, which is the law of total probability. Putting them together:

$$
P(A_i \mid B) = \frac{P(B \mid A_i)\,P(A_i)}{\sum_{k=1}^{n} P(B \mid A_k)\,P(A_k)}
$$

### Q: In the three-plant example a student says: "The probability that a plant 2 car is defective is 0.018, so the probability that a defective car is from plant 2 is also about 0.018." Explain the error in one sentence and give the right number.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** critique  **Id:** 36480aa6
**A:** Key:
1. They are reverse conditionals: $$P(D \mid A_2) = 0.018$$ is given, while $$P(A_2 \mid D)$$ weighs plant 2's defects against all three plants'.
2. Total probability: $$P(D) = 0.0035 + 0.0036 + 0.0090 = 0.0161$$.
3. $$P(A_2 \mid D) = \frac{0.0036}{0.0161} \approx 0.224$$.

Those are reverse conditionals: $$P(D \mid A_2) = 0.018$$ is given, while $$P(A_2 \mid D)$$ weighs plant 2's defective output against the defective output of all three plants.

$$
\begin{aligned}
P(D) &= 0.0035 + 0.0036 + 0.0090 = 0.0161 \\
P(A_2 \mid D) &= \frac{0.0036}{0.0161} \approx 0.224
\end{aligned}
$$

### Q: A test detects a disease with probability 0.95 when it is present and gives a false positive with probability 0.08 when it is absent. 4% of people have the disease. Draw the tree and find $$P(\text{disease} \mid \text{positive})$$.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** apply  **Id:** 0d13a1d3
**A:** Key:
1. Bayes: $$P(\text{disease} \mid \text{positive}) = \frac{0.04(0.95)}{0.04(0.95) + 0.96(0.08)}$$.
2. The tree splits first into disease 0.04 and no disease 0.96, then positive 0.95 on the disease branch and 0.08 on the other.
3. $$P(\text{positive}) = 0.038 + 0.0768 = 0.1148$$.
4. $$P(\text{disease} \mid \text{positive}) = \frac{0.038}{0.1148} \approx 0.331$$.

First split: disease 0.04, no disease 0.96. Second split: positive 0.95 or negative 0.05 on the disease branch, positive 0.08 or negative 0.92 on the other. Multiply along the two positive paths:

$$
\begin{aligned}
0.04 \times 0.95 &= 0.038 \\
0.96 \times 0.08 &= 0.0768 \\
P(\text{positive}) &= 0.1148 \\
P(\text{disease} \mid \text{positive}) &= \frac{0.038}{0.1148} \approx 0.331
\end{aligned}
$$

Most positives come from the large healthy group, which is why the posterior is far below 0.95.

### Q: Two bins are equally likely to be picked from. Bin I has 2% defective parts and bin II has 6%. Given a defective part, find $$P(\text{bin I})$$. Why is it below one half, and what would make it exactly one half?
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** apply  **Id:** e8d8c7f3
**A:** Key:
1. Bayes with the total probability of a defective as the denominator: $$P(I \mid D) = \frac{0.5(0.02)}{0.5(0.02) + 0.5(0.06)}$$.
2. $$P(D) = 0.04$$, so $$P(I \mid D) = 0.25$$.
3. It is below one half because bin I contributes fewer of the defective parts.
4. Equal defect rates would make it exactly one half, since the prior is already even.

The two paths and the posterior:

$$
\begin{aligned}
P(D) &= 0.5(0.02) + 0.5(0.06) \\
&= 0.01 + 0.03 = 0.04 \\
P(I \mid D) &= \frac{0.01}{0.04} = 0.25
\end{aligned}
$$

It is below one half because bin I contributes fewer of the defective parts. Equal defect rates would give exactly 0.5, since the prior is already even.

### Q: A system has components $$A$$ and $$B$$ in parallel, followed in series by $$C$$ and then $$D$$. The reliabilities are $$A$$ 0.7, $$B$$ 0.6, $$C$$ 0.95 and $$D$$ 0.9, and the components work independently. Find the reliability of the system.
**Topic:** 2k Reliability of series and parallel systems (series multiplies reliabilities · parallel is one minus the product of failure probabilities · combine blocks · independence must be given)  **Lec:** 7  **Type:** apply  **Id:** cf688fb4
**A:** Key:
1. Parallel block, then series with $$C$$ and $$D$$: $$R = (1 - 0.3 \times 0.4)(0.95)(0.9)$$.
2. The block works with probability $$1 - 0.3 \times 0.4 = 0.88$$.
3. The reliability is $$0.88 \times 0.95 \times 0.9 = 0.7524$$.

The parallel block fails only if both $$A$$ and $$B$$ fail. The system needs the block, $$C$$ and $$D$$ all working, so by independence:

$$
\begin{aligned}
P(\text{block works}) &= 1 - 0.3 \times 0.4 = 0.88 \\
\text{reliability} &= 0.88 \times 0.95 \times 0.9 = 0.7524
\end{aligned}
$$

With the deck's numbers (0.6, 0.5, 0.9, 0.9) the same steps give $$0.8 \times 0.81 = 0.648$$.

### Q: Three components each work with probability 0.9, independently. Compare the reliability of all three in series with all three in parallel, and name the rule each layout uses.
**Topic:** 2k Reliability of series and parallel systems (series multiplies reliabilities · parallel is one minus the product of failure probabilities · combine blocks · independence must be given)  **Lec:** 7  **Type:** apply  **Id:** f826739d
**A:** Parts:
1. Series needs every component working: $$0.9^3 = 0.729$$.
2. Parallel fails only if every component fails: $$1 - 0.1^3 = 0.999$$.
3. Series uses the multiplication rule for independent events.
4. Parallel uses the complement of that rule applied to the failures.

Series needs every component to work, so the reliability is the product $$0.9^3 = 0.729$$. Parallel fails only if every component fails, so the reliability is $$1 - 0.1^3 = 0.999$$. Series uses the multiplication rule for independent events; parallel uses the complement of that rule applied to the failures.

## Lec 8 — Ch 4: random variables, the pmf, the cdf, mean and variance (logged 2026-09-28 from the posted deck and the recording)

### Q: Two fair dice, one green and one red, are rolled and $$Y$$ = green score minus red score. List the possible values of $$Y$$, find $$P(Y = 0)$$ and $$P(Y = 4)$$, and say whether $$Y$$ is discrete.
**Topic:** 3a–b Random variables and the pmf (X as a function on S · possible values · discrete vs continuous · pmf properties · find the constant · probability statements)  **Lec:** 8  **Type:** apply  **Id:** f61db69d
**A:** Parts:
1. Over the 36 equally likely ordered pairs, the possible values are $$-5, -4, \dots, 4, 5$$, eleven values.
2. $$P(Y = 0)$$ counts the six doubles: $$\frac{6}{36} = \frac{1}{6}$$.
3. $$P(Y = 4)$$ needs (5, 1) or (6, 2): $$\frac{2}{36} = \frac{1}{18}$$.
4. $$Y$$ is discrete.

The 36 ordered pairs are equally likely. Differences run from $$1 - 6 = -5$$ to $$6 - 1 = 5$$, so the possible values are $$-5, -4, \dots, 4, 5$$, eleven values. $$P(Y = 0)$$ counts the six doubles, $$\frac{6}{36} = \frac{1}{6}$$. $$P(Y = 4)$$ needs (5, 1) or (6, 2), so $$\frac{2}{36} = \frac{1}{18}$$. $$Y$$ is discrete: a finite set of separate values with probability at each one.

### Q: Flip a fair coin four times and let $$X$$ be the number of heads. Give the pmf as a table and check both pmf properties.
**Topic:** 3a–b Random variables and the pmf (X as a function on S · possible values · discrete vs continuous · pmf properties · find the constant · probability statements)  **Lec:** 8  **Type:** apply  **Id:** a1e908fc
**A:** Key:
1. Sixteen equally likely outcomes, with 1, 4, 6, 4, 1 ways to get 0, 1, 2, 3, 4 heads.
2. $$f(0)$$ to $$f(4)$$ are $$\frac{1}{16}, \frac{4}{16}, \frac{6}{16}, \frac{4}{16}, \frac{1}{16}$$.
3. Every value is at least 0.
4. The values sum to $$\frac{16}{16} = 1$$.

Sixteen equally likely outcomes. The counts with 0, 1, 2, 3, 4 heads are 1, 4, 6, 4, 1, so:

| $$x$$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $$f(x)$$ | $$\frac{1}{16}$$ | $$\frac{4}{16}$$ | $$\frac{6}{16}$$ | $$\frac{4}{16}$$ | $$\frac{1}{16}$$ |

Every value is at least 0, and the sum is $$\frac{16}{16} = 1$$, so it is a pmf.

### Q: $$Y$$ takes the values $$-2, 0, 3, 6$$ with probabilities $$2c, 0.3, c, 4c$$. Find $$c$$, then $$P(Y = 6)$$, $$P(Y \ge 0)$$, $$P(Y < 0)$$ and $$P(Y > 1.5)$$, writing each as probability statements before the numbers.
**Topic:** 3a–b Random variables and the pmf (X as a function on S · possible values · discrete vs continuous · pmf properties · find the constant · probability statements)  **Lec:** 8  **Type:** apply  **Id:** 135a99c7
**A:** Key:
1. The pmf sums to 1: $$2c + 0.3 + c + 4c = 1$$.
2. $$7c = 0.7$$, so $$c = 0.1$$.
3. $$P(Y = 6) = 4c = 0.4$$.
4. $$P(Y \ge 0) = P(Y = 0) + P(Y = 3) + P(Y = 6) = 0.8$$, and $$P(Y < 0) = P(Y = -2) = 0.2$$.
5. $$P(Y > 1.5) = P(Y = 3) + P(Y = 6) = 0.5$$.

$$f$$ is a pmf, so the probabilities sum to 1. The possible values above 1.5 are 3 and 6.

$$
\begin{aligned}
2c + 0.3 + c + 4c &= 1 \\
7c = 0.7 \;\Rightarrow\; c &= 0.1 \\
P(Y = 6) &= 4c = 0.4 \\
P(Y \ge 0) &= P(Y = 0) + P(Y = 3) \\
&\quad + P(Y = 6) \\
&= 0.3 + 0.1 + 0.4 = 0.8 \\
P(Y < 0) &= P(Y = -2) = 0.2 \\
P(Y > 1.5) &= P(Y = 3) + P(Y = 6) = 0.5
\end{aligned}
$$

### Q: Which of these tables can be a pmf? (i) Values 1, 2, 3 with probabilities 0.5, 0.6, $$-0.1$$. (ii) Values 0, 1 with 0.45, 0.55. (iii) Values 1, 2, 3, 4 with 0.1, 0.2, 0.3, 0.5. Name the property each failure breaks, and say which one is Bernoulli.
**Topic:** 3a–b Random variables and the pmf (X as a function on S · possible values · discrete vs continuous · pmf properties · find the constant · probability statements)  **Lec:** 8  **Type:** critique  **Id:** 07dfc48f
**A:** Key:
1. Only table (ii) can be a pmf, because both pmf properties hold for it.
2. (i) fails because $$-0.1$$ breaks $$f(x) \ge 0$$, even though its sum is 1.
3. (iii) fails because its probabilities sum to 1.1, breaking the total of 1.
4. (ii) is Bernoulli because its only values are 0 and 1.

(i) No: a probability of $$-0.1$$ breaks $$f(x) \ge 0$$, and the sum being 1 does not rescue it. (ii) Yes, both properties hold, and it is Bernoulli because the only values are 0 and 1. (iii) No: the sum is 1.1, which breaks the total of 1.

### Q: For $$X$$ = the number of heads in four fair flips, write the cdf as a piecewise function, then evaluate $$F(1.5)$$, $$F(-1)$$, $$F(4)$$ and $$P(X > 2)$$.
**Topic:** 3f Discrete cdf (F as a running sum · defined for every real x · step function · one minus F)  **Lec:** 8  **Type:** apply  **Id:** c69a094c
**A:** Key:
1. The cdf is the running sum of the pmf $$\frac{1}{16}, \frac{4}{16}, \frac{6}{16}, \frac{4}{16}, \frac{1}{16}$$, a step function jumping at 0 to 4.
2. $$F(x)$$ is 0 below 0, then $$\frac{1}{16}, \frac{5}{16}, \frac{11}{16}, \frac{15}{16}$$ on $$[0, 1), [1, 2), [2, 3), [3, 4)$$, and 1 from 4 on.
3. $$F(1.5) = \frac{5}{16}$$, $$F(-1) = 0$$ and $$F(4) = 1$$.
4. $$P(X > 2) = 1 - F(2) = 1 - \frac{11}{16} = \frac{5}{16}$$.

Running sums of $$\frac{1}{16}, \frac{4}{16}, \frac{6}{16}, \frac{4}{16}, \frac{1}{16}$$ give:

$$
F(x) = \begin{cases}
0 & x < 0 \\
\frac{1}{16} & 0 \le x < 1 \\
\frac{5}{16} & 1 \le x < 2 \\
\frac{11}{16} & 2 \le x < 3 \\
\frac{15}{16} & 3 \le x < 4 \\
1 & x \ge 4
\end{cases}
$$

$$F(1.5) = \frac{5}{16}$$, $$F(-1) = 0$$, $$F(4) = 1$$, and $$P(X > 2) = 1 - F(2) = 1 - \frac{11}{16} = \frac{5}{16}$$.

### Q: For the number of heads in three fair flips, a student computes $$P(X \ge 2)$$ as $$1 - F(2)$$. What is wrong, and what are the correct $$P(X \ge 2)$$ and $$P(X > 2)$$?
**Topic:** 3f Discrete cdf (F as a running sum · defined for every real x · step function · one minus F)  **Lec:** 8  **Type:** critique  **Id:** 49cb3aa2
**A:** Key:
1. $$1 - F(2)$$ is $$P(X > 2)$$, so it leaves out $$X = 2$$.
2. $$P(X \ge 2) = 1 - F(1) = 1 - \frac{4}{8} = \frac{4}{8}$$.
3. $$P(X > 2) = 1 - F(2) = \frac{1}{8}$$.

$$1 - F(2)$$ is $$P(X > 2)$$, which leaves out $$X = 2$$. $$P(X \ge 2) = 1 - F(1) = 1 - \frac{4}{8} = \frac{4}{8}$$, while $$P(X > 2) = 1 - F(2) = \frac{1}{8}$$. For a discrete variable the equal sign moves the answer by $$f(2) = \frac{3}{8}$$.

### Q: $$X$$ is the score on a fair die. Find $$E(X)$$ and $$\operatorname{Var}(X)$$ by the shortcut, then explain what $$E(X) = 3.5$$ means when no face shows 3.5.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 8  **Type:** derive  **Id:** acac1875
**A:** Key:
1. Use $$f(x) = \frac{1}{6}$$ at 1 to 6 and the shortcut $$\operatorname{Var}(X) = E(X^2) - [E(X)]^2$$.
2. $$E(X) = \frac{21}{6} = 3.5$$.
3. $$E(X^2) = \frac{91}{6}$$, so $$\operatorname{Var}(X) = \frac{91}{6} - 3.5^2 = \frac{35}{12} \approx 2.92$$.
4. 3.5 is the long-run average score over hypothetically many rolls, not a value one roll can show.

With $$f(x) = \frac{1}{6}$$ at 1 to 6:

$$
\begin{aligned}
E(X) &= \frac{21}{6} = 3.5 \\
E(X^2) &= \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \\
\operatorname{Var}(X) &= \frac{91}{6} - 3.5^2 = \frac{35}{12} \approx 2.92 \\
\sigma &\approx 1.71
\end{aligned}
$$

3.5 is the long-run average of the scores over hypothetically many rolls, not a value one roll can show.

### Q: $$Y$$ takes $$-2, 0, 3, 6$$ with probabilities 0.2, 0.3, 0.1, 0.4. Find $$E(Y)$$, $$E(Y^2)$$, $$\operatorname{Var}(Y)$$ and $$\operatorname{SD}(Y)$$.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 8  **Type:** apply  **Id:** cc6bea3d
**A:** Key:
1. Weight each value by its probability: $$E(Y) = -2(0.2) + 0(0.3) + 3(0.1) + 6(0.4)$$.
2. $$E(Y) = 2.3$$.
3. $$E(Y^2) = 4(0.2) + 9(0.1) + 36(0.4) = 16.1$$.
4. $$\operatorname{Var}(Y) = 16.1 - 2.3^2 = 10.81$$.
5. $$\operatorname{SD}(Y) = \sqrt{10.81} \approx 3.29$$.

Weight each value by its probability:

$$
\begin{aligned}
E(Y) &= -2(0.2) + 0(0.3) + 3(0.1) + 6(0.4) \\
&= -0.4 + 0 + 0.3 + 2.4 = 2.3 \\
E(Y^2) &= 4(0.2) + 0 + 9(0.1) + 36(0.4) \\
&= 0.8 + 0.9 + 14.4 = 16.1 \\
\operatorname{Var}(Y) &= 16.1 - 2.3^2 = 16.1 - 5.29 = 10.81 \\
\operatorname{SD}(Y) &= \sqrt{10.81} \approx 3.29
\end{aligned}
$$

### Q: "The mean of a random variable is the sum of its values divided by how many there are, like Chapter 1." Correct the claim, and say when the two formulas happen to agree.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 8  **Type:** critique  **Id:** 23c77e02
**A:** Key:
1. A random variable's mean is $$\mu = \sum x\,f(x)$$, a weighted average of the possible values with the pmf as weights.
2. Chapter 1's mean is a statistic of $$n$$ data values; for a random variable the distribution carries the information.
3. The two agree when every possible value is equally likely, as for a fair die.

Chapter 1's mean is a statistic of $$n$$ data values. A random variable's mean is $$\mu = \sum x\,f(x)$$, a weighted average of the possible values with the pmf as weights; the distribution, not a count of data, carries the information. The two agree whenever the weights do not move the average, for example when every possible value is equally likely, as for a fair die, where $$\sum x\,f(x) = \frac{1 + \dots + 6}{6}$$.

## Lec 9 — Ch 4: continuous random variables, the pdf and cdf, uniform and exponential (logged 2026-09-28 from the posted deck and the recording)

### Q: $$f(x) = cx$$ on $$[0, 4]$$ and 0 elsewhere. Find $$c$$, confirm $$f$$ is a pdf, and find $$P(1 \le X \le 3)$$ and $$P(X = 2)$$.
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** 9  **Type:** apply  **Id:** 9c1e0d4a
**A:** Key:
1. Set the total area to 1: $$\int_0^4 cx\,dx = 8c = 1$$.
2. $$c = \frac{1}{8}$$.
3. $$f(x) = \frac{x}{8} \ge 0$$ on the support with total area 1, so it is a pdf.
4. $$P(1 \le X \le 3) = \int_1^3 \frac{x}{8}\,dx = \frac{9 - 1}{16} = 0.5$$.
5. $$P(X = 2) = 0$$, because a single point has no area.

The total area must be 1:

$$
\int_0^4 cx\,dx = 8c = 1 \;\Rightarrow\; c = \frac{1}{8}
$$

Then $$f(x) = \frac{x}{8} \ge 0$$ on the support, so it is a pdf.

$$
P(1 \le X \le 3) = \int_1^3 \frac{x}{8}\,dx = \frac{9 - 1}{16} = 0.5
$$

$$P(X = 2) = 0$$, because a single point has no area.

### Q: A student says $$f(x) = 2$$ on $$[0, 0.5]$$ cannot be a pdf because a probability cannot exceed 1. Respond.
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** 9  **Type:** critique  **Id:** 43097c98
**A:** Key:
1. The student is wrong: $$f(x) = 2$$ on $$[0, 0.5]$$ is a valid pdf, the uniform distribution on $$[0, 0.5]$$.
2. $$f$$ is a density, not a probability; only areas under $$f$$ are probabilities, and each is at most 1.
3. The tests are $$f \ge 0$$ and total area 1, and here the area is $$2 \times 0.5 = 1$$.

$$f$$ is a density, not a probability. The tests are $$f \ge 0$$ and total area 1, and here the area is $$2 \times 0.5 = 1$$, so it is a valid pdf, the uniform distribution on $$[0, 0.5]$$. Only areas under $$f$$ are probabilities, and every one of them is at most 1.

### Q: Why are $$P(a \le X \le b)$$ and $$P(a < X < b)$$ equal for a continuous $$X$$ but not for a discrete one? Give a discrete example where they differ.
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** 9  **Type:** recall  **Id:** afcd11d1
**A:** Key:
1. For a continuous $$X$$, $$P(X = a) = P(X = b) = 0$$, so including or excluding the endpoints changes nothing.
2. For a discrete $$X$$ the endpoints can carry probability.
3. For heads in three flips, $$P(1 \le X \le 2) = \frac{6}{8}$$ while $$P(1 < X < 2) = 0$$.

For a continuous $$X$$, $$P(X = a) = P(X = b) = 0$$, so including or excluding the endpoints changes nothing. For a discrete $$X$$ the endpoints can carry probability. With $$X$$ = the number of heads in three flips, $$P(1 \le X \le 2) = \frac{6}{8}$$ while $$P(1 < X < 2) = 0$$, since no possible value lies strictly between 1 and 2.

### Q: For $$f(x) = \frac{x}{8}$$ on $$[0, 4]$$, find the cdf as a piecewise function, recover $$f$$ by differentiation, and find $$P(X > 3)$$ and the median.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 9  **Type:** derive  **Id:** 3e7ed453
**A:** Key:
1. Integrate from the left end of the support: $$F(x) = \int_0^x \frac{t}{8}\,dt = \frac{x^2}{16}$$ for $$0 \le x \le 4$$.
2. $$F(x) = 0$$ for $$x < 0$$ and $$F(x) = 1$$ for $$x > 4$$.
3. Differentiating $$\frac{x^2}{16}$$ gives $$\frac{x}{8}$$, the pdf back.
4. $$P(X > 3) = 1 - F(3) = 1 - \frac{9}{16} = \frac{7}{16}$$.
5. The median solves $$\frac{x^2}{16} = 0.5$$, so it is $$\sqrt{8} \approx 2.83$$.

Integrate from the left end of the support:

$$
F(x) = \int_0^x \frac{t}{8}\,dt = \frac{x^2}{16}, \qquad 0 \le x \le 4
$$

with $$F(x) = 0$$ for $$x < 0$$ and $$F(x) = 1$$ for $$x > 4$$. Differentiating $$\frac{x^2}{16}$$ gives $$\frac{x}{8}$$, the pdf back. $$P(X > 3) = 1 - F(3) = 1 - \frac{9}{16} = \frac{7}{16}$$. The median solves $$\frac{x^2}{16} = 0.5$$, so $$x = \sqrt{8} \approx 2.83$$.

### Q: $$X$$ is uniform on $$[0, 100]$$, the deck's Example 6. Find $$Q_1$$, $$Q_3$$ and the IQR, and $$P(X > 85)$$.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 9  **Type:** apply  **Id:** 2e8400ec
**A:** Key:
1. Use $$F(x) = \frac{x}{100}$$ and solve $$F(x) = 0.25$$ and $$F(x) = 0.75$$ for the quartiles.
2. $$Q_1 = 25$$ and $$Q_3 = 75$$.
3. $$\text{IQR} = 50$$.
4. $$P(X > 85) = 1 - F(85) = 0.15$$.

$$F(x) = \frac{x}{100}$$ on $$[0, 100]$$. $$Q_1$$ solves $$\frac{x}{100} = 0.25$$, so $$Q_1 = 25$$; $$Q_3$$ solves $$\frac{x}{100} = 0.75$$, so $$Q_3 = 75$$; $$\text{IQR} = 50$$. $$P(X > 85) = 1 - F(85) = 0.15$$.

### Q: Given $$F(x) = \frac{x^3}{8}$$ on $$[0, 2]$$, a student writes $$P(X < 1) = F(2) - F(1) = \frac{7}{8}$$. Fix the error, then compute $$P(X < 1)$$, $$P(X \ge 1)$$ and $$P(0.5 < X < 1.5)$$.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 9  **Type:** critique  **Id:** e6637cc4
**A:** Key:
1. The error: $$F(2) - F(1)$$ is $$P(1 < X < 2)$$, while $$P(X < 1)$$ is $$F(1)$$ alone.
2. $$P(X < 1) = F(1) = \frac{1}{8}$$.
3. $$P(X \ge 1) = 1 - F(1) = \frac{7}{8}$$.
4. $$P(0.5 < X < 1.5) = F(1.5) - F(0.5) = \frac{3.375 - 0.125}{8} \approx 0.406$$.

$$F(2) - F(1)$$ is $$P(1 < X < 2)$$. The three asked for:

$$
\begin{aligned}
P(X < 1) &= F(1) = \frac{1}{8} \\
P(X \ge 1) &= 1 - F(1) = \frac{7}{8} \\
P(0.5 < X < 1.5) &= F(1.5) - F(0.5) \\
&= \frac{3.375}{8} - \frac{0.125}{8} = \frac{3.25}{8} \approx 0.406
\end{aligned}
$$

### Q: A bus wait time $$X$$ is uniform on $$[0, 20]$$ minutes. Find the mean, the variance, $$P(X > 15)$$ and the 90th percentile.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** apply  **Id:** 3c9528f1
**A:** Key:
1. Use the uniform results with $$F(x) = \frac{x}{20}$$: $$E(X) = \frac{0 + 20}{2}$$ and $$\operatorname{Var}(X) = \frac{20^2}{12}$$.
2. The mean is 10 minutes.
3. The variance is $$\frac{400}{12} \approx 33.3$$.
4. $$P(X > 15) = 1 - 0.75 = 0.25$$.
5. The 90th percentile solves $$\frac{x}{20} = 0.9$$, giving 18 minutes.

Use the uniform results and $$F(x) = \frac{x}{20}$$:

$$
\begin{aligned}
E(X) &= \frac{0 + 20}{2} = 10 \text{ minutes} \\
\operatorname{Var}(X) &= \frac{20^2}{12} = \frac{400}{12} \approx 33.3, \quad \text{SD} \approx 5.77 \\
P(X > 15) &= 1 - 0.75 = 0.25
\end{aligned}
$$

The 90th percentile solves $$\frac{x}{20} = 0.9$$, giving 18 minutes.

### Q: A component's time to failure $$X$$ is exponential with mean 200 hours. Find $$\lambda$$, $$P(X > 300)$$, $$P(100 < X < 300)$$ and the median lifetime.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** apply  **Id:** 6c0cac06
**A:** Key:
1. $$E(X) = \frac{1}{\lambda} = 200$$, so $$\lambda = 0.005$$ per hour.
2. $$P(X > 300) = e^{-1.5} \approx 0.223$$.
3. $$P(100 < X < 300) = F(300) - F(100) = e^{-0.5} - e^{-1.5} \approx 0.383$$.
4. The median solves $$1 - e^{-\lambda m} = 0.5$$, so $$m = 200 \ln 2 \approx 139$$ hours.

$$E(X) = \frac{1}{\lambda} = 200$$, so $$\lambda = 0.005$$ per hour. Then:

$$
\begin{aligned}
P(X > 300) &= e^{-1.5} \approx 0.223 \\
P(100 < X < 300) &= F(300) - F(100) \\
&= e^{-0.5} - e^{-1.5} \\
&\approx 0.607 - 0.223 = 0.383 \\[4pt]
1 - e^{-\lambda m} &= 0.5 \\
m &= \frac{\ln 2}{\lambda} = 200 \ln 2 \approx 139 \text{ hours}
\end{aligned}
$$

The median is below the mean because the distribution is right-skewed.

### Q: One problem gives a pdf $$f(x)$$. Another gives $$P(T > t) = \frac{16}{(4 + t)^2}$$ for $$t \ge 0$$. How do you get a probability from each, and how do you tell which one you were handed? Find $$P(T \le 4)$$.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 9  **Type:** apply  **Id:** 822a51f9
**A:** Parts:
1. A pdf $$f(x)$$ is a height, not a probability, so you integrate it over the range you want.
2. A $$P(\dots)$$ or $$F(x)$$ is already a probability, so you plug the number in.
3. You tell them apart by reading the left side of the equals sign.
4. $$P(T > 4) = \frac{16}{64} = 0.25$$, so $$P(T \le 4) = 1 - 0.25 = 0.75$$.

Read the left side of the equals sign. A pdf $$f(x)$$ is a height, not a probability, so you integrate it over the range you want. $$P(\dots)$$ or $$F(x)$$ is already a probability, so you plug the number in. Here $$P(T > 4) = \frac{16}{64} = 0.25$$, and $$P(T \le 4)$$ is its complement, $$1 - 0.25 = 0.75$$.

### Q: Why is $$P(X = c) = 0$$ for a continuous $$X$$, and where does the total probability of 1 sit if every single value has probability 0?
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** 9  **Type:** recall  **Id:** f73f4d33
**A:** Parts:
1. Each exact value must have probability 0: $$X$$ takes endlessly many values, so any positive chance each would push the total past 1.
2. The total probability sits in ranges: a range's probability is its area under $$f$$, and the area over the whole support is 1.

A continuous $$X$$ can take endlessly many values, such as 1, 1.1, 1.01 and 1.001. If each exact value had even a chance of 0.001, a thousand of them would already add to 1 and the rest would push the total past 1, so each one must be exactly 0. The 1 sits in ranges, the way length does on a ruler: the point from 1 to 1 has length $$1 - 1 = 0$$, but the stretch from 0 to 2 has length 2. A range's probability is its area under $$f$$, and the area over the whole support is 1.

### Q: Why is $$E(X) = \int x\,f(x)\,dx$$ the same idea as the discrete mean $$\sum x\,P(X = x)$$, and what changes for $$E(\sqrt{X})$$?
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** recall  **Id:** 5bfcb0c2
**A:** Parts:
1. Both are each value times its chance, added up: in the continuous case the chance of a thin strip near $$x$$ is $$f(x)\,dx$$, and the integral does the adding.
2. For $$E(\sqrt{X})$$, replace the $$x$$ in front of $$f(x)$$ to get $$\int \sqrt{x}\,f(x)\,dx$$, with $$f(x)$$ unchanged.

Both are each value times its chance, added up. In the continuous case the chance of landing in a thin strip near $$x$$ is $$f(x)\,dx$$, and the integral does the adding. For $$E(\sqrt{X})$$, or any function of $$X$$, replace the $$x$$ in front of $$f(x)$$ with what is inside the brackets, giving $$\int \sqrt{x}\,f(x)\,dx$$. The $$f(x)$$ itself never changes.

## WeBWorK 3 — Ch 4 (opened Sep 29, due Tue Oct 6; banked 2026-09-29, numbers changed)

### Q: WeBWorK-style. An unevenly balanced four-sided die has $$P(1) = 0.15$$, $$P(1 \text{ or } 2) = 0.45$$ and $$P(2 \text{ or } 3) = 0.50$$. You win the amount showing on the die. From a blank page, build the full pmf and then find your expected winnings.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** WW3  **Type:** apply  **Id:** 8ff2a25f
**A:** Key:
1. Build the pmf face by face: $$P(2) = 0.45 - 0.15$$, $$P(3) = 0.50 - P(2)$$ and $$P(4) = 1 - P(1) - P(2) - P(3)$$.
2. The pmf is $$P(1) = 0.15$$, $$P(2) = 0.30$$, $$P(3) = 0.20$$ and $$P(4) = 0.35$$.
3. $$E(X) = 1(0.15) + 2(0.30) + 3(0.20) + 4(0.35) = 2.75$$ dollars.

The three facts pin down the pmf one face at a time:

$$
\begin{aligned}
P(2) &= P(1 \text{ or } 2) - P(1) = 0.45 - 0.15 = 0.30 \\
P(3) &= P(2 \text{ or } 3) - P(2) = 0.50 - 0.30 = 0.20 \\
P(4) &= 1 - 0.15 - 0.30 - 0.20 = 0.35 \\[4pt]
E(X) &= 1(0.15) + 2(0.30) + 3(0.20) + 4(0.35) \\
&= 0.15 + 0.60 + 0.60 + 1.40 = 2.75 \text{ dollars}
\end{aligned}
$$

The trap is forgetting the fourth face; the pmf must sum to 1 before you take the expectation, and "1 or 2" is a union of disjoint outcomes, not a conditional. A faster route when only the mean is asked: for a value from 1 to 4, $$E(X) = P(X \ge 1) + P(X \ge 2) + P(X \ge 3) + P(X \ge 4)$$, and each term comes straight from the given numbers: $$1 + (1 - 0.15) + (1 - 0.45) + (1 - 0.15 - 0.50) = 2.75$$. That is $$4 - 2P(1) - P(1 \text{ or } 2) - P(2 \text{ or } 3)$$ in one line. The variance still needs the full pmf.

### Q: WeBWorK-style. A random variable $$X$$ has mean $$-9$$ and standard deviation 3. Give the mean and standard deviation of (1) $$Y = X + 4$$, (2) $$V = 5X$$ and (3) $$W = 5X + 4$$, and state the rule you used for each.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** WW3  **Type:** apply  **Id:** 62a602e3
**A:** Key:
1. Use $$E(aX + b) = aE(X) + b$$ and $$\operatorname{SD}(aX + b) = |a| \cdot \operatorname{SD}(X)$$.
2. $$Y = X + 4$$ has mean $$-5$$ and SD 3, because a shift leaves the spread untouched.
3. $$V = 5X$$ has mean $$-45$$ and SD 15.
4. $$W = 5X + 4$$ has mean $$-41$$ and SD 15.

For a linear change $$aX + b$$, the mean follows the whole transformation and the spread follows only the multiplier:

$$
\begin{aligned}
E(aX + b) &= aE(X) + b \\
\operatorname{Var}(aX + b) &= a^2 \operatorname{Var}(X) \\
\operatorname{SD}(aX + b) &= |a| \cdot \operatorname{SD}(X)
\end{aligned}
$$

(1) $$Y = X + 4$$: mean $$-9 + 4 = -5$$, SD 3 (a shift moves every value the same distance, so spread is untouched). (2) $$V = 5X$$: mean $$5(-9) = -45$$, SD $$5 \times 3 = 15$$. (3) $$W = 5X + 4$$: mean $$-45 + 4 = -41$$, SD 15. The two errors WeBWorK is fishing for are adding the constant to the SD and forgetting that variance scales by $$a^2$$, not $$a$$ — which is why the question asks for SD, where the factor is $$|a|$$.

## Lec 10 — Ch 4: rules for the mean and variance, covariance, sums and averages, the maximum and minimum (logged 2026-10-02 from the posted decks)

### Q: From the definition $$\operatorname{Var}(X) = E[(X - \mu)^2]$$, prove the shortcut $$\operatorname{Var}(X) = E(X^2) - [E(X)]^2$$, and name the rule used at each step.
**Topic:** 3j Rules for the mean and variance (E of aX + b · E of a sum always adds · E of XY splits only under independence · Var of aX + b is a² Var X · proof of the shortcut)  **Lec:** 10  **Type:** derive  **Id:** 7546d32e
**A:** Key:
1. Expand the square: $$E[(X - \mu)^2] = E[X^2 - 2\mu X + \mu^2]$$.
2. The expectation of a sum is the sum of the expectations: $$E(X^2) - E(2\mu X) + E(\mu^2)$$.
3. Constants come out of $$E$$, so $$E(2\mu X) = 2\mu^2$$ and $$E(\mu^2) = \mu^2$$.
4. This leaves $$E(X^2) - 2\mu^2 + \mu^2 = E(X^2) - [E(X)]^2$$.

Expand the square, then use two rules: the expectation of a sum is the sum of the expectations, and constants come out of $$E$$, so $$E(2\mu X) = 2\mu E(X) = 2\mu^2$$ and $$E(\mu^2) = \mu^2$$.

$$
\begin{aligned}
E\big[(X - \mu)^2\big] &= E\big[X^2 - 2\mu X + \mu^2\big] \\
&= E(X^2) - E(2\mu X) + E(\mu^2) \\
&= E(X^2) - 2\mu^2 + \mu^2 \\
&= E(X^2) - \big[E(X)\big]^2
\end{aligned}
$$

### Q: $$X$$ has mean 4 and variance 9. Find $$E(3X - 5)$$, $$\operatorname{Var}(3X - 5)$$, $$\operatorname{SD}(3X - 5)$$, $$E(X^2)$$ and $$E[(X - 2)^2]$$.
**Topic:** 3j Rules for the mean and variance (E of aX + b · E of a sum always adds · E of XY splits only under independence · Var of aX + b is a² Var X · proof of the shortcut)  **Lec:** 10  **Type:** apply  **Id:** b00f5819
**A:** Key:
1. Apply the linear rules: $$E(3X - 5) = 3E(X) - 5$$ and $$\operatorname{Var}(3X - 5) = 3^2 \operatorname{Var}(X)$$.
2. $$E(3X - 5) = 3(4) - 5 = 7$$.
3. $$\operatorname{Var}(3X - 5) = 3^2(9) = 81$$, so $$\operatorname{SD}(3X - 5) = 9$$.
4. $$E(X^2) = \operatorname{Var}(X) + [E(X)]^2 = 9 + 16 = 25$$.
5. $$E[(X - 2)^2] = E(X^2) - 4E(X) + 4 = 25 - 16 + 4 = 13$$.

The $$-5$$ shifts the values and does not spread them. $$E(X^2)$$ comes from rearranging the shortcut.

$$
\begin{aligned}
E(3X - 5) &= 3(4) - 5 = 7 \\
\operatorname{Var}(3X - 5) &= 3^2(9) = 81 \\
\operatorname{SD}(3X - 5) &= 9 \\
E(X^2) &= \operatorname{Var}(X) + [E(X)]^2 \\
&= 9 + 16 = 25 \\
E[(X - 2)^2] &= E(X^2) - 4E(X) + 4 \\
&= 25 - 16 + 4 = 13
\end{aligned}
$$

### Q: Three claims about random variables $$X$$ and $$Y$$, each with positive variance. Correct each one. (a) $$\operatorname{Var}(X - Y) = \operatorname{Var}(X) - \operatorname{Var}(Y)$$ when $$X$$ and $$Y$$ are independent. (b) $$\operatorname{Var}(2X) = 2\operatorname{Var}(X)$$. (c) $$E(XY) = E(X)E(Y)$$ for any $$X$$ and $$Y$$.
**Topic:** 3j Rules for the mean and variance (E of aX + b · E of a sum always adds · E of XY splits only under independence · Var of aX + b is a² Var X · proof of the shortcut)  **Lec:** 10  **Type:** critique  **Id:** 5e812fce
**A:** Parts:
1. (a) is wrong: for independent $$X$$ and $$Y$$, $$\operatorname{Var}(X - Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$$.
2. (b) $$\operatorname{Var}(2X) = 2^2\operatorname{Var}(X) = 4\operatorname{Var}(X)$$.
3. (c) $$E(XY) = E(X)E(Y)$$ needs independence.

(a) For independent $$X$$ and $$Y$$, $$\operatorname{Var}(X - Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$$, because $$\operatorname{Var}(-Y) = (-1)^2\operatorname{Var}(Y)$$. With $$\operatorname{Var}(X) = \operatorname{Var}(Y) = 4$$ the claim gives 0, but the right answer is 8. (b) $$\operatorname{Var}(2X) = 2^2\operatorname{Var}(X) = 4\operatorname{Var}(X)$$. (c) $$E(XY) = E(X)E(Y)$$ needs independence. Take $$Y = X$$: then $$E(XY) = E(X^2)$$, which is larger than $$[E(X)]^2$$ by $$\operatorname{Var}(X)$$.

### Q: $$\operatorname{Var}(X) = 4$$, $$\operatorname{Var}(Y) = 9$$ and $$\operatorname{Cov}(X, Y) = -1.5$$. Find $$\operatorname{Var}(3X + 2Y)$$ and $$\operatorname{Var}(X - 2Y)$$, then find both again assuming $$X$$ and $$Y$$ are independent.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** apply  **Id:** dc223765
**A:** Key:
1. Use $$a^2\operatorname{Var}(X) + b^2\operatorname{Var}(Y) + 2ab\operatorname{Cov}(X, Y)$$: $$\operatorname{Var}(3X + 2Y) = 9(4) + 4(9) + 2(3)(2)(-1.5)$$.
2. $$\operatorname{Var}(3X + 2Y) = 36 + 36 - 18 = 54$$.
3. $$\operatorname{Var}(X - 2Y) = 4 + 4(9) + 2(1)(-2)(-1.5) = 46$$.
4. Independent means $$\operatorname{Cov} = 0$$, so the answers become 72 and 40.

Use $$\operatorname{Var}(aX + bY) = a^2\operatorname{Var}(X) + b^2\operatorname{Var}(Y) + 2ab\operatorname{Cov}(X, Y)$$.

$$
\begin{aligned}
\operatorname{Var}(3X + 2Y) &= 9(4) + 4(9) + 2(3)(2)(-1.5) \\
&= 36 + 36 - 18 = 54 \\[4pt]
\operatorname{Var}(X - 2Y) &= 4 + 4(9) + 2(1)(-2)(-1.5) \\
&= 4 + 36 + 6 = 46
\end{aligned}
$$

Independent means $$\operatorname{Cov} = 0$$, so the answers become 72 and 40. The sign of $$b$$ changes only the covariance term.

### Q: $$E(X) = 2$$, $$E(Y) = 5$$ and $$E(XY) = 8$$. Find $$\operatorname{Cov}(X, Y)$$, say what its sign means, and say whether $$X$$ and $$Y$$ can be independent.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** apply  **Id:** 7d951827
**A:** Key:
1. $$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y) = 8 - 10$$.
2. $$\operatorname{Cov}(X, Y) = -2$$.
3. A negative covariance means large $$X$$ values tend to come with small $$Y$$ values, and small with large.
4. They cannot be independent, because independent random variables have covariance 0.

$$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y) = 8 - 10 = -2$$. A negative covariance means large $$X$$ values tend to come with small $$Y$$ values, and small with large. They cannot be independent, because independent random variables have covariance 0.

### Q: $$X_1, \dots, X_n$$ are independent, each with mean $$\mu$$ and variance $$\sigma^2$$. Derive $$E(\bar{X}) = \mu$$ and $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}$$, and name the one step that needs independence.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** derive  **Id:** 137e2d76
**A:** Key:
1. Write $$\bar{X} = \frac{X_1 + \dots + X_n}{n}$$ and use linearity: $$E(\bar{X}) = \frac{1}{n}(n\mu) = \mu$$.
2. A constant comes out of a variance squared: $$\operatorname{Var}(\bar{X}) = \frac{1}{n^2}\operatorname{Var}(X_1 + \dots + X_n)$$.
3. Every covariance is 0, so the variance of the sum is $$n\sigma^2$$, giving $$\frac{\sigma^2}{n}$$.
4. The variance-of-the-sum step is the only one that needs independence.

$$\bar{X} = \frac{X_1 + \dots + X_n}{n}$$. The mean uses only linearity. For the variance, a constant comes out of a variance squared, and independence makes every covariance 0, so the variance of the sum is the sum of the variances. That step is the only one that needs independence.

$$
\begin{aligned}
E(\bar{X}) &= \frac{1}{n}\big[E(X_1) + \dots + E(X_n)\big] = \frac{1}{n}(n\mu) = \mu \\[4pt]
\operatorname{Var}(\bar{X}) &= \frac{1}{n^2}\operatorname{Var}(X_1 + \dots + X_n) \\
&= \frac{1}{n^2}(n\sigma^2) = \frac{\sigma^2}{n}
\end{aligned}
$$

### Q: A machine fills bottles independently, each with mean 500 ml and SD 4 ml. Find the mean and SD of the total in a pack of 6, and of the average of 16 bottles. Then compare $$\operatorname{Var}(X_1 + X_2)$$ with $$\operatorname{Var}(2X_1)$$.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** apply  **Id:** a84920fe
**A:** Parts:
1. Independent bottles add means and variances: the total of 6 has mean $$6(500) = 3000$$ ml, variance $$6(4^2) = 96$$ and SD $$\approx 9.80$$ ml.
2. The average of 16 has mean 500 ml, variance $$\frac{16}{16} = 1$$ and SD 1 ml.
3. $$\operatorname{Var}(X_1 + X_2) = 16 + 16 = 32$$, while $$\operatorname{Var}(2X_1) = 4(16) = 64$$.

Total of 6: mean $$6(500) = 3000$$ ml, variance $$6(16) = 96$$, SD $$\approx 9.80$$ ml. Average of 16: mean 500 ml, variance $$\frac{16}{16} = 1$$, SD 1 ml. The two variances to compare:

$$
\begin{aligned}
\operatorname{Var}(X_1 + X_2) &= 16 + 16 = 32 \\
\operatorname{Var}(2X_1) &= 4(16) = 64
\end{aligned}
$$

Two independent bottles partly cancel each other's errors; one bottle doubled doubles its error.

### Q: $$X_1$$, $$X_2$$ and $$X_3$$ are independent, with means 2, 3 and 5 and variances 1, 4 and 9. Find the mean and variance of $$Y = X_1 + X_2 + X_3$$ and of $$W = X_1 - 2X_2 + X_3$$.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** apply  **Id:** 82cdb2f2
**A:** Key:
1. Each coefficient is squared in the variance, so the $$-2$$ contributes $$(-2)^2(4) = 16$$.
2. $$E(Y) = 10$$ and $$\operatorname{Var}(Y) = 1 + 4 + 9 = 14$$.
3. $$E(W) = 2 - 2(3) + 5 = 1$$.
4. $$\operatorname{Var}(W) = 1 + 16 + 9 = 26$$.

Each coefficient is squared in the variance, so the $$-2$$ adds 16.

$$
\begin{aligned}
E(Y) &= 2 + 3 + 5 = 10 \\
\operatorname{Var}(Y) &= 1 + 4 + 9 = 14 \\
E(W) &= 2 - 2(3) + 5 = 1 \\
\operatorname{Var}(W) &= 1^2(1) + (-2)^2(4) + 1^2(9) \\
&= 1 + 16 + 9 = 26
\end{aligned}
$$

### Q: A system has $$n$$ independent components with the same lifetime cdf $$F$$ and pdf $$f$$. Derive the cdf and pdf of the system lifetime when the components are in parallel, then when they are in series.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 10  **Type:** derive  **Id:** 6648abb1
**A:** Parts:
1. Parallel lifetime is $$V = \max$$; $$V \le v$$ means every component has failed by $$v$$, so by independence $$F_V(v) = [F(v)]^n$$.
2. By the chain rule, $$f_V(v) = n[F(v)]^{n-1} f(v)$$.
3. Series lifetime is $$U = \min$$; $$U > u$$ means every component still works, so $$F_U(u) = 1 - [1 - F(u)]^n$$.
4. $$f_U(u) = n[1 - F(u)]^{n-1} f(u)$$.

Parallel: the system runs until the last component fails, so its lifetime is $$V = \max$$. $$V \le v$$ exactly when every component has failed by $$v$$, so by independence and the chain rule:

$$
F_V(v) = \big[F(v)\big]^n \qquad f_V(v) = n\big[F(v)\big]^{n-1} f(v)
$$

Series: the system dies at the first failure, so its lifetime is $$U = \min$$. $$U > u$$ exactly when every component is still working at $$u$$:

$$
\begin{aligned}
P(U > u) &= \big[1 - F(u)\big]^n \\
F_U(u) &= 1 - \big[1 - F(u)\big]^n \\
f_U(u) &= n\big[1 - F(u)\big]^{n-1} f(u)
\end{aligned}
$$

### Q: Three independent components each have an exponential lifetime with rate 0.01 per hour. Find the probability that the system lasts more than 100 hours when the three are in parallel, and when they are in series.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 10  **Type:** apply  **Id:** aae4cc70
**A:** Parts:
1. Parallel lifetime is the max, so with $$F(100) = 1 - e^{-0.01 \times 100} = 1 - e^{-1}$$, $$P(\max > 100) = 1 - F(100)^3 = 1 - 0.632^3 \approx 0.747$$.
2. Series lifetime is the min: $$P(\min > 100) = (e^{-1})^3 = e^{-3} \approx 0.050$$.

One component first. Then the parallel system, whose lifetime is the max, and the series system, whose lifetime is the min. Parallel needs all three to fail; series needs only one.

$$
\begin{aligned}
F(100) &= 1 - e^{-0.01 \times 100} \\
&= 1 - e^{-1} \approx 0.632 \\[4pt]
P(\max \le 100) &= 0.632^3 \approx 0.253 \\
P(\max > 100) &\approx 0.747 \\[4pt]
P(\min > 100) &= \big(e^{-1}\big)^3 = e^{-3} \approx 0.050
\end{aligned}
$$

### Q: Two independent components are in parallel. Their lifetimes are exponential with rates 0.1 and 0.2 per year. Find the probability that the system has failed within 5 years.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 10  **Type:** apply  **Id:** 57e15c65
**A:** Key:
1. The system lifetime is the max, so multiply the two different cdfs: $$F_V(5) = (1 - e^{-0.5})(1 - e^{-1})$$.
2. $$F_V(5) = 0.3935 \times 0.6321 \approx 0.249$$.

The system lifetime is the max, and the components are not identically distributed, so multiply the two different cdfs:

$$
\begin{aligned}
F_V(5) &= F_1(5)\,F_2(5) = \big(1 - e^{-0.5}\big)\big(1 - e^{-1}\big) \\
&= 0.3935 \times 0.6321 \approx 0.249
\end{aligned}
$$

The $$[F(v)]^n$$ shortcut applies only when every component has the same cdf.

### Q: A question says $$X_1, \dots, X_n$$ are a random sample from a distribution with mean $$\mu$$ and variance $$\sigma^2$$. What two assumptions does "random sample" carry, and which of $$E(\bar{X}) = \mu$$ and $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}$$ needs which?
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** derive  **Id:** cd4f217f
**A:** Parts:
1. A random sample means the $$X_i$$ are independent.
2. A random sample means the $$X_i$$ are identically distributed, so they share $$\mu$$ and $$\sigma^2$$.
3. $$E(\bar{X}) = \mu$$ needs only the common mean.
4. $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}$$ needs the common variance and also independence.

- A random sample means the $$X_i$$ are independent and identically distributed, often written iid. Independent means no value affects another. Identically distributed means they all come from one distribution, so they share the mean $$\mu$$ and the variance $$\sigma^2$$.
- $$E(\bar{X}) = \mu$$ needs only the common mean, because the mean of a sum always adds.
- $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}$$ needs the common variance and also independence, which makes every covariance term 0 so that the variances add.

### Q: True or false, and justify each: (a) $$\operatorname{Cov}(X, Y) = 50$$ shows that $$X$$ and $$Y$$ are strongly related. (b) If $$X$$ and $$Y$$ are independent, then $$\operatorname{Cov}(X, Y) = 0$$. (c) If $$\operatorname{Cov}(X, Y) = 0$$, then $$X$$ and $$Y$$ are independent.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** critique  **Id:** 0d9441f2
**A:** Parts:
1. (a) False: covariance gives only the direction of a linear relationship, and its size depends on the units.
2. (b) True: independence gives $$E(XY) = E(X)E(Y)$$, so $$\operatorname{Cov}(X, Y) = 0$$.
3. (c) False: a covariance of 0 rules out a linear relationship, not every kind of dependence.

- (a) False. Covariance gives only the direction of a linear relationship, and a positive value means the two tend to rise together. Its size depends on the units, so it says nothing about strength. The correlation, in Chapter 11, measures strength.
- (b) True. Independence gives $$E(XY) = E(X)E(Y)$$, so $$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y) = 0$$.
- (c) False. The deck states only the direction in (b). A covariance of 0 rules out a linear relationship, not every kind of dependence.

### Q: $$X$$ is continuous with pdf $$f$$, cdf $$F$$ and median $$m$$. Which of these are true? Justify each. (a) $$F(m) = 0.5$$ (b) $$\int_{-\infty}^{m} f(x)\,dx = 0.5$$ (c) $$\int_{m}^{\infty} f(x)\,dx = 0.5$$ (d) $$P(X > m) = 0.5$$
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 10  **Type:** apply  **Id:** 007c99be
**A:** Parts:
1. (a) is true: it defines the median through the cdf.
2. (b) is true: it is the same statement as an integral, since $$F(m) = \int_{-\infty}^{m} f(x)\,dx$$.
3. (c) is true: the total area is 1, leaving $$1 - 0.5 = 0.5$$ to the right of $$m$$.
4. (d) is true: it is (c) written as a probability.

- All four are true. The median splits the area under $$f$$ in half.
- (a) defines the median through the cdf.
- (b) is the same statement as an integral, since $$F(m) = \int_{-\infty}^{m} f(x)\,dx$$.
- (c) is the other half. The total area is 1, so the area to the right of $$m$$ is $$1 - 0.5 = 0.5$$.
- (d) is (c) written as a probability.
- In lecture 10 this was an iClicker whose answer was "all of these", and 79% got it. The trap was stopping at the first true option.

## Lec 11 — Ch 4: in-class Activity 3, expectation and variance of discrete random variables (logged 2026-10-05 from the activity sheets)

### Q: A four-sided die has faces $$-2$$, $$0$$, $$1$$ and $$3$$ with probabilities $$k$$, $$2k$$, $$3k$$ and $$4k$$. Find $$k$$, then $$E(X)$$, $$E(X^2)$$ and $$\operatorname{Var}(X)$$.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 11  **Type:** apply  **Id:** 12b7f00c
**A:** Key:
1. The probabilities sum to 1: $$k + 2k + 3k + 4k = 10k = 1$$.
2. $$k = 0.1$$.
3. $$E(X) = -2(0.1) + 0(0.2) + 1(0.3) + 3(0.4) = 1.3$$.
4. $$E(X^2) = 4(0.1) + 1(0.3) + 9(0.4) = 4.3$$.
5. $$\operatorname{Var}(X) = 4.3 - 1.3^2 = 2.61$$.

The probabilities sum to 1, so $$10k = 1$$ and $$k = 0.1$$. Each probability is then between 0 and 1, as a pmf needs.

$$
\begin{aligned}
E(X) &= -2(0.1) + 0(0.2) \\
&\quad + 1(0.3) + 3(0.4) \\
&= -0.2 + 0.3 + 1.2 = 1.3 \\
E(X^2) &= 4(0.1) + 0 \\
&\quad + 1(0.3) + 9(0.4) \\
&= 0.4 + 0.3 + 3.6 = 4.3 \\
\operatorname{Var}(X) &= 4.3 - 1.3^2 \\
&= 4.3 - 1.69 = 2.61
\end{aligned}
$$

### Q: For the same die (faces $$-2, 0, 1, 3$$ with probabilities 0.1, 0.2, 0.3, 0.4; $$E(X) = 1.3$$, $$\operatorname{Var}(X) = 2.61$$), let $$Y = 3X + 2$$. Write the pmf of $$Y$$, find $$E(Y)$$ and $$\operatorname{Var}(Y)$$ with the linear rules, and say what the $$+2$$ does to each.
**Topic:** 3j Rules for the mean and variance (E of aX + b · E of a sum always adds · E of XY splits only under independence · Var of aX + b is a² Var X · proof of the shortcut)  **Lec:** 11  **Type:** apply  **Id:** dec0f2c4
**A:** Key:
1. Use the linear rules: $$E(Y) = 3E(X) + 2$$ and $$\operatorname{Var}(Y) = 3^2\operatorname{Var}(X)$$.
2. $$Y$$ takes $$-4$$, 2, 5 and 11 with the same probabilities 0.1, 0.2, 0.3 and 0.4.
3. $$E(Y) = 3(1.3) + 2 = 5.9$$.
4. $$\operatorname{Var}(Y) = 3^2(2.61) = 23.49$$.
5. The $$+2$$ shifts the mean by 2 and does nothing to the variance.

$$Y$$ takes $$-4$$, $$2$$, $$5$$ and $$11$$ with the same probabilities 0.1, 0.2, 0.3 and 0.4.

$$
\begin{aligned}
E(Y) &= 3(1.3) + 2 = 5.9 \\
\operatorname{Var}(Y) &= 3^2(2.61) = 23.49
\end{aligned}
$$

The $$+2$$ shifts the mean by 2 and does nothing to the variance, because moving every value by the same amount leaves the spread unchanged. The 3 multiplies the mean by 3 and the variance by 9.

### Q: For the same die (faces $$-2, 0, 1, 3$$ with probabilities 0.1, 0.2, 0.3, 0.4; $$E(X) = 1.3$$), find $$E(X^3)$$ and compare it with $$[E(X)]^3$$. Why can no shortcut rule give $$E(X^3)$$?
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 11  **Type:** apply  **Id:** ead9a749
**A:** Key:
1. Compute from the pmf: $$E(X^3) = -8(0.1) + 0 + 1(0.3) + 27(0.4)$$.
2. $$E(X^3) = 10.3$$.
3. $$[E(X)]^3 = 1.3^3 = 2.197$$, so the two are not equal.
4. The rules move constants through $$E$$ only for linear $$aX + b$$; any other $$g$$ needs $$E[g(X)] = \sum g(x) f(x)$$ from the pmf.


$$
\begin{aligned}
E(X^3) &= -8(0.1) + 0 \\
&\quad + 1(0.3) + 27(0.4) \\
&= -0.8 + 0.3 + 10.8 = 10.3
\end{aligned}
$$

$$[E(X)]^3 = 1.3^3 = 2.197$$, so they are not equal. The rules only move constants through $$E$$ for linear functions $$aX + b$$. For any other $$g$$, $$E[g(X)] = \sum g(x) f(x)$$ has to be computed from the pmf.

### Q: A die has faces $$-3, -1, 1, 2$$ with probabilities 0.2, 0.3, 0.1, 0.4, so $$E(X) = 0$$ and $$\operatorname{Var}(X) = 3.8$$. Game A pays the sum of two independent rolls; Game B pays twice one roll. Find $$P(W_A = -2)$$, then the mean and variance of each game's winning, and say which game is riskier.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 11  **Type:** apply  **Id:** 91b48d1b
**A:** Parts:
1. A sum of $$-2$$ comes from $$(-3, 1)$$, $$(1, -3)$$ or $$(-1, -1)$$, and independent rolls multiply: $$P(W_A = -2) = 2(0.2)(0.1) + 0.3^2 = 0.13$$.
2. Both means are 0.
3. $$\operatorname{Var}(W_A) = 3.8 + 3.8 = 7.6$$.
4. $$\operatorname{Var}(W_B) = 2^2(3.8) = 15.2$$.
5. Game B is riskier: same mean, twice the variance.

A sum of $$-2$$ comes from $$(-3, 1)$$, $$(1, -3)$$ or $$(-1, -1)$$, and independent rolls multiply.

$$
\begin{aligned}
P(W_A = -2) &= 2(0.2)(0.1) + 0.3^2 \\
&= 0.04 + 0.09 = 0.13
\end{aligned}
$$

Both means are 0: $$E(X_1 + X_2) = 0 + 0$$ and $$E(2X) = 2(0)$$.

$$
\begin{aligned}
\operatorname{Var}(W_A) &= 3.8 + 3.8 = 7.6 \\
\operatorname{Var}(W_B) &= 2^2(3.8) = 15.2
\end{aligned}
$$

Game B is riskier: same mean, twice the variance.

### Q: True or false, and justify: if $$X_1$$ and $$X_2$$ are independent copies of $$X$$, then $$X_1 + X_2$$ and $$2X$$ have the same distribution, so they have the same variance.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 11  **Type:** critique  **Id:** aba8a44a
**A:** Key:
1. False: $$X_1 + X_2$$ and $$2X$$ have the same mean, $$2\mu$$, but not the same distribution or variance.
2. Independent variances add, so $$\operatorname{Var}(X_1 + X_2) = 2\sigma^2$$.
3. A constant multiple squares, so $$\operatorname{Var}(2X) = 4\sigma^2$$.

False. They have the same mean, $$2\mu$$, but not the same distribution or variance. Independent variances add, so $$\operatorname{Var}(X_1 + X_2) = 2\sigma^2$$, while a constant multiple squares, so $$\operatorname{Var}(2X) = 4\sigma^2$$. In general the sum of $$n$$ independent copies has variance $$n\sigma^2$$ and $$nX$$ has $$n^2\sigma^2$$. Two rolls can land high and low and partly cancel; doubling one roll scales every deviation by 2.

### Q: In Game A (sum of two independent rolls of the die with faces $$-3, -1, 1, 2$$ and probabilities 0.2, 0.3, 0.1, 0.4), find $$P(W_A = -6)$$ and $$P(W_A = 4)$$, and give the two ways to get $$E(W_A)$$.
**Topic:** 3a–b Random variables and the pmf (X as a function on S · possible values · discrete vs continuous · pmf properties · find the constant · probability statements)  **Lec:** 11  **Type:** apply  **Id:** 7c019719
**A:** Parts:
1. Independent rolls multiply, and $$-6$$ needs two $$-3$$s: $$P(W_A = -6) = 0.2^2 = 0.04$$.
2. 4 needs two 2s: $$P(W_A = 4) = 0.4^2 = 0.16$$.
3. One way to the mean is the definition $$E(W_A) = \sum w f(w)$$ over the nine possible sums.
4. The other is $$E(X_1 + X_2) = E(X_1) + E(X_2) = 0$$.

$$-6$$ needs two $$-3$$s: $$0.2^2 = 0.04$$. $$4$$ needs two 2s: $$0.4^2 = 0.16$$. The two ways to get the mean are the definition $$E(W_A) = \sum w f(w)$$ over the nine possible sums, and the rule $$E(X_1 + X_2) = E(X_1) + E(X_2) = 0$$, which holds even without independence.

## WeBWorK 4 — Ch 4 (opened Oct 6, due Thu Oct 15; banked 2026-10-06, numbers changed)

### Q: WeBWorK-style. A repair time $$T$$ is exponential with mean 5 hours. Given that a repair has already taken more than 10 hours, what is the probability it takes at least 10.5 hours? Pick the right form: $$e^{-0.1}$$, $$1 - e^{-0.1}$$, $$e^{-2.1}$$ or $$1 - \frac{1}{5}e^{-0.1}$$.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** WW4  **Type:** apply  **Id:** 12ebd2a8
**A:** Key:
1. Condition with $$\lambda = \frac{1}{5}$$ and $$P(T > t) = e^{-t/5}$$: $$P(T \ge 10.5 \mid T > 10) = \frac{e^{-10.5/5}}{e^{-10/5}}$$.
2. The answer is $$e^{-0.1} \approx 0.905$$.

The answer is $$e^{-0.1} \approx 0.905$$. The exponential is memoryless: having already lasted 10 hours does not change the chance of lasting another half hour. With mean 5 the rate is $$\lambda = \frac{1}{5}$$, and $$P(T > t) = e^{-t/5}$$.

$$
\begin{aligned}
P(T \ge 10.5 \mid T > 10) &= \frac{P(T \ge 10.5)}{P(T > 10)} \\
&= \frac{e^{-10.5/5}}{e^{-10/5}} \\
&= e^{-0.5/5} = e^{-0.1}
\end{aligned}
$$

The trap options are $$1 - e^{-0.1}$$, which is the chance of finishing within the extra half hour, and $$e^{-2.1}$$, which ignores the condition.

### Q: WeBWorK-style. A component's lifetime has pdf $$f(x) = \frac{1}{120}e^{-x/120}$$ for $$x > 0$$. Four such components work independently. (1) Wired in series, what is the system's lifetime $$Y$$ and its distribution? (2) Wired in parallel, what changes?
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** WW4  **Type:** apply  **Id:** 1814ad22
**A:** Parts:
1. (1) Series: $$Y = \min(X_1, \dots, X_4)$$, so $$P(Y > y) = (e^{-y/120})^4 = e^{-y/30}$$ and $$Y$$ is exponential with mean 30 hours.
2. (2) Parallel: $$Y = \max(X_1, \dots, X_4)$$, with cdf $$(1 - e^{-y/120})^4$$.
3. (2) The maximum is not exponential, because that cdf is not of the form $$1 - e^{-\lambda y}$$.

(1) A series system dies when the first component dies, so $$Y = \min(X_1, \dots, X_4)$$. The minimum of independent exponentials is exponential with the rates added:

$$
\begin{aligned}
P(Y > y) &= \left(e^{-y/120}\right)^4 \\
&= e^{-4y/120} = e^{-y/30}
\end{aligned}
$$

So $$Y$$ is exponential with mean 30 hours. (2) A parallel system runs until the last component dies, so $$Y = \max(X_1, \dots, X_4)$$, with cdf $$\left(1 - e^{-y/120}\right)^4$$. That is not of the form $$1 - e^{-\lambda y}$$, so the maximum is not exponential. The WeBWorK distractors pair "max" with an exponential mean, or multiply the mean instead of dividing it.

### Q: WeBWorK-style. $$X$$ is uniform on $$[0, 2]$$ and $$Y = e^X$$. Find the pdf of $$Y$$, including its support, by the cdf method.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** WW4  **Type:** derive  **Id:** 7a6d21c1
**A:** Key:
1. Cdf method: since $$e^x$$ is increasing, $$F_Y(y) = P(X \le \ln y)$$.
2. With the uniform cdf, $$F_Y(y) = \frac{\ln y - 0}{2}$$.
3. Differentiating gives $$f_Y(y) = \frac{1}{2y}$$.
4. The support is $$1 \le y \le e^2$$, with $$f_Y(y) = 0$$ otherwise.

Write the cdf of $$Y$$ as a statement about $$X$$, use the uniform cdf, then differentiate. Since $$e^x$$ is increasing, $$Y \le y$$ exactly when $$X \le \ln y$$, and $$Y$$ runs from $$e^0 = 1$$ to $$e^2$$.

$$
\begin{aligned}
F_Y(y) &= P(X \le \ln y) \\
&= \frac{\ln y - 0}{2} \\
f_Y(y) &= \frac{d}{dy}\,\frac{\ln y}{2} = \frac{1}{2y}
\end{aligned}
$$

So $$f_Y(y) = \frac{1}{2y}$$ for $$1 \le y \le e^2$$ and 0 otherwise. Check: the area is $$\frac{1}{2}(\ln e^2 - \ln 1) = 1$$. The tempting wrong answer keeps $$f_Y$$ constant at $$\frac{1}{2}$$, as if the transformation did not stretch the axis.

### Q: WeBWorK-style. $$X$$ is uniform on $$(0, 3)$$. Find the median of $$e^X$$ to two decimals, and say why the same shortcut does not give the mean.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** WW4  **Type:** apply  **Id:** eb1d44a7
**A:** Key:
1. Because $$e^x$$ is increasing, the median of $$e^X$$ is $$e$$ raised to the median of $$X$$, which is 1.5.
2. The median of $$e^X$$ is $$e^{1.5} \approx 4.48$$.
3. The mean does not carry over, because $$E(e^X) \ne e^{E(X)}$$.

The median of $$X$$ is 1.5. Because $$e^x$$ is increasing, half the values of $$X$$ lie below 1.5 exactly when half the values of $$e^X$$ lie below $$e^{1.5}$$, so the median of $$e^X$$ is $$e^{1.5} \approx 4.48$$. Solving $$F_Y(m) = 0.5$$ gives the same: $$\frac{\ln m}{3} = 0.5$$, so $$m = e^{1.5}$$. The mean does not carry over, because $$E(e^X) \ne e^{E(X)}$$. Here $$E(e^X) = \frac{e^3 - 1}{3} \approx 6.36$$, larger than 4.48 because $$e^x$$ bends upward.

## Lec 12 — Ch 4: maximum and minimum of independent random variables, functions of one random variable (logged 2026-10-08 from the after-class deck and the recording; Matt absent)

### Q: $$X_1, \dots, X_n$$ are independent with the same cdf $$F$$. Derive the cdf of $$U = \min\{X_1, \dots, X_n\}$$, and say why the derivation starts from $$P(U > u)$$ instead of $$P(U \le u)$$.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** derive  **Id:** adb16a28
**A:** Key:
1. Start from the complement: $$F_U(u) = 1 - P(U > u)$$, where $$U > u$$ means every $$X_i$$ is above $$u$$.
2. By independence, $$P(U > u) = P(X_1 > u) \cdots P(X_n > u) = [1 - F(u)]^n$$.
3. So $$F_U(u) = 1 - [1 - F(u)]^n$$.
4. $$U \le u$$ is a union of events, which does not factor; $$U > u$$ is an intersection, which independence turns into a product.

$$U \le u$$ only says that at least one $$X_i$$ is at most $$u$$. That is a union of events, and a union does not factor under independence. $$U > u$$ says every $$X_i$$ is above $$u$$, an intersection, and independence turns an intersection into a product. So take the complement first, factor, then complement back.

$$
\begin{aligned}
F_U(u) &= 1 - P(U > u) \\
&= 1 - P(X_1 > u) \cdots P(X_n > u) \\
&= 1 - \big[1 - F(u)\big]^n
\end{aligned}
$$

The maximum needs no complement because $$V \le v$$ is already the intersection of every $$X_i \le v$$.

### Q: $$X_1$$, $$X_2$$ and $$X_3$$ are independent with cdfs $$F_1$$, $$F_2$$, $$F_3$$ and pdfs $$f_1$$, $$f_2$$, $$f_3$$ that are not all the same. Write the cdf and pdf of $$V = \max\{X_1, X_2, X_3\}$$. Which step of the lecture's derivation is no longer available, and what replaces the chain rule?
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** derive  **Id:** 601e9511
**A:** Parts:
1. Independence still gives the product: $$F_V(v) = F_1(v)\,F_2(v)\,F_3(v)$$.
2. $$f_V(v) = f_1(v)F_2(v)F_3(v) + F_1(v)f_2(v)F_3(v) + F_1(v)F_2(v)f_3(v)$$.
3. The step no longer available is turning the product into the power $$[F(v)]^3$$, which needs identical distributions.
4. The product rule replaces the chain rule, with one term per factor differentiated.

Independence still gives the product of the cdfs. The step that is gone is the last one, where identical distributions turn the product into the power $$[F(v)]^3$$. With three different factors the pdf comes from the product rule, one term per factor differentiated.

$$
\begin{aligned}
F_V(v) &= F_1(v)\,F_2(v)\,F_3(v) \\
f_V(v) &= f_1(v)\,F_2(v)\,F_3(v) \\
&\quad + F_1(v)\,f_2(v)\,F_3(v) \\
&\quad + F_1(v)\,F_2(v)\,f_3(v)
\end{aligned}
$$

Check: when the three are the same, every term is $$F^2 f$$ and the sum is $$3F^2 f$$, the chain-rule answer.

### Q: Five independent components each have an exponential lifetime with rate 0.2 per year. Write the pdf of the lifetime of the parallel system and of the series system. Which one has a standard name, and what is the mean lifetime of the series system?
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** apply  **Id:** 3bdfbb93
**A:** Parts:
1. Parallel is the max: $$f_V(v) = 5(1 - e^{-0.2v})^4(0.2)e^{-0.2v}$$ for $$v > 0$$.
2. Series is the min: $$F_U(u) = 1 - (e^{-0.2u})^5 = 1 - e^{-u}$$, so $$f_U(u) = e^{-u}$$ for $$u > 0$$.
3. The minimum has the standard name: it is exponential with rate $$5 \times 0.2 = 1$$ per year.
4. The series system's mean lifetime is 1 year.

For one component $$F(x) = 1 - e^{-0.2x}$$ and $$f(x) = 0.2e^{-0.2x}$$ for $$x > 0$$. The parallel lifetime is the maximum, the series lifetime is the minimum.

$$
\begin{aligned}
f_V(v) &= 5\big(1 - e^{-0.2v}\big)^4\,(0.2)e^{-0.2v} \\[4pt]
F_U(u) &= 1 - \big(e^{-0.2u}\big)^5 = 1 - e^{-u} \\
f_U(u) &= e^{-u}
\end{aligned}
$$

Both are for positive arguments and 0 otherwise. The minimum is exponential with rate $$5 \times 0.2 = 1$$ per year, so the series system has mean lifetime 1 year, a fifth of one component's 5 years. The maximum has no standard name; its cdf $$(1 - e^{-0.2v})^5$$ is not of the form $$1 - e^{-\lambda v}$$.

### Q: $$X_1 \sim U(0, 10)$$ and $$X_2 \sim U(6, 12)$$ are independent, and $$Y = \max\{X_1, X_2\}$$. Give the support of $$Y$$, and say why $$F_Y$$ has one formula on $$[6, 10]$$ and a different one on $$(10, 12]$$. Do not compute the pdf.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** apply  **Id:** 5abdc868
**A:** Key:
1. $$F_Y(y) = F_{X_1}(y)\,F_{X_2}(y)$$, and its formula changes wherever either factor changes formula.
2. The support is $$[6, 12]$$.
3. On $$[6, 10]$$ both factors are linear: $$F_Y(y) = \frac{y}{10} \cdot \frac{y - 6}{6}$$.
4. Past 10, $$F_{X_1}(y) = 1$$, so $$F_Y(y) = \frac{y - 6}{6}$$ on $$(10, 12]$$.

The support is $$[6, 12]$$. $$Y$$ is at least $$X_2$$, which is never below 6, and neither variable is ever above 12. $$F_Y(y) = F_{X_1}(y)\,F_{X_2}(y)$$, and the formula changes wherever either factor changes formula.

$$
\begin{aligned}
F_Y(y) &= \frac{y}{10} \cdot \frac{y - 6}{6} \quad (6 \le y \le 10) \\[4pt]
F_Y(y) &= 1 \cdot \frac{y - 6}{6} \quad (10 < y \le 12)
\end{aligned}
$$

On $$[6, 10]$$ both cdfs are strictly between 0 and 1, so both factors are linear. Past 10, $$X_1$$ is certainly at most $$y$$, so $$F_{X_1}(y) = 1$$ and only $$F_{X_2}$$ is left. Below 6, $$F_{X_2}(y) = 0$$ so $$F_Y(y) = 0$$ even though $$F_{X_1}$$ is positive there.

### Q: $$X$$ has pdf $$f_X$$ on $$[-2, 2]$$, and $$Y = X^2$$. Write $$F_Y(y)$$ as a probability statement about $$X$$, say why it is not $$P(X \le \sqrt{y})$$, and give the support of $$Y$$. How does the answer change if $$X$$ lives on $$[0, 2]$$ instead?
**Topic:** 3l Functions of one random variable (cdf method: F_Y from F_X · differentiate for the pdf · the new support · Y = X² needs both roots)  **Lec:** 12  **Type:** derive  **Id:** 16004878
**A:** Parts:
1. $$X^2 \le y$$ means $$|X| \le \sqrt{y}$$, so $$F_Y(y) = P(-\sqrt{y} \le X \le \sqrt{y}) = F_X(\sqrt{y}) - F_X(-\sqrt{y})$$.
2. $$P(X \le \sqrt{y})$$ is wrong because it also counts $$X < -\sqrt{y}$$, where $$X^2 > y$$.
3. The support of $$Y$$ is $$[0, 4]$$.
4. If $$X$$ lives on $$[0, 2]$$, then $$P(X < -\sqrt{y}) = 0$$ and $$F_Y(y) = F_X(\sqrt{y})$$ alone.

$$X^2 \le y$$ means $$|X| \le \sqrt{y}$$, so both roots bound the event. The support of $$Y$$ is $$[0, 4]$$.

$$
\begin{aligned}
F_Y(y) &= P(-\sqrt{y} \le X \le \sqrt{y}) \\
&= F_X(\sqrt{y}) - F_X(-\sqrt{y})
\end{aligned}
$$

$$P(X \le \sqrt{y})$$ is wrong because it also counts $$X < -\sqrt{y}$$, where $$X^2 > y$$, and $$f_X$$ puts probability on negative values. If $$X$$ lives on $$[0, 2]$$, then $$P(X < -\sqrt{y}) = 0$$ and $$F_Y(y) = F_X(\sqrt{y})$$ alone. The pdf follows by the chain rule either way: $$f_Y(y) = \frac{f_X(\sqrt{y}) + f_X(-\sqrt{y})}{2\sqrt{y}}$$, with the second term dropped when $$X$$ is never negative.

### Q: $$X_1 \sim U(20, 40)$$ and $$X_2 \sim U(35, 50)$$ are independent and $$Y = \max\{X_1, X_2\}$$. On an exam a student writes $$F_Y(y) = \frac{y - 20}{20} \cdot \frac{y - 35}{15}$$ and differentiates it. Name the two things the instructor said must be written here, and supply what is missing.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** critique  **Id:** 9131bd15
**A:** Parts:
1. The product step needs "by independence" written beside it, because multiplying the cdfs is allowed only since $$X_1$$ and $$X_2$$ are independent.
2. The cdf must be given for all real numbers, not on one range only.
3. $$F_Y(y) = 0$$ for $$y < 35$$ and $$F_Y(y) = 1$$ for $$y > 50$$.
4. $$F_Y(y) = \frac{(y - 20)(y - 35)}{300}$$ on $$[35, 40]$$ and $$\frac{y - 35}{15}$$ on $$(40, 50]$$, since $$F_{X_1} = 1$$ past 40.
5. The pdf is $$\frac{2y - 55}{300}$$ on $$[35, 40]$$, $$\frac{1}{15}$$ on $$(40, 50]$$, and 0 elsewhere.

First, the product step has no reason beside it. Multiplying $$P(X_1 \le y)$$ by $$P(X_2 \le y)$$ is only allowed because $$X_1$$ and $$X_2$$ are independent, and he said not to write the product down without "by independence" beside it. Second, the cdf is stated on one range only, and he said a cdf must be given for all real numbers.

$$
F_Y(y) =
\begin{cases}
0 & y < 35 \\[2pt]
\dfrac{(y - 20)(y - 35)}{300} & 35 \le y \le 40 \\[6pt]
\dfrac{y - 35}{15} & 40 < y \le 50 \\[6pt]
1 & y > 50
\end{cases}
$$

The middle piece stops at 40 because $$F_{X_1}$$ is already 1 past 40, and the product is 0 below 35 because $$F_{X_2}$$ is. The pdf comes from differentiating every piece: $$\frac{2y - 55}{300}$$ on $$[35, 40]$$, $$\frac{1}{15}$$ on $$(40, 50]$$, and 0 elsewhere.

## Lec 13 — Ch 5: the Normal and standard Normal distributions (logged 2026-10-09 from the decks, the activity sheet and the recording)

### Q: Grade 7 vocabulary scores are close to $$N(7.2, 1.4^2)$$. Without a table, give the percent of scores between 4.4 and 10.0, the percent above 5.8, and the percent below 3.0. Say which rule you are using and why the second answer is not 68%.
**Topic:** 3o Normal distribution and the empirical rule (symmetric bell shape · μ sets the centre and equals the median · σ sets the spread · N(μ, σ²) carries the variance · 68-95-99.7 rule · pdf formula)  **Lec:** 13  **Type:** apply  **Id:** fa9e7304
**A:** Parts:
1. 4.4 and 10.0 are $$7.2 \pm 2(1.4)$$, so about 95% of scores lie between them.
2. 5.8 is $$\mu - \sigma$$, so $$34\% + 50\% = 84\%$$ lie above it.
3. 3.0 is $$\mu - 3\sigma$$, so about 0.15% lie below it.
4. The rule is the 68-95-99.7 rule.
5. It is not 68% because 68% is the share within one SD on both sides, while above $$\mu - \sigma$$ also includes everything beyond.

The 68-95-99.7 rule, because every bound is a whole number of standard deviations from the mean. 4.4 and 10.0 are $$7.2 \pm 2(1.4)$$, so about 95% lie between them. 5.8 is $$\mu - \sigma$$, so above it lies half of the middle 68% plus the whole upper half: $$34\% + 50\% = 84\%$$. 3.0 is $$\mu - 3\sigma$$, so below it lies half of the 0.3% outside three standard deviations, about 0.15%. The second answer is not 68% because 68% is the share within one standard deviation on both sides; "above $$\mu - \sigma$$" keeps the right half of that band and everything beyond it.

### Q: Heights of women aged 20 to 29 are about $$N(65.1, 2.6^2)$$ inches. Find the z-scores of a woman 71 inches tall and one 59 inches tall, and say in words what each number means. Which of the two is more unusual?
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** 7229da38
**A:** Key:
1. Standardise: $$z_{71} = \frac{71 - 65.1}{2.6}$$ and $$z_{59} = \frac{59 - 65.1}{2.6}$$.
2. $$z_{71} = 2.27$$: the first woman is 2.27 standard deviations above the mean.
3. $$z_{59} = -2.35$$: the second woman is 2.35 standard deviations below the mean.
4. The 59-inch woman is slightly more unusual, because $$|{-2.35}| > 2.27$$.


$$
\begin{aligned}
z_{71} &= \frac{71 - 65.1}{2.6} = 2.27 \\[4pt]
z_{59} &= \frac{59 - 65.1}{2.6} = -2.35
\end{aligned}
$$

The first woman is 2.27 standard deviations above the mean, the second 2.35 standard deviations below it. The sign gives the side of the mean and the size gives the distance. The 59-inch woman is slightly more unusual, because $$|{-2.35}| > 2.27$$.

### Q: A student scored 620 on the SAT, where scores are $$N(500, 100^2)$$, and 29 on the ACT, where scores are $$N(21, 4.7^2)$$. Which score is relatively higher, and what makes the comparison legitimate?
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** 7ff2b63c
**A:** Key:
1. Standardise both scores: $$\frac{620 - 500}{100}$$ for the SAT and $$\frac{29 - 21}{4.7}$$ for the ACT.
2. The z-scores are 1.20 for the SAT and 1.70 for the ACT.
3. The ACT score is relatively higher.
4. The comparison is legitimate because both are Normal, and standardising puts each on the same $$N(0, 1)$$ scale.

Standardise both. The SAT z-score is $$\frac{620 - 500}{100} = 1.20$$ and the ACT z-score is $$\frac{29 - 21}{4.7} = 1.70$$. The ACT score is relatively higher: it sits 1.70 standard deviations above its mean against 1.20 for the SAT. The comparison works because both distributions are Normal, and standardising turns each into the same $$N(0, 1)$$ scale, so the two z-scores are positions on one curve. In table terms the SAT score beats about 88.5% of takers and the ACT score about 95.5%.

### Q: Using Table A, find $$P(-1.40 < Z < 0.95)$$. Show the two table values you look up and the arithmetic. Then write the one-line R command that gives the same number.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** f6cd6140
**A:** Key:
1. Subtract two left areas: $$P(-1.40 < Z < 0.95) = P(Z < 0.95) - P(Z < -1.40)$$.
2. The table values are 0.8289 and 0.0808.
3. $$P(-1.40 < Z < 0.95) = 0.8289 - 0.0808 = 0.7481$$.
4. In R: `pnorm(0.95) - pnorm(-1.40)`.

Table A gives areas to the left, so the area between two values is the difference of two left areas.

$$
\begin{aligned}
P(-1.40 < Z < 0.95) &= P(Z < 0.95) - P(Z < -1.40) \\
&= 0.8289 - 0.0808 \\
&= 0.7481
\end{aligned}
$$

In R: `pnorm(0.95) - pnorm(-1.40)`.

### Q: SAT reading scores are $$N(500, 100^2)$$ and you scored 680. What proportion of takers did better than you? Work it through the deck's three steps, and give both R commands, with and without standardising.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** 23048186
**A:** Key:
1. Standardise the right tail: $$P(X > 680) = P\left(Z > \frac{680 - 500}{100}\right) = P(Z > 1.80)$$.
2. Table A gives 0.9641, so $$P(X > 680) = 1 - 0.9641 = 0.0359$$, about 3.6% of takers.
3. Standardised in R: `pnorm(1.8, lower.tail = FALSE)`.
4. Unstandardised in R: `pnorm(680, mean = 500, sd = 100, lower.tail = FALSE)`, with `sd` the standard deviation.

Step 1, the proportion wanted is $$P(X > 680)$$, the right tail past 680. Step 2, standardise: $$z = \frac{680 - 500}{100} = 1.80$$, so the question is $$P(Z > 1.80)$$. Step 3, Table A gives the left area 0.9641, and the total area is 1.

$$
\begin{aligned}
P(X > 680) &= P(Z > 1.80) \\
&= 1 - 0.9641 \\
&= 0.0359
\end{aligned}
$$

About 3.6% did better. In R: `pnorm(1.8, lower.tail = FALSE)` or `pnorm(680, mean = 500, sd = 100, lower.tail = FALSE)`. The `sd` argument is 100, the standard deviation, even though the course writes the distribution with $$100^2$$.

### Q: SAT reading scores are $$N(500, 100^2)$$. How high must a student score to be in the top 5%? State the backward three-step method as you go, and say what you do when the table has no entry that is exactly the proportion you want.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** 73be5a29
**A:** Key:
1. Backward method: top 5% means 0.95 to the left of $$x$$; find $$z$$ with left area 0.95, then unstandardise with $$x = \mu + z\sigma$$.
2. The $$z$$ with left area 0.95 lies between 1.64 and 1.65 in Table A, so $$z = 1.645$$.
3. $$x = 500 + 1.645 \times 100 = 664.5$$, so a score of about 665 is needed.
4. With no exact table entry, use the closest table probability and its $$z$$.

Step 1, top 5% means a cumulative proportion of 0.95 below the unknown score $$x$$; draw the curve with 0.95 to the left of $$x$$. Step 2, find the $$z$$ whose left area is 0.95. Table A has 0.9495 at $$z = 1.64$$ and 0.9505 at $$z = 1.65$$, so take the closer entry, or $$z = 1.645$$ when the question allows the midpoint. Step 3, unstandardise.

$$
\begin{aligned}
x &= \mu + z\sigma \\
&= 500 + 1.645 \times 100 \\
&= 664.5
\end{aligned}
$$

A score of about 665 is needed. When no entry matches exactly, the deck's rule is to use the closest table probability and its $$z$$; $$z = 1.64$$ or $$1.65$$ gives 664 or 665, and either is accepted.

### Q: Table A only lists areas to the left of $$z$$, and only for a limited range. Explain why one such table is enough for every Normal probability, and write $$P(Z > 1.30)$$ in three equivalent ways, with its value.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** derive  **Id:** 11b4481a
**A:** Parts:
1. Every Normal standardises to $$N(0, 1)$$ by $$Z = \frac{X - \mu}{\sigma}$$, so one curve serves every $$\mu$$ and $$\sigma$$.
2. The standard Normal is symmetric about zero, so a right tail equals the matching left tail.
3. Any area is one minus its complement.
4. $$P(Z > 1.30) = 1 - P(Z \le 1.30) = P(Z < -1.30)$$.
5. $$P(Z > 1.30) = 1 - 0.9032 = 0.0968$$.

Two facts. Every Normal variable standardises to $$N(0, 1)$$ by $$Z = \frac{X - \mu}{\sigma}$$, so one curve serves every $$\mu$$ and $$\sigma$$. And the standard Normal is symmetric about zero, so a right tail equals the matching left tail, and any area is one minus its complement.

$$
\begin{aligned}
P(Z > 1.30) &= 1 - P(Z \le 1.30) \\
&= P(Z < -1.30) \\
&= 1 - 0.9032 = 0.0968
\end{aligned}
$$

### Q: $$X \sim N(\mu, \sigma^2)$$ and $$Z = \frac{X - \mu}{\sigma}$$. Using the lecture 10 rules for the mean and variance of $$aX + b$$, show that $$Z$$ has mean 0 and variance 1. What extra fact, not provable from those rules, does the deck add about the distribution of $$Z$$?
**Topic:** 3o Normal distribution and the empirical rule (symmetric bell shape · μ sets the centre and equals the median · σ sets the spread · N(μ, σ²) carries the variance · 68-95-99.7 rule · pdf formula)  **Lec:** 13  **Type:** derive  **Id:** ee17a467
**A:** Key:
1. Write $$Z = aX + b$$ with $$a = \frac{1}{\sigma}$$ and $$b = -\frac{\mu}{\sigma}$$.
2. $$E(Z) = \frac{1}{\sigma}E(X) - \frac{\mu}{\sigma} = 0$$.
3. $$\operatorname{Var}(Z) = \frac{1}{\sigma^2}\operatorname{Var}(X) = 1$$.
4. The extra fact is that a linear transformation of a Normal variable is still Normal, so $$Z \sim N(0, 1)$$ exactly.

Write $$Z = aX + b$$ with $$a = \frac{1}{\sigma}$$ and $$b = -\frac{\mu}{\sigma}$$.

$$
\begin{aligned}
E(Z) &= \frac{1}{\sigma} E(X) - \frac{\mu}{\sigma} \\
&= \frac{\mu - \mu}{\sigma} = 0 \\[4pt]
\operatorname{Var}(Z) &= \frac{1}{\sigma^2} \operatorname{Var}(X) \\
&= \frac{\sigma^2}{\sigma^2} = 1
\end{aligned}
$$

The rules give the mean and variance of $$Z$$ for any $$X$$, Normal or not. The extra fact is that a linear transformation of a Normal variable is still Normal, so $$Z \sim N(0, 1)$$ exactly. That is why Table A applies, and it is outcome 3o's "preservation under linear transformation".

### Q: $$Y \sim N(300, 36)$$ in this course's notation. Give the mean, the variance and the standard deviation of $$Y$$. What would the same symbols mean in a textbook that writes the standard deviation second?
**Topic:** 3o Normal distribution and the empirical rule (symmetric bell shape · μ sets the centre and equals the median · σ sets the spread · N(μ, σ²) carries the variance · 68-95-99.7 rule · pdf formula)  **Lec:** 13  **Type:** apply  **Id:** 85ea2c31
**A:** Key:
1. In this course the second number is the variance.
2. The mean is 300, the variance is 36 and the standard deviation is 6.
3. A textbook writing $$N(\text{mean}, \text{SD})$$ would mean a standard deviation of 36, a variance of 1296.

The second number is the variance, so the mean is 300, the variance is 36 and the standard deviation is 6. A textbook that writes $$N(\text{mean}, \text{SD})$$ would mean a standard deviation of 36, a variance of 1296. This course always writes the variance, so read $$N(500, 100^2)$$ as a standard deviation of 100.

### Q: You have a data set and want to know whether the 68-95-99.7 rule can be applied to it. Which graph do you draw, and what do you look for? Why is a box plot not enough?
**Topic:** 3o Normal distribution and the empirical rule (symmetric bell shape · μ sets the centre and equals the median · σ sets the spread · N(μ, σ²) carries the variance · 68-95-99.7 rule · pdf formula)  **Lec:** 13  **Type:** recall  **Id:** ce13fc8d
**A:** Parts:
1. Draw a histogram.
2. Look for a roughly symmetric, single-peaked bell shape.
3. A box plot shows only the five-number summary, so it cannot show whether there is one peak or two.

Draw a histogram and look for a roughly symmetric, single-peaked bell shape. Real data are never exactly Normal, and roughly Normal is enough. A box plot shows only the five-number summary, so it cannot show whether there is one peak or two: a two-peaked data set can have a perfectly symmetric box plot.

### Q: Exam scores are $$N(6.5, 1.5^2)$$. Can the 68-95-99.7 rule give $$P(X > 5)$$ exactly? Can it give $$P(X > 6)$$ exactly? For any part it cannot answer, say what it does tell you and find the exact value.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** 89885ce0
**A:** Parts:
1. Yes for $$P(X > 5)$$: 5 is exactly $$\mu - \sigma$$, so $$P(X > 5) = 0.5 + 0.34 = 0.84$$.
2. No for $$P(X > 6)$$: 6 is not a whole number of standard deviations from the mean.
3. The rule only says $$P(X > 6)$$ is between 0.5 and 0.84.
4. Standardise: $$P(X > 6) = P\left(Z > \frac{6 - 6.5}{1.5}\right) = P(Z > -0.33) = 1 - 0.3707 = 0.6293$$.

5 is exactly one standard deviation below the mean, so the rule gives $$P(X > 5) = 0.5 + 0.34 = 0.84$$. 6 is not a whole number of standard deviations from the mean. It sits between $$\mu - \sigma = 5$$ and $$\mu = 6.5$$, so the rule only says $$P(X > 6)$$ is between 0.5 and 0.84. The exact value needs a z-score and Table A.

$$
\begin{aligned}
z &= \frac{6 - 6.5}{1.5} = -0.33 \\
P(X > 6) &= P(Z > -0.33) \\
&= 1 - 0.3707 \\
&= 0.6293
\end{aligned}
$$

### Q: $$m$$ is the median of a continuous random variable $$X$$ with pdf $$f$$ and cdf $$F$$. Which are true, and why: (a) $$P(X \ge m) = 0.5$$, (b) $$f(m) = 0.5$$, (c) $$F(m) = 0.5$$, (d) $$P(X = m) = 0.5$$?
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 13  **Type:** recall  **Id:** 8c920d98
**A:** Parts:
1. (a) is true: the median splits the area under $$f$$ in half, so the area above it is 0.5.
2. (b) is false because $$f(m)$$ is the height of the curve, not an area.
3. (c) is true: $$F(m)$$ is the area below the median, which is 0.5.
4. (d) is false because a continuous $$X$$ has probability 0 at any single value.

(a) and (c). The median splits the area under $$f$$ into two halves, so the area above it and the area below it, $$F(m)$$, are both 0.5. (b) is false because $$f(m)$$ is the height of the curve, not an area. (d) is false because a continuous $$X$$ has probability 0 at any single value. To find $$m$$, solve $$F(m) = 0.5$$. On a written question the exact form, such as $$4 + \ln 2$$, gets full marks; give decimals only when the question asks for them.

### Q: $$X$$ has cdf $$F(x) = 1 - e^{-(x - 4)}$$ for $$x \ge 4$$ and $$F(x) = 0$$ for $$x < 4$$. Find $$P(2 < X < 5)$$ in one line. A student instead integrates $$e^{-(x - 4)}$$ from 2 to 5 and gets about 7.02. What went wrong?
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 13  **Type:** apply  **Id:** 29021105
**A:** Parts:
1. Use the cdf: $$P(2 < X < 5) = F(5) - F(2) = (1 - e^{-1}) - 0 \approx 0.632$$.
2. The student used the pdf's formula where it does not hold: the pdf is 0 below 4, so the integral runs from 4 to 5.

Use the cdf you have: $$P(2 < X < 5) = F(5) - F(2) = (1 - e^{-1}) - 0 \approx 0.632$$. The student used the pdf's formula where it does not hold. The pdf is 0 below 4, so the integral runs from 4 to 5, not 2 to 5. A probability of 7.02 is impossible, which is the check that should have caught it.

## Lec 14 — Ch 5: Normal facts, linear combinations and the sample mean (logged 2026-10-14 from the decks and the recording; numbers changed)

### Q: $$X \sim N(20, 4^2)$$ and $$Y = 3X - 5$$. State the distribution of $$Y$$ with both parameters, say which part of the claim is new beyond the Chapter 4 rules, and find $$P(Y > 70)$$.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** 0648e913
**A:** Key:
1. By Fact 1, $$Y$$ is Normal with mean $$3 \times 20 - 5$$ and variance $$3^2 \times 4^2$$.
2. $$Y \sim N(55, 144)$$, so $$\operatorname{SD}(Y) = 12$$.
3. The new part beyond the Chapter 4 rules is the shape: $$Y$$ is still Normal.
4. $$P(Y > 70) = P\left(Z > \frac{70 - 55}{12}\right) = P(Z > 1.25)$$.
5. $$P(Y > 70) = 1 - 0.8944 = 0.1056$$.

By Fact 1, a linear function of a Normal variable is Normal: $$Y \sim N(3 \times 20 - 5,\; 3^2 \times 4^2) = N(55, 144)$$, so $$\operatorname{SD}(Y) = 12$$. The mean and variance come from the Chapter 4 rules for $$aX + b$$; the new part is the shape, that $$Y$$ is still Normal.

$$
\begin{aligned}
P(Y > 70) &= P\!\left(Z > \frac{70 - 55}{12}\right) \\
&= P(Z > 1.25) \\
&= 1 - 0.8944 = 0.1056
\end{aligned}
$$

### Q: Show that standardising, $$Z = \frac{X - \mu}{\sigma}$$ for $$X \sim N(\mu, \sigma^2)$$, is a special case of Fact 1 ($$Y = aX + b$$ is Normal with mean $$a\mu + b$$ and variance $$a^2\sigma^2$$). Name $$a$$ and $$b$$ and derive the two parameters of $$Z$$.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** derive  **Id:** 0e591dd5
**A:** Key:
1. Write $$Z = \frac{1}{\sigma} X - \frac{\mu}{\sigma}$$, so $$a = \frac{1}{\sigma}$$ and $$b = -\frac{\mu}{\sigma}$$.
2. $$E(Z) = a\mu + b = \frac{\mu}{\sigma} - \frac{\mu}{\sigma} = 0$$.
3. $$\operatorname{Var}(Z) = a^2\sigma^2 = \frac{\sigma^2}{\sigma^2} = 1$$.
4. Fact 1 adds that $$Z$$ is Normal, so $$Z \sim N(0, 1)$$.

Write $$Z = \frac{1}{\sigma} X - \frac{\mu}{\sigma}$$, so $$a = \frac{1}{\sigma}$$ and $$b = -\frac{\mu}{\sigma}$$.

$$
\begin{aligned}
E(Z) &= a\mu + b = \frac{\mu}{\sigma} - \frac{\mu}{\sigma} = 0 \\
\operatorname{Var}(Z) &= a^2\sigma^2 = \frac{\sigma^2}{\sigma^2} = 1
\end{aligned}
$$

Fact 1 adds that $$Z$$ is Normal, so $$Z \sim N(0, 1)$$. That is why one table of $$\Phi$$ serves every Normal distribution.

### Q: $$X_1 \sim N(10, 2^2)$$ and $$X_2 \sim N(14, 3^2)$$ are independent. Let $$D = X_1 - X_2$$. Give the distribution of $$D$$ and find $$P(X_1 > X_2)$$. A classmate wrote $$\operatorname{Var}(D) = 4 - 9 = -5$$; say what went wrong.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** c217f9f6
**A:** Key:
1. By Fact 2 with $$a_1 = 1$$ and $$a_2 = -1$$, $$D$$ is Normal with mean $$10 - 14$$ and variance $$1^2 \times 4 + (-1)^2 \times 9$$.
2. $$D \sim N(-4, 13)$$, with $$\operatorname{SD}(D) = \sqrt{13} = 3.606$$.
3. $$P(X_1 > X_2) = P(D > 0) = P\left(Z > \frac{0 - (-4)}{3.606}\right) = P(Z > 1.11)$$.
4. $$P(X_1 > X_2) = 1 - 0.8665 = 0.1335$$.
5. The classmate subtracted variances; coefficients enter squared, so a minus sign still adds variance.

$$D$$ is a linear combination with $$a_1 = 1$$ and $$a_2 = -1$$, so by Fact 2 it is Normal with mean $$10 - 14 = -4$$ and variance $$1^2 \times 4 + (-1)^2 \times 9 = 13$$. So $$D \sim N(-4, 13)$$ and $$\operatorname{SD}(D) = \sqrt{13} = 3.606$$.

$$
\begin{aligned}
P(X_1 > X_2) &= P(D > 0) \\
&= P\!\left(Z > \frac{0 - (-4)}{3.606}\right) \\
&= P(Z > 1.11) \\
&= 1 - 0.8665 = 0.1335
\end{aligned}
$$

The classmate subtracted variances. Coefficients enter the variance squared, so a minus sign in the combination still adds variance; a variance can never be negative.

### Q: Four bolts are laid end to end. Each length is independently $$N(50, 0.2^2)$$ mm. Give the distribution of the total length $$T$$ and find $$P(T > 200.6)$$. Why is $$\operatorname{Var}(T)$$ not $$16 \times 0.04$$?
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** 56d12dbe
**A:** Key:
1. By Fact 2 with every $$a_i = 1$$, $$T \sim N(4 \times 50,\; 4 \times 0.04)$$.
2. $$T \sim N(200, 0.16)$$, so $$\operatorname{SD}(T) = 0.4$$.
3. $$P(T > 200.6) = P\left(Z > \frac{200.6 - 200}{0.4}\right) = P(Z > 1.5) = 1 - 0.9332 = 0.0668$$.
4. $$16 \times 0.04$$ is the variance of $$4X_1$$, one bolt scaled by 4; four independent bolts add their variances once each.

The bolts are identically distributed and independent, so Fact 2 with every $$a_i = 1$$ gives $$T \sim N(4 \times 50,\; 4 \times 0.04) = N(200, 0.16)$$ and $$\operatorname{SD}(T) = 0.4$$.

$$
\begin{aligned}
P(T > 200.6) &= P\!\left(Z > \frac{200.6 - 200}{0.4}\right) \\
&= P(Z > 1.5) \\
&= 1 - 0.9332 = 0.0668
\end{aligned}
$$

$$16 \times 0.04$$ would be the variance of $$4X_1$$, one bolt's length scaled by 4. Four different bolts vary independently, so their variances add once each: $$4 \times 0.04$$, not $$4^2 \times 0.04$$.

### Q: $$X_1, \ldots, X_n$$ is a Normal sample with mean $$\mu$$ and variance $$\sigma^2$$. Derive $$E(\bar{X})$$ and $$\operatorname{Var}(\bar{X})$$ from the Chapter 4 rules, say which of the two steps needs independence, and say where the claim that $$\bar{X}$$ is Normal comes from.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** derive  **Id:** 0fcb555a
**A:** Parts:
1. Write $$\bar{X} = \frac{1}{n}(X_1 + \cdots + X_n)$$ and pull the constant out: $$E(\bar{X}) = \frac{1}{n}\{n\mu\} = \mu$$.
2. $$\operatorname{Var}(\bar{X}) = \frac{1}{n^2}\{n\sigma^2\} = \frac{\sigma^2}{n}$$.
3. The variance step needs independence; the mean step holds for any variables.
4. Normality comes from Fact 2: $$\bar{X}$$ is a linear combination of independent Normals with every $$a_i = \frac{1}{n}$$.

Write $$\bar{X} = \frac{1}{n}(X_1 + \cdots + X_n)$$ and pull the constant out.

$$
\begin{aligned}
E(\bar{X}) &= \frac{1}{n}\{E(X_1) + \cdots + E(X_n)\} \\
&= \frac{1}{n}\{n\mu\} = \mu \\[6pt]
\operatorname{Var}(\bar{X}) &= \frac{1}{n^2}\{\operatorname{Var}(X_1) + \cdots + \operatorname{Var}(X_n)\} \\
&= \frac{1}{n^2}\{n\sigma^2\} = \frac{\sigma^2}{n}
\end{aligned}
$$

The mean step holds for any variables, because expectation of a sum always adds. The variance step needs independence, because otherwise covariance terms appear in the sum. The shape comes from Fact 2: $$\bar{X}$$ is a linear combination of independent Normals with every $$a_i = \frac{1}{n}$$, so it is Normal, $$\bar{X} \sim N(\mu, \frac{\sigma^2}{n})$$.

### Q: Test scores are $$N(100, 12^2)$$. For a random sample of 16 students, find $$P(\bar{X} > 106)$$, then find $$P(X > 106)$$ for one student. Explain in one sentence why the two differ so much.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** 7279e870
**A:** Key:
1. By Fact 3, $$\bar{X} \sim N(100, \frac{144}{16}) = N(100, 9)$$, so $$\operatorname{SD}(\bar{X}) = 3$$.
2. $$P(\bar{X} > 106) = P\left(Z > \frac{106 - 100}{3}\right) = P(Z > 2) = 0.0228$$.
3. $$P(X > 106) = P\left(Z > \frac{106 - 100}{12}\right) = P(Z > 0.5) = 0.3085$$.
4. The mean of 16 has SD $$\frac{12}{\sqrt{16}} = 3$$, so 6 points is two SDs for the mean but half an SD for one score.

By Fact 3, $$\bar{X} \sim N(100, \frac{144}{16}) = N(100, 9)$$, so $$\operatorname{SD}(\bar{X}) = 3$$.

$$
\begin{aligned}
P(\bar{X} > 106) &= P\!\left(Z > \frac{106 - 100}{3}\right) = P(Z > 2) \\
&= 1 - 0.9772 = 0.0228 \\[6pt]
P(X > 106) &= P\!\left(Z > \frac{106 - 100}{12}\right) = P(Z > 0.5) \\
&= 1 - 0.6915 = 0.3085
\end{aligned}
$$

An average of 16 scores varies with standard deviation $$\frac{12}{\sqrt{16}} = 3$$, a quarter of one score's 12, so a mean 6 points above 100 is two standard deviations out while a single score 6 points above is only half of one.

### Q: What do $$\phi$$ and $$\Phi$$ denote in the deck's notation? Write $$P(-0.4 < Z < 1.2)$$ using $$\Phi$$ and evaluate it from Table A. What is $$\Phi(0)$$, and why?
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** a773eeda
**A:** Parts:
1. $$\phi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$$ is the standard Normal pdf.
2. $$\Phi(z) = P(Z \le z)$$ is the standard Normal cdf, the area to the left of $$z$$ that Table A lists.
3. $$P(-0.4 < Z < 1.2) = \Phi(1.2) - \Phi(-0.4) = 0.8849 - 0.3446 = 0.5403$$.
4. $$\Phi(0) = 0.5$$, because the standard Normal is symmetric about 0.

$$\phi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$$ is the standard Normal pdf, and $$\Phi(z) = P(Z \le z) = \int_{-\infty}^{z} \phi(t)\, dt$$ is the standard Normal cdf, the area to the left of $$z$$ that Table A lists.

$$
\begin{aligned}
P(-0.4 < Z < 1.2) &= \Phi(1.2) - \Phi(-0.4) \\
&= 0.8849 - 0.3446 \\
&= 0.5403
\end{aligned}
$$

$$\Phi(0) = 0.5$$, because the standard Normal is symmetric about 0, so half the area lies to the left of it.

### Q: Mark each claim true or false and fix the false ones. (a) For a sample of 25 from $$N(\mu, \sigma^2)$$, $$\operatorname{SD}(\bar{X}) = \frac{\sigma}{25}$$. (b) If $$X$$ is Normal then $$-2X + 7$$ is Normal with variance $$-2\sigma^2$$. (c) $$E(\bar{X}) = \mu$$ holds even if the sample values are not independent.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** 73e74460
**A:** Parts:
1. (a) False: $$\operatorname{SD}(\bar{X}) = \frac{\sigma}{\sqrt{25}} = \frac{\sigma}{5}$$.
2. (b) False in the variance: $$-2X + 7$$ is Normal with variance $$(-2)^2\sigma^2 = 4\sigma^2$$.
3. (c) True.

(a) False. $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{25}$$, so $$\operatorname{SD}(\bar{X}) = \frac{\sigma}{\sqrt{25}} = \frac{\sigma}{5}$$; the square root shrinks the spread by $$\sqrt{n}$$, not $$n$$. (b) False in the variance. $$-2X + 7$$ is Normal by Fact 1, with mean $$-2\mu + 7$$ and variance $$(-2)^2\sigma^2 = 4\sigma^2$$; a variance is never negative. (c) True. Expectation of a sum always adds, so the mean of $$\bar{X}$$ is $$\mu$$ regardless of independence; only the variance formula needs it.

### Q: $$Z$$ is standard Normal. True or false, without a table: (a) $$P(Z < 4.2)$$ is about 0. (b) $$P(-2.4 < Z < -1.3) = P(1.3 < Z < 2.4)$$. Then give the value in (b) from Table A.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 14  **Type:** recall  **Id:** ee4e9e36
**A:** Parts:
1. (a) False: $$P(Z < 4.2)$$ is almost 1.
2. (b) True.
3. The value is $$\Phi(2.40) - \Phi(1.30) = 0.9918 - 0.9032 = 0.0886$$.

(a) False. 4.2 is far above the mean, so everything below it is almost the whole area, and $$P(Z < 4.2)$$ is almost 1. The table stops at 3.49, where the cumulative probability is already 0.9998. (b) True, because the standard Normal curve is symmetric about 0, so the two strips are mirror images. Draw it rather than calculate. The value is $$\Phi(2.40) - \Phi(1.30) = 0.9918 - 0.9032 = 0.0886$$.

### Q: Find the cutoff $$a$$ with $$P(Z < a) = 0.025$$, using only the positive-z table. Then find the score that cuts off the lowest 2.5% when scores are $$N(70, 8^2)$$.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 14  **Type:** apply  **Id:** 10cf9b8f
**A:** Key:
1. The lowest 2.5% is the left tail, so $$a$$ is negative and by symmetry $$-a$$ has 0.975 of the area to its left.
2. Table A has 0.9750 at 1.96, so $$a = -1.96$$.
3. Unstandardise: $$x = 70 + (-1.96)(8) = 54.32$$.

The lowest 2.5% is in the left tail, so $$a$$ is negative. By symmetry, $$-a$$ has 0.975 of the area to its left. Table A has 0.9750 exactly at 1.96, so $$a = -1.96$$. Unstandardise:

$$
\begin{aligned}
x &= \mu + z\sigma \\
&= 70 + (-1.96)(8) \\
&= 54.32
\end{aligned}
$$

### Q: A written question says: exam scores are $$N(60, 8^2)$$; what proportion of students score above 70? List what a full-marks answer writes down, in order, and give the answer.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 14  **Type:** apply  **Id:** d33eb13c
**A:** Parts:
1. The answer opens by defining the random variable in words: $$X$$ is a student's exam score.
2. It then states the distribution, $$X \sim N(60, 8^2)$$, before the probability statement.
3. It writes the probability statement and standardises: $$P(X > 70) = P\left(Z > \frac{70 - 60}{8}\right) = P(Z > 1.25)$$.
4. It draws the curve with the right tail shaded.
5. It gives $$1 - 0.8944 = 0.1056$$ and says it in words: about 10.6% of students score above 70.

Each step earns part marks, and the picture lets the grader see a correct method even if the arithmetic slips.
1. Define the random variable in words: $$X$$ is a student's exam score. The question does not do this for you.
2. State its distribution: $$X \sim N(60, 8^2)$$.
3. Write the probability statement: $$P(X > 70)$$.
4. Standardise, draw the curve with the right tail shaded, and use the table.

$$
\begin{aligned}
P(X > 70) &= P\left(Z > \frac{70 - 60}{8}\right) \\
&= P(Z > 1.25) \\
&= 1 - 0.8944 \\
&= 0.1056
\end{aligned}
$$

5. Say it in words: about 10.6% of students score above 70.

### Q: Standardising gives $$z = 1.2873$$. What do you look up in Table A, and what is $$P(Z < z)$$?
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 14  **Type:** recall  **Id:** 6e5b295f
**A:** Key:
1. Round to two decimals, 1.29, and look up row 1.2, column .09.
2. $$P(Z < 1.29) = 0.9015$$.

The table only has two decimals, so round to 1.29 and look up row 1.2, column .09: $$P(Z < 1.29) = 0.9015$$.

## WeBWorK 5 — Ch 5 (opened Oct 13, due Thu Oct 22; banked 2026-10-15, numbers changed)

### Q: WeBWorK-style. The length of a coil of copper wire has mean 120 m and standard deviation 8 m. Four coils are chosen at random. What is the variance of the total length? Pick one: 2 $$\mathrm{m}^2$$, 32 $$\mathrm{m}^2$$, 256 $$\mathrm{m}^2$$, 480 $$\mathrm{m}^2$$ or 1024 $$\mathrm{m}^2$$.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** WW5  **Type:** apply  **Id:** df254aaa
**A:** Key:
1. The total is a sum of four independent lengths, so the variances add: $$4 \times 8^2$$.
2. The variance is 256 $$\mathrm{m}^2$$.

256 $$\mathrm{m}^2$$. The total is a sum of four independent lengths, so the variances add and the standard deviations do not.

$$
\begin{aligned}
\operatorname{Var}(X_1 + \dots + X_4) &= 4 \times 8^2 \\
&= 256
\end{aligned}
$$

The trap options are 32, which adds the standard deviations, and 1024, which is $$\operatorname{Var}(4X) = 16 \times 64$$, the variance of one coil measured four times over, not of four different coils.

### Q: WeBWorK-style. Which Normal distribution has the widest spread: mean 5 with standard deviation 1.5, mean $$-2$$ with standard deviation 4, mean 10 with standard deviation 2.5, mean 0 with standard deviation 3, or none of them?
**Topic:** 3o Normal distribution and the empirical rule (symmetric bell shape · μ sets the centre and equals the median · σ sets the spread · N(μ, σ²) carries the variance · 68-95-99.7 rule · pdf formula)  **Lec:** WW5  **Type:** apply  **Id:** a99b9f40
**A:** Key:
1. Mean $$-2$$ with standard deviation 4 has the widest spread.

The one with mean $$-2$$ and standard deviation 4. The spread of a Normal distribution is set by $$\sigma$$ alone; $$\mu$$ only slides the curve along the axis, so a large or negative mean says nothing about width.

### Q: WeBWorK-style. $$X \sim N(30, 2^2)$$. What is $$E(X^2)$$: 896, 900, 902, 904, or not enough information?
**Topic:** 3j Rules for the mean and variance (E of aX + b · E of a sum always adds · E of XY splits only under independence · Var of aX + b is a² Var X · proof of the shortcut)  **Lec:** WW5  **Type:** apply  **Id:** cf97eed2
**A:** Key:
1. Rearrange the variance shortcut: $$E(X^2) = \operatorname{Var}(X) + \mu^2 = 4 + 900$$.
2. $$E(X^2) = 904$$.

904. Rearrange the variance shortcut $$\operatorname{Var}(X) = E(X^2) - \mu^2$$.

$$
\begin{aligned}
E(X^2) &= \operatorname{Var}(X) + \mu^2 \\
&= 4 + 900 = 904
\end{aligned}
$$

The mean and variance are enough; the Normal shape is not even needed. The trap is 900, which forgets the variance term.

### Q: WeBWorK-style. Chain lengths are Normal with mean 3.5 cm and standard deviation 0.3 cm. Find $$\ell$$ with $$P(L > \ell) = 0.02$$. Pick one: 0.30, 2.88, 3.50, 4.12 or 5.55 cm.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x - μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** WW5  **Type:** apply  **Id:** 21d596f1
**A:** Key:
1. Backward: an upper tail of 0.02 means finding $$z$$ with $$\Phi(z) = 0.98$$, then $$\ell = \mu + z\sigma$$.
2. $$z = 2.054$$, so $$\ell = 3.5 + 2.054 \times 0.3$$.
3. $$\ell = 4.12$$ cm.

4.12 cm. This is a backward problem: an upper tail of 0.02 means an area of 0.98 to the left, so find the $$z$$ with $$\Phi(z) = 0.98$$, then unstandardise.

$$
\begin{aligned}
z &= 2.054 \\
\ell &= \mu + z\sigma \\
&= 3.5 + 2.054 \times 0.3 \\
&= 4.12
\end{aligned}
$$

The trap is 2.88, which uses $$-2.054$$ and gives the value with 2% below it.

### Q: WeBWorK-style. $$X \sim N(50, 6^2)$$. Which is the interquartile range: 54.05 - 45.95 = 8.09, 56 - 44 = 12, 61.76 - 38.24 = 23.52, 51.51 - 48.49 = 3.02, or 50.67 - 49.33 = 1.34?
**Topic:** 3p Z-scores and standard Normal calculations (z = (x - μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** WW5  **Type:** apply  **Id:** 8ff2c4e7
**A:** Key:
1. The quartiles sit at $$\Phi(z) = 0.25$$ and $$0.75$$, which is $$z = \pm 0.6745$$.
2. $$Q_3 = 50 + 0.6745 \times 6 = 54.05$$ and $$Q_1 = 50 - 0.6745 \times 6 = 45.95$$.
3. The IQR is $$54.05 - 45.95 = 8.09$$.

54.05 - 45.95 = 8.09. The quartiles sit at $$\Phi(z) = 0.25$$ and $$0.75$$, which is $$z = \pm 0.6745$$, so each quartile is $$0.6745\sigma$$ from the mean.

$$
\begin{aligned}
Q_3 &= 50 + 0.6745 \times 6 = 54.05 \\
Q_1 &= 50 - 0.6745 \times 6 = 45.95 \\
\text{IQR} &= 1.349\sigma = 8.09
\end{aligned}
$$

The traps are $$\mu \pm \sigma$$ (12, the middle 68%) and $$\mu \pm 1.96\sigma$$ (23.52, the middle 95%).

### Q: WeBWorK-style. Windscreen wipers last on average 4 years, Normal with standard deviation 1.5 years. Find the probability that a wiper's lifetime is not within 1.2 years of the mean.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x - μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** WW5  **Type:** apply  **Id:** db14e51a
**A:** Key:
1. Not within 1.2 years is both tails, $$|X - 4| > 1.2$$, so $$P(|Z| > 0.8) = 2(1 - \Phi(0.8))$$.
2. $$2(1 - 0.7881) = 0.4238$$.

0.4238. "Not within 1.2 years of the mean" is both tails, $$|X - 4| > 1.2$$, so both tails of $$Z$$ beyond $$1.2 / 1.5 = 0.8$$.

$$
\begin{aligned}
P(|Z| > 0.8) &= 2\,(1 - \Phi(0.8)) \\
&= 2\,(1 - 0.7881) \\
&= 0.4238
\end{aligned}
$$

The usual miss is reporting one tail, 0.2119, or the inside, 0.5762.

## Lec 15 — Ch 6: Bernoulli and Binomial distributions (prepared 2026-10-16 from the before-class deck; numbers changed; the recording and the after-class derivation file are checked in when they are posted)

### Q: Parts from a machine pass inspection with probability 0.9, independently of one another. Let $$X$$ be the number that pass among 6 parts. Name the distribution of $$X$$ with its parameters, check the three assumptions, and find $$P(X = 5)$$.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** apply  **Id:** 3a6d068c
**A:** Key:
1. $$X \sim \text{Bin}(6, 0.9)$$, so $$P(X = 5) = \binom{6}{5} 0.9^{5} \times 0.1^{1}$$.
2. The three assumptions hold: $$n = 6$$ pass-or-fail trials, independent trials, and the same $$p = 0.9$$ on every trial.
3. $$P(X = 5) = 0.3543$$.

$$X \sim \text{Bin}(6, 0.9)$$. The assumptions hold: there are $$n = 6$$ trials, each ends in pass or fail; the trials are independent; every trial has the same $$p = 0.9$$.

$$
\begin{aligned}
P(X = 5) &= \binom{6}{5} 0.9^{5} \times 0.1^{1} \\
&= 6 \times 0.59049 \times 0.1 \\
&= 0.3543
\end{aligned}
$$

### Q: Derive $$E(X)$$ and $$\operatorname{Var}(X)$$ for $$X \sim \text{Bernoulli}(p)$$ from the definitions of a discrete mean and variance. Then say what the mean and variance become for the number of successes in $$n$$ independent trials, and which Chapter 4 rule you used.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** derive  **Id:** 9ad243aa
**A:** Parts:
1. $$E(X) = 0 \times (1 - p) + 1 \times p = p$$.
2. $$E(X^2) = p$$, so $$\operatorname{Var}(X) = p - p^2 = p(1 - p)$$.
3. The count in $$n$$ independent trials is a sum of $$n$$ Bernoullis, so $$E = np$$ and $$\operatorname{Var} = np(1 - p)$$.
4. The rule used is the variance of a sum of independent variables, with every coefficient equal to 1.

$$X$$ takes the value 1 with probability $$p$$ and 0 with probability $$1 - p$$.

$$
\begin{aligned}
E(X) &= 0 \times (1 - p) + 1 \times p = p \\
E(X^2) &= 0^2 (1 - p) + 1^2 p = p \\
\operatorname{Var}(X) &= E(X^2) - [E(X)]^2 \\
&= p - p^2 = p(1 - p)
\end{aligned}
$$

The Binomial count is the sum of $$n$$ such variables. Means add always, so $$E = np$$; the variables are independent, so the variances add too, $$\operatorname{Var} = np(1 - p)$$. That is the Chapter 4 rule for the variance of a sum of independent variables, with every coefficient equal to 1.

### Q: Explain in two sentences why the Binomial pmf has the factor $$\binom{n}{x}$$ in front of $$p^{x}(1 - p)^{n - x}$$. Then evaluate $$\binom{7}{2}$$, $$\binom{5}{5}$$ and $$\binom{n}{0}$$.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** derive  **Id:** ec3cc529
**A:** Parts:
1. One particular order of $$x$$ successes and $$n - x$$ failures has probability $$p^{x}(1 - p)^{n - x}$$ by independence.
2. There are $$\binom{n}{x}$$ disjoint orders with that same probability, so the probabilities add.
3. $$\binom{7}{2} = \frac{7 \times 6}{2} = 21$$.
4. $$\binom{5}{5} = 1$$.
5. $$\binom{n}{0} = 1$$.

One particular order of $$x$$ successes and $$n - x$$ failures has probability $$p^{x}(1 - p)^{n - x}$$ by independence. There are $$\binom{n}{x}$$ different orders, each with that same probability, and the orders are disjoint events, so the probabilities add.

$$
\begin{aligned}
\binom{7}{2} &= \frac{7!}{2!\,5!} = \frac{7 \times 6}{2} = 21 \\
\binom{5}{5} &= \frac{5!}{5!\,0!} = 1 \\
\binom{n}{0} &= \frac{n!}{0!\,n!} = 1
\end{aligned}
$$

Both of the last two use $$0! = 1$$.

### Q: An inspector draws 15 phones without replacement from a shipment of 120, of which 8% are defective. Can the number of defectives be modelled as Binomial? Name the assumption at risk and the rule that decides. Would the answer change for a shipment of 200?
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** apply  **Id:** 13bcddf7
**A:** Parts:
1. No: $$\frac{15}{120} = 12.5\%$$ is more than 10%, so the Binomial model cannot be used.
2. Sampling without replacement puts the independence assumption at risk.
3. The 10% condition decides.
4. For 200, $$\frac{15}{200} = 7.5\%$$ is within the condition, so the count is $$\text{Bin}(15, 0.08)$$.

Sampling without replacement makes the trials dependent, so the independence assumption is at risk. The 10% condition decides: the Binomial model may be used when the sample is at most 10% of the population. Here $$\frac{15}{120} = 12.5\%$$, more than 10%, so the Binomial model cannot be used.

For a shipment of 200 the sample is $$\frac{15}{200} = 7.5\%$$, within the condition, so the count is modelled as $$\text{Bin}(15, 0.08)$$.

### Q: Which of these counts are Binomial, and with what parameters? For each one that is not, name the assumption that fails. (a) The number of sixes in 10 rolls of a fair die. (b) The number of rolls of a fair die until the first six. (c) The number of defective bulbs in a box of 20 when each bulb is defective with probability 0.02 independently. (d) The number of red cards among 5 drawn without replacement from a 52-card deck.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** apply  **Id:** 6948012c
**A:** Parts:
1. (a) is Binomial, $$\text{Bin}(10, \frac{1}{6})$$.
2. (b) is not Binomial: the number of trials is not fixed, since it counts trials until the first success (Geometric).
3. (c) is Binomial, $$\text{Bin}(20, 0.02)$$.
4. (d) is without replacement, but $$\frac{5}{52} = 9.6\%$$ is within the 10% condition, so it is modelled as $$\text{Bin}(5, 0.5)$$.

(a) Binomial, $$\text{Bin}(10, \frac{1}{6})$$: fixed trials, two outcomes, independent, same $$p$$.

(b) Not Binomial. The number of trials is not fixed; the variable counts trials until the first success, which is the Geometric distribution of the next lecture.

(c) Binomial, $$\text{Bin}(20, 0.02)$$.

(d) The draws are without replacement, so the trials are dependent, but $$\frac{5}{52} = 9.6\%$$ is within the 10% condition, so the count is modelled as $$\text{Bin}(5, 0.5)$$.

### Q: $$X \sim \text{Bin}(12, 0.25)$$. Find $$E(X)$$, $$\operatorname{Var}(X)$$ and $$\operatorname{SD}(X)$$, then $$P(X \le 1)$$.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** apply  **Id:** 73f64d65
**A:** Key:
1. Use $$E = np$$ and $$\operatorname{Var} = np(1 - p)$$: $$12 \times 0.25$$ and $$12 \times 0.25 \times 0.75$$.
2. $$E(X) = 3$$, $$\operatorname{Var}(X) = 2.25$$ and $$\operatorname{SD}(X) = 1.5$$.
3. $$P(X \le 1) = 0.75^{12} + 12 \times 0.25 \times 0.75^{11}$$.
4. $$P(X \le 1) = 0.0317 + 0.1267 = 0.1584$$.


$$
\begin{aligned}
E(X) &= 12 \times 0.25 = 3 \\
\operatorname{Var}(X) &= 12 \times 0.25 \times 0.75 = 2.25 \\
\operatorname{SD}(X) &= \sqrt{2.25} = 1.5
\end{aligned}
$$

$$P(X \le 1)$$ adds the two smallest values.

$$
\begin{aligned}
P(X = 0) &= 0.75^{12} = 0.0317 \\
P(X = 1) &= 12 \times 0.25 \times 0.75^{11} = 0.1267 \\
P(X \le 1) &= 0.0317 + 0.1267 = 0.1584
\end{aligned}
$$

### Q: A classmate writes: "For $$X \sim \text{Bernoulli}(0.3)$$ the pmf is $$P(X = x) = 0.3^{x} \times 0.7^{1 - x}$$, so $$P(X = 2) = 0.3^{2} \times 0.7^{-1} = 0.129$$." What is wrong, and what are $$P(X = 2)$$ and $$\operatorname{Var}(X)$$?
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** critique  **Id:** 24134d22
**A:** Key:
1. The pmf formula applies only on the support $$x = 0, 1$$; a Bernoulli variable takes no other value.
2. $$P(X = 2) = 0$$.
3. $$\operatorname{Var}(X) = p(1 - p) = 0.3 \times 0.7 = 0.21$$.

The pmf formula only applies on the support $$x = 0, 1$$; a Bernoulli variable is 1 on a success and 0 on a failure and takes no other value. So $$P(X = 2) = 0$$. The variance is $$p(1 - p) = 0.3 \times 0.7 = 0.21$$.

## Lec 16 — Ch 6: Binomial examples (prepared 2026-10-23 from the after-class deck; numbers changed)

### Q: A biased coin lands heads with probability 0.6 and is tossed 6 times. Let $$X$$ be the number of heads. Find $$P(X = 5)$$, then the mean and the standard deviation of $$X$$.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** apply  **Id:** fac52af4
**A:** Key:
1. $$X \sim \text{Bin}(6, 0.6)$$, so $$P(X = 5) = \binom{6}{5}(0.6)^5(0.4)^1$$.
2. $$P(X = 5) = 0.1866$$.
3. $$E(X) = 6 \times 0.6 = 3.6$$.
4. $$\operatorname{SD}(X) = \sqrt{6 \times 0.6 \times 0.4} = 1.2$$.

$$X \sim \text{Bin}(6, 0.6)$$. The 6 in front counts the orders in which the one tail can fall.

$$
\begin{aligned}
P(X = 5) &= \binom{6}{5}(0.6)^5(0.4)^1 \\
&= 6 \times 0.07776 \times 0.4 \\
&= 0.1866 \\[4pt]
E(X) &= 6 \times 0.6 = 3.6 \\
\operatorname{Var}(X) &= 6 \times 0.6 \times 0.4 = 1.44 \\
\operatorname{SD}(X) &= \sqrt{1.44} = 1.2
\end{aligned}
$$

### Q: $$X \sim \text{Bin}(12, 0.25)$$. Write each event as a sum of pmf terms or as a complement, without computing: (a) fewer than 2, (b) at most 3, (c) at least 2, (d) more than 10.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** apply  **Id:** bde9ee8e
**A:** Parts:
1. (a) $$P(X < 2) = P(X = 0) + P(X = 1)$$.
2. (b) $$P(X \le 3) = P(X = 0) + P(X = 1) + P(X = 2) + P(X = 3)$$, including 3.
3. (c) $$P(X \ge 2) = 1 - P(X = 0) - P(X = 1)$$, the complement of (a).
4. (d) $$P(X > 10) = P(X = 11) + P(X = 12)$$.

- (a) $$P(X < 2) = P(X = 0) + P(X = 1)$$, because "fewer than 2" stops at 1.
- (b) $$P(X \le 3) = P(X = 0) + P(X = 1) + P(X = 2) + P(X = 3)$$, because "at most" includes 3.
- (c) $$P(X \ge 2) = 1 - P(X = 0) - P(X = 1)$$, the complement of (a), which saves eleven terms.
- (d) $$P(X > 10) = P(X = 11) + P(X = 12)$$, because "more than 10" starts at 11.

### Q: 25% of drivers come to a complete stop at a flashing red light. Twelve drivers are chosen at random. Find the probability that exactly 3 stop, the expected number who stop, and the standard deviation of that number.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** apply  **Id:** 8f6ea33c
**A:** Key:
1. $$X \sim \text{Bin}(12, 0.25)$$, assuming independent drivers, so $$P(X = 3) = \binom{12}{3}(0.25)^3(0.75)^9$$.
2. $$P(X = 3) = 0.2581$$.
3. $$E(X) = 12 \times 0.25 = 3$$.
4. $$\operatorname{SD}(X) = \sqrt{12 \times 0.25 \times 0.75} = 1.5$$.

$$X \sim \text{Bin}(12, 0.25)$$, assuming drivers act independently.

$$
\begin{aligned}
P(X = 3) &= \binom{12}{3}(0.25)^3(0.75)^9 \\
&= 220 \times 0.015625 \times 0.07508 \\
&= 0.2581 \\[4pt]
E(X) &= 12 \times 0.25 = 3 \\
\operatorname{SD}(X) &= \sqrt{12 \times 0.25 \times 0.75} \\
&= \sqrt{2.25} = 1.5
\end{aligned}
$$

### Q: $$X \sim \text{Bin}(8, 0.3)$$. A classmate writes $$P(X \ge 2) = 1 - P(X = 1)$$ and $$P(X > 3) = 1 - P(X \le 3)$$. Which line is right, which is wrong and why, and what is $$P(X \ge 2)$$?
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** critique  **Id:** ca359bf6
**A:** Key:
1. The first line is wrong: the complement of "at least 2" is "0 or 1", and it drops $$P(X = 0)$$.
2. The second line is right.
3. $$P(X \ge 2) = 1 - 0.7^8 - 8(0.3)(0.7)^7$$.
4. $$P(X \ge 2) = 1 - 0.0576 - 0.1977 = 0.7447$$.

The second line is right: "more than 3" starts at 4, so its complement is "at most 3". The first line is wrong, because the complement of "at least 2" is "0 or 1", and the classmate dropped $$P(X = 0)$$.

$$
\begin{aligned}
P(X = 0) &= 0.7^8 = 0.0576 \\
P(X = 1) &= 8(0.3)(0.7)^7 = 0.1977 \\
P(X \ge 2) &= 1 - 0.0576 - 0.1977 \\
&= 0.7447
\end{aligned}
$$

### Q: Each of 7 emergency generators starts with probability 0.95, independently of the others. Find the probability that all 7 start, the probability that at least 6 start, and the expected number that fail to start.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** apply  **Id:** 30447b85
**A:** Key:
1. $$X \sim \text{Bin}(7, 0.95)$$ counts the starts, so $$P(X = 7) = 0.95^7$$.
2. $$P(X = 7) = 0.6983$$.
3. $$P(X \ge 6) = 0.6983 + 7(0.95)^6(0.05) = 0.6983 + 0.2573 = 0.9556$$.
4. The failures are $$\text{Bin}(7, 0.05)$$, so the expected number that fail is $$7 \times 0.05 = 0.35$$.

$$X \sim \text{Bin}(7, 0.95)$$ counts the generators that start.

$$
\begin{aligned}
P(X = 7) &= 0.95^7 = 0.6983 \\
P(X = 6) &= 7(0.95)^6(0.05) = 0.2573 \\
P(X \ge 6) &= 0.6983 + 0.2573 = 0.9556
\end{aligned}
$$

The failures are $$7 - X \sim \text{Bin}(7, 0.05)$$, so the expected number that fail is $$7 \times 0.05 = 0.35$$.

### Q: $$X \sim \text{Bin}(n, p)$$ counts successes and $$Y = n - X$$ counts failures. Show that $$Y \sim \text{Bin}(n, 1 - p)$$, then use it to find $$P(X \ge 10)$$ for $$X \sim \text{Bin}(12, 0.9)$$ with three terms instead of ten.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** derive  **Id:** 34e44486
**A:** Key:
1. $$Y = y$$ is the event $$X = n - y$$, so $$P(Y = y) = \binom{n}{n - y} p^{n - y}(1 - p)^{y}$$.
2. Since $$\binom{n}{n - y} = \binom{n}{y}$$, this is the $$\text{Bin}(n, 1 - p)$$ pmf.
3. At least 10 successes is at most 2 failures: $$P(X \ge 10) = P(Y \le 2)$$ with $$Y \sim \text{Bin}(12, 0.1)$$.
4. $$P(Y \le 2) = 0.9^{12} + 12(0.1)(0.9)^{11} + 66(0.1)^2(0.9)^{10}$$.
5. $$P(X \ge 10) = 0.2824 + 0.3766 + 0.2301 = 0.8891$$.

$$Y = y$$ is the same event as $$X = n - y$$, and $$\binom{n}{n - y} = \binom{n}{y}$$:

$$
\begin{aligned}
P(Y = y) &= P(X = n - y) \\
&= \binom{n}{n - y} p^{n - y}(1 - p)^{y} \\
&= \binom{n}{y} (1 - p)^{y} p^{n - y}
\end{aligned}
$$

which is the $$\text{Bin}(n, 1 - p)$$ pmf. "At least 10 successes" is "at most 2 failures", with $$Y \sim \text{Bin}(12, 0.1)$$:

$$
\begin{aligned}
P(X \ge 10) &= P(Y \le 2) \\
&= 0.9^{12} + 12(0.1)(0.9)^{11} + 66(0.1)^2(0.9)^{10} \\
&= 0.2824 + 0.3766 + 0.2301 \\
&= 0.8891
\end{aligned}
$$

## Lec 17 — Ch 6: Binomial suitability, Activity 7 and the Geometric distribution (prepared 2026-10-23 from the after-class deck and the Activity 7 solutions; numbers changed)

### Q: Can the Binomial model the count, and why? (a) A pool has 8 civil and 4 computer science students, and a team of 4 is picked at random; $$X$$ is the number of computer science students on the team. (b) A pool has 300 civil and 200 computer science students, and a committee of 12 is picked at random; $$X$$ is the same count.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 17  **Type:** apply  **Id:** 5adcb589
**A:** Parts:
1. (a) No: the team is 4 of 12 people, so picking without replacement makes the trials dependent and $$p$$ not constant.
2. (b) Yes: the committee is 12 of 500, 2.4% of the pool, so the 10% condition holds.

- (a) No. The team is 4 of 12 people, a third of the pool, so picking without replacement changes the chance of a computer science student after every pick; the trials are not independent and $$p$$ is not constant.
- (b) Yes. The committee is 12 of 500, 2.4% of the pool, so the 10% condition holds and $$X$$ is approximately $$\text{Bin}(12, 0.4)$$.

### Q: A quiz question has 5 options and a student guesses. Passing needs at least half the questions right. Find the probability a guesser passes a 4-question quiz, and say whether a 10-question quiz is easier or harder to pass by guessing, and why.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 17  **Type:** apply  **Id:** 3b662aed
**A:** Key:
1. $$X \sim \text{Bin}(4, 0.2)$$ and passing needs $$P(X \ge 2) = 1 - 0.8^4 - 4(0.2)(0.8)^3$$.
2. $$P(X \ge 2) = 1 - 0.4096 - 0.4096 = 0.1808$$.
3. The 10-question quiz is harder to pass by guessing.
4. With more questions a guesser's score settles closer to its expected 20%, so reaching 50% gets less likely.

On 4 questions, $$X \sim \text{Bin}(4, 0.2)$$ and passing needs $$X \ge 2$$:

$$
\begin{aligned}
P(X \ge 2) &= 1 - P(X = 0) - P(X = 1) \\
&= 1 - 0.8^4 - 4(0.2)(0.8)^3 \\
&= 1 - 0.4096 - 0.4096 \\
&= 0.1808
\end{aligned}
$$

The 10-question quiz is harder to pass, because with more questions a guesser's score settles closer to its expected 20%, so reaching 50% gets less likely ($$P(X \ge 5) = 0.033$$ for $$\text{Bin}(10, 0.2)$$).

### Q: 3% of accounts in a large population are in error, and accounts are audited one at a time. Let $$X$$ be the number audited until the first error. (a) Name the distribution of $$X$$. (b) Find the probability that the 8th account is the first error. (c) Find the probability that the first 40 accounts are all error-free. (d) Find the expected number of audits to the first error and the variance.
**Topic:** 3t–v Geometric distribution (trials until the first success · pmf p(1 − p)^(x − 1) for x = 1, 2, … · mean 1/p is the return period · variance (1 − p)/p² · cdf 1 − (1 − p)^x by the geometric series · P(X > x) = (1 − p)^x, the first x trials fail)  **Lec:** 17  **Type:** apply  **Id:** 70ff26b3
**A:** Parts:
1. (a) $$X \sim \text{Geo}(0.03)$$.
2. (b) $$P(X = 8) = (0.97)^7(0.03) = 0.0242$$.
3. (c) The first 40 all clean is $$X > 40$$, so $$P(X > 40) = (0.97)^{40} = 0.2957$$.
4. (d) $$E(X) = \frac{1}{0.03} = 33.3$$.
5. (d) $$\operatorname{Var}(X) = \frac{0.97}{0.03^2} = 1077.8$$.

(a) $$X \sim \text{Geo}(0.03)$$.

$$
\begin{aligned}
P(X = 8) &= (0.97)^7(0.03) = 0.0242 \\[4pt]
P(X > 40) &= (0.97)^{40} = 0.2957 \\[4pt]
E(X) &= \frac{1}{0.03} = 33.3 \\
\operatorname{Var}(X) &= \frac{0.97}{0.03^2} = 1077.8
\end{aligned}
$$

In (c) the event "the first 40 are clean" is $$X > 40$$, so it is one minus the cdf, not the pmf at 40.

### Q: Derive the Geometric cdf $$F(x) = 1 - (1 - p)^x$$ from the pmf, and name the series result you need.
**Topic:** 3t–v Geometric distribution (trials until the first success · pmf p(1 − p)^(x − 1) for x = 1, 2, … · mean 1/p is the return period · variance (1 − p)/p² · cdf 1 − (1 − p)^x by the geometric series · P(X > x) = (1 − p)^x, the first x trials fail)  **Lec:** 17  **Type:** derive  **Id:** c0f73d2c
**A:** Key:
1. Go through the complement: $$F(x) = 1 - \sum_{k = x + 1}^{\infty} p(1 - p)^{k - 1}$$.
2. Factor out the first term: $$F(x) = 1 - p(1 - p)^x \sum_{j = 0}^{\infty}(1 - p)^j$$.
3. The geometric series $$1 + r + r^2 + \cdots = \frac{1}{1 - r}$$ with $$r = 1 - p$$ gives $$\frac{1}{p}$$.
4. So $$F(x) = 1 - p(1 - p)^x \times \frac{1}{p} = 1 - (1 - p)^x$$.

Work through the complement and factor out the first term, then use the geometric series $$1 + r + r^2 + \cdots = \frac{1}{1 - r}$$ for $$0 < r < 1$$, with $$r = 1 - p$$.

$$
\begin{aligned}
F(x) &= 1 - P(X > x) \\
&= 1 - \sum_{k = x + 1}^{\infty} p(1 - p)^{k - 1} \\
&= 1 - p(1 - p)^x \sum_{j = 0}^{\infty}(1 - p)^j \\
&= 1 - p(1 - p)^x \times \frac{1}{p} \\
&= 1 - (1 - p)^x
\end{aligned}
$$

A shortcut that checks it: $$X > x$$ means the first $$x$$ independent trials all fail, which has probability $$(1 - p)^x$$.

### Q: A river floods in a given year with probability 0.04, independently from year to year. What is the return period of a flood, and what is the probability of no flood in the next 10 years?
**Topic:** 3t–v Geometric distribution (trials until the first success · pmf p(1 − p)^(x − 1) for x = 1, 2, … · mean 1/p is the return period · variance (1 − p)/p² · cdf 1 − (1 − p)^x by the geometric series · P(X > x) = (1 − p)^x, the first x trials fail)  **Lec:** 17  **Type:** apply  **Id:** ef6eb835
**A:** Key:
1. The years until the first flood are $$\text{Geo}(0.04)$$, and the return period is the expected wait $$\frac{1}{0.04}$$.
2. The return period is 25 years.
3. No flood in 10 years is $$P(X > 10) = (0.96)^{10} = 0.665$$.

The years until the first flood are $$\text{Geo}(0.04)$$. The return period is the expected wait, $$\frac{1}{0.04} = 25$$ years. No flood in 10 years means the first flood comes after year 10:

$$
P(X > 10) = (0.96)^{10} = 0.665
$$

## Lec 18 — Ch 6: the Poisson distribution, the Poisson process and the Poisson approximation (prepared 2026-10-23 from the after-class deck; numbers changed)

### Q: Show that $$f(x) = \frac{\lambda^x e^{-\lambda}}{x!}$$ for $$x = 0, 1, 2, \ldots$$ is a valid pmf, and state the mean and variance of $$X \sim \text{Poisson}(\lambda)$$.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** derive  **Id:** 0dcbfc18
**A:** Key:
1. The terms sum to 1 by the exponential series: $$e^{-\lambda}\sum_{x = 0}^{\infty}\frac{\lambda^x}{x!} = e^{-\lambda}e^{\lambda} = 1$$.
2. Every term is positive because $$\lambda > 0$$.
3. The mean and the variance are both $$\lambda$$.

Every term is positive because $$\lambda > 0$$. The terms add to 1 by the series $$e^{k} = \sum_{x = 0}^{\infty} \frac{k^x}{x!}$$:

$$
\begin{aligned}
\sum_{x = 0}^{\infty} \frac{\lambda^x e^{-\lambda}}{x!} &= e^{-\lambda}\sum_{x = 0}^{\infty}\frac{\lambda^x}{x!} \\
&= e^{-\lambda}e^{\lambda} = 1
\end{aligned}
$$

The mean and the variance are both $$\lambda$$.

### Q: Calls reach a help desk at 2 per minute during a busy period, and the Poisson process assumptions hold. Find the probability of more than 2 calls in a 3-minute interval.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** apply  **Id:** c659765d
**A:** Key:
1. The rate scales with the interval: $$X_3 \sim \text{Poisson}(2 \times 3 = 6)$$.
2. $$P(X_3 > 2) = 1 - e^{-6}\left(1 + 6 + \frac{6^2}{2}\right) = 1 - 25e^{-6}$$.
3. $$P(X_3 > 2) = 0.938$$.

The rate scales with the interval, so $$X_3 \sim \text{Poisson}(2 \times 3 = 6)$$.

$$
\begin{aligned}
P(X_3 > 2) &= 1 - P(X_3 \le 2) \\
&= 1 - e^{-6}\left(1 + 6 + \frac{6^2}{2}\right) \\
&= 1 - 25e^{-6} \\
&= 0.938
\end{aligned}
$$

The usual miss is keeping $$\lambda = 2$$ for a 3-minute interval.

### Q: Name the four properties of a Poisson process.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** recall  **Id:** 62429c57
**A:** Parts:
1. Counts on non-overlapping intervals are independent.
2. The expected count in an interval is proportional to its length.
3. Every interval of a given length has the same chance of an event.
4. Two events cannot happen at once.

The four properties:
- Counts on intervals that do not overlap are independent.
- The expected count in an interval is proportional to its length, $$\lambda$$ per unit.
- The chance of an event in an interval of a given length is the same for every interval.
- Two events cannot happen at the same instant.

### Q: Say which property of a Poisson process fails in each case: (a) buses that arrive in bunches of three at once; (b) shoppers per hour at a mall, counted across the whole day.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** critique  **Id:** 1dcea67d
**A:** Parts:
1. (a) breaks the property that two events cannot happen at once.
2. (b) breaks the constant-rate property, that every interval of a given length has the same chance of an event.

(a) breaks the last of the four properties, because three arrivals happen together. (b) breaks the constant-rate property, because the mall is busier at lunch than at 9 am.

### Q: Calls reach a help desk at 2 per minute. Let $$T$$ be the time from one call to the next. Name the distribution of $$T$$, find its mean, and find the probability that more than a minute passes with no call. Check the last answer through the Poisson count.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** apply  **Id:** 41cb6c04
**A:** Key:
1. $$T \sim \text{Exp}(2)$$.
2. The mean of $$T$$ is $$\frac{1}{2}$$ minute.
3. $$P(T > 1) = 1 - F(1) = e^{-2 \times 1} = 0.135$$.
4. Check: $$P(X_1 = 0) = e^{-2} = 0.135$$ for $$X_1 \sim \text{Poisson}(2)$$, the same number.

$$T \sim \text{Exp}(2)$$, with mean $$\frac{1}{2}$$ minute.

$$
\begin{aligned}
P(T > 1) &= 1 - F(1) \\
&= e^{-2 \times 1} = 0.135
\end{aligned}
$$

Check: no call in one minute is $$P(X_1 = 0)$$ with $$X_1 \sim \text{Poisson}(2)$$, which is $$e^{-2} = 0.135$$, the same number.

### Q: For each Binomial, say whether the Poisson approximation may be used and, if so, with what $$\lambda$$: (a) $$\text{Bin}(30, 0.3)$$; (b) $$\text{Bin}(200, 0.01)$$; (c) $$\text{Bin}(15, 0.02)$$.
**Topic:** 3bb Poisson approximation to the Binomial (n ≥ 20 and np < 5 · λ = np · check both conditions first · exact Binomial against the approximation)  **Lec:** 18  **Type:** apply  **Id:** d6d4aee8
**A:** Parts:
1. (a) No: $$np = 9$$ is not below 5.
2. (b) Yes: $$n = 200$$ and $$np = 2$$, so $$\text{Poisson}(2)$$.
3. (c) No: $$n = 15$$ is below 20.

The rule needs $$n \ge 20$$ and $$np < 5$$.
- (a) No: $$n = 30$$ is large enough but $$np = 9$$ is not below 5.
- (b) Yes: $$n = 200$$ and $$np = 2$$, so $$\text{Poisson}(2)$$.
- (c) No: $$np = 0.3$$ is small but $$n = 15$$ is below 20.

### Q: 1.5% of chips from a line are faulty. In a sample of 100, use the Poisson approximation to find the probability of exactly 2 faulty chips and of at least one, after checking the conditions.
**Topic:** 3bb Poisson approximation to the Binomial (n ≥ 20 and np < 5 · λ = np · check both conditions first · exact Binomial against the approximation)  **Lec:** 18  **Type:** apply  **Id:** 1a1b2517
**A:** Key:
1. $$n = 100 \ge 20$$ and $$np = 1.5 < 5$$, so $$X$$ is approximately $$\text{Poisson}(1.5)$$.
2. $$P(X = 2) \approx \frac{1.5^2 e^{-1.5}}{2!} = 0.251$$.
3. $$P(X \ge 1) \approx 1 - e^{-1.5} = 0.777$$.

$$n = 100 \ge 20$$ and $$np = 1.5 < 5$$, so $$X$$ is approximately $$\text{Poisson}(1.5)$$.

$$
\begin{aligned}
P(X = 2) &\approx \frac{1.5^2 e^{-1.5}}{2!} = 0.251 \\
P(X \ge 1) &\approx 1 - e^{-1.5} = 0.777
\end{aligned}
$$

### Q: A count is described as "the number of defectives in a sample of 80 parts" in one problem and "the number of defects per metre of cable" in another. Which distribution fits each, and what single fact about the setup tells you?
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** apply  **Id:** bce3e313
**A:** Parts:
1. The sample of 80 is Binomial.
2. The cable is Poisson.
3. The deciding fact is whether there is a fixed $$n$$.

The sample of 80 is Binomial, because there is a fixed number of trials $$n = 80$$ and each part is a success or not, so the count cannot pass 80. The cable is Poisson, because defects fall at a rate along a continuous length with no fixed number of trials, so the count has no upper limit. The fact that decides it is whether there is a fixed $$n$$.


## Lec 19 — Ch 6: Activity 6, the Poisson count and the exponential wait (prepared 2026-10-28 from the deck and the Activity 6 solutions; numbers changed)

### Q: The times between earthquakes in a region are modelled as exponential with an estimated rate of 0.18 per year. Find the probability that the next recurrence interval is shorter than 8 months.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** 15c153e5
**A:** Key:
1. Convert to the rate's unit, $$t = \frac{8}{12} = 0.667$$ years, so $$P(T < 0.667) = 1 - e^{-0.18 \times 0.667}$$.
2. $$P(T < 0.667) = 1 - e^{-0.12} = 0.1131$$.

The rate is per year, so 8 months is $$t = \frac{8}{12} = 0.667$$ years. With $$T \sim \text{Exp}(0.18)$$:

$$
\begin{aligned}
P(T < 0.667) &= 1 - e^{-0.18 \times 0.667} \\
&= 1 - e^{-0.12} \\
&= 0.1131
\end{aligned}
$$

Using $$t = 8$$ gives $$1 - e^{-1.44} = 0.763$$, which is the probability of an interval shorter than 8 years.

### Q: A histogram of observed recurrence intervals, in years, has these bars past 4 years. Bar 4 to 6: density 0.09. Bar 6 to 8: density 0.06. Bar 8 to 12: density 0.025. Bar 12 to 20: density 0.0075. What proportion of the observed intervals exceed 4 years? Compare it with the exponential model's value at rate 0.18 per year, and say why the two need not match.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** 8aa596a2
**A:** Key:
1. A bar's proportion is its density times its width.
2. The bars give $$0.18 + 0.12 + 0.10 + 0.06 = 0.46$$.
3. The model gives $$P(T > 4) = e^{-0.18 \times 4} = e^{-0.72} = 0.487$$.
4. They need not match because the histogram is a sample and the rate is estimated from that same sample.

A bar's proportion is its density times its width.

$$
\begin{aligned}
0.09 \times 2 &= 0.18 \\
0.06 \times 2 &= 0.12 \\
0.025 \times 4 &= 0.10 \\
0.0075 \times 8 &= 0.06 \\
\text{total} &= 0.46
\end{aligned}
$$

The model gives $$P(T > 4) = e^{-0.18 \times 4} = e^{-0.72} = 0.487$$. The histogram is a sample and the rate is estimated from that same sample, so the observed 0.46 sits near the model's 0.487 but not on it.

### Q: Events follow a Poisson process at rate $$\lambda$$ per hour, and $$T$$ is the wait until the first event. Derive the cdf and the pdf of $$T$$ from the Poisson count, and state $$P(T > t)$$ in both languages.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** derive  **Id:** 75a5b7d1
**A:** Key:
1. $$T > t$$ exactly when the count $$X_t$$ in $$(0, t]$$ is zero, with $$X_t \sim \text{Poisson}(\lambda t)$$.
2. $$P(T > t) = P(X_t = 0) = e^{-\lambda t}$$, so no events in $$t$$ hours and the first event after $$t$$ hours are one event.
3. $$F(t) = 1 - e^{-\lambda t}$$.
4. $$f(t) = \lambda e^{-\lambda t}$$ for $$t \ge 0$$, so $$T \sim \text{Exp}(\lambda)$$.

The wait exceeds $$t$$ exactly when the count $$X_t$$ in $$(0, t]$$ is zero, and $$X_t \sim \text{Poisson}(\lambda t)$$.

$$
\begin{aligned}
P(T > t) &= P(X_t = 0) \\
&= \frac{e^{-\lambda t}(\lambda t)^0}{0!} = e^{-\lambda t} \\
F(t) &= 1 - P(T > t) = 1 - e^{-\lambda t} \\
f(t) &= \frac{d}{dt} F(t) = \lambda e^{-\lambda t}, \quad t \ge 0
\end{aligned}
$$

So $$T \sim \text{Exp}(\lambda)$$, and "no events in $$t$$ hours" and "the first event is after $$t$$ hours" are one event with probability $$e^{-\lambda t}$$.

### Q: Earthquakes strong enough to be felt hit a region at 0.3 per year as a Poisson process. Find the probability of no felt earthquake in the next 6 years, once through the Poisson count and once through the waiting time, and check the two agree.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** 1d93bb7e
**A:** Parts:
1. Count: $$X \sim \text{Poisson}(0.3 \times 6 = 1.8)$$, so $$P(X = 0) = e^{-1.8}$$.
2. Wait: $$T \sim \text{Exp}(0.3)$$, so $$P(T > 6) = e^{-0.3 \times 6} = e^{-1.8}$$.
3. Both equal 0.1653.

Count: $$X \sim \text{Poisson}(0.3 \times 6 = 1.8)$$, so $$P(X = 0) = e^{-1.8} = 0.1653$$.

Wait: $$T \sim \text{Exp}(0.3)$$, so $$P(T > 6) = e^{-0.3 \times 6} = e^{-1.8} = 0.1653$$.

They agree because "no earthquakes in 6 years" and "the first earthquake comes after year 6" are the same event.

### Q: Felt earthquakes hit at 0.3 per year as a Poisson process, and one has just happened. Write the event "the 6th earthquake from now comes more than 20 years from now" as a statement about a Poisson count, name that count's distribution, and write the probability as a sum. Then write the complement event the same way. Give the value for checking only.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** 5e8c9df9
**A:** Key:
1. The 6th earthquake is more than 20 years away exactly when at most 5 fall in the next 20 years: $$P(W_6 > 20) = P(Y \le 5)$$.
2. $$Y \sim \text{Poisson}(0.3 \times 20 = 6)$$.
3. $$P(Y \le 5) = \sum_{y = 0}^{5} \frac{e^{-6} \times 6^y}{y!} = 0.4457$$.
4. The complement is $$P(Y \ge 6) = 1 - 0.4457 = 0.5543$$.

The 6th earthquake is more than 20 years away exactly when at most 5 earthquakes fall in the next 20 years. Let $$Y$$ be the count in 20 years, $$Y \sim \text{Poisson}(0.3 \times 20 = 6)$$.

$$
\begin{aligned}
P(W_6 > 20) &= P(Y \le 5) \\
&= \sum_{y = 0}^{5} \frac{e^{-6} \times 6^y}{y!} \\
&= 0.4457
\end{aligned}
$$

The complement, "the 6th earthquake comes within 20 years", is $$P(Y \ge 6) = 1 - 0.4457 = 0.5543$$. The one just past is not counted, because the clock starts after it.

### Q: Recurrence intervals are exponential with an annual rate of 0.2403. A classmate writes two lines: "$$P(T < 10 \text{ months}) = 1 - e^{-0.2403 \times 10} = 0.9096$$" and "$$P(T > 5) = 1 - e^{-0.2403 \times 5} = 0.699$$". Find the error in each and give the correct values.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** critique  **Id:** 68cac7a4
**A:** Parts:
1. The first line puts 10 into a per-year rate, giving an interval under 10 years; 10 months is $$\frac{10}{12}$$ years.
2. $$P\left(T < \frac{10}{12}\right) = 1 - e^{-0.2403 \times 0.833} = 0.1815$$.
3. The second line uses the cdf for an upper tail; longer than 5 is one minus the cdf.
4. $$P(T > 5) = e^{-0.2403 \times 5} = 0.301$$.

The first line uses 10 with a rate that is per year, so it is the probability of an interval under 10 years. Ten months is $$\frac{10}{12}$$ years:

$$
P\left(T < \frac{10}{12}\right) = 1 - e^{-0.2403 \times 0.833} = 0.1815
$$

The second line uses the cdf for an upper tail. "Longer than 5" is one minus the cdf:

$$
P(T > 5) = e^{-0.2403 \times 5} = 0.301
$$

### Q: Felt earthquakes hit at 0.3 per year as a Poisson process. Three years have passed with none. Find the probability that the next 2 years also have none, using the definition of conditional probability, and compare it with the unconditional probability of a quiet 2-year stretch.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** e01e3063
**A:** Key:
1. None in the next 2 given none in the first 3 is $$P(T > 5 \mid T > 3) = \frac{P(T > 5)}{P(T > 3)}$$.
2. $$\frac{e^{-1.5}}{e^{-0.9}} = e^{-0.6} = 0.5488$$.
3. The unconditional $$P(T > 2) = e^{-0.6}$$ is the same number: the three quiet years do not change the chance.

Let $$T$$ be the wait from the start. "None in the next 2 years, given none in the first 3" is $$T > 5$$ given $$T > 3$$.

$$
\begin{aligned}
P(T > 5 \mid T > 3) &= \frac{P(T > 5)}{P(T > 3)} \\
&= \frac{e^{-1.5}}{e^{-0.9}} = e^{-0.6} \\
&= 0.5488
\end{aligned}
$$

The unconditional $$P(T > 2) = e^{-0.6}$$ is the same number: the three quiet years do not change the chance of the next two. Equivalently, counts on the two non-overlapping intervals are independent, so the first three years tell you nothing about the next two.

### Q: Customers reach a counter as a Poisson process, and the time between arrivals averages 2.5 minutes. (a) Give the rate per minute and the distribution of the time between arrivals. (b) Find the probability that the next customer arrives within 1 minute. (c) Find the expected number of arrivals in 10 minutes and the probability of exactly 4 in 10 minutes.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** 3c08dbb6
**A:** Parts:
1. (a) The mean wait is $$\frac{1}{\lambda} = 2.5$$, so $$\lambda = 0.4$$ per minute.
2. (a) The time between arrivals is $$T \sim \text{Exp}(0.4)$$.
3. (b) $$P(T \le 1) = 1 - e^{-0.4} = 0.3297$$.
4. (c) The count in 10 minutes is $$X \sim \text{Poisson}(0.4 \times 10 = 4)$$, so $$E(X) = 4$$.
5. (c) $$P(X = 4) = \frac{e^{-4} \times 4^4}{4!} = 0.1954$$.

(a) The mean wait is $$\frac{1}{\lambda} = 2.5$$, so $$\lambda = 0.4$$ per minute and $$T \sim \text{Exp}(0.4)$$.

(b)

$$
P(T \le 1) = 1 - e^{-0.4} = 0.3297
$$

(c) The count in 10 minutes is $$X \sim \text{Poisson}(0.4 \times 10 = 4)$$, so $$E(X) = 4$$ and

$$
P(X = 4) = \frac{e^{-4} \times 4^4}{4!} = 0.1954
$$

The miss to avoid is using 2.5 as the rate, which gives $$1 - e^{-2.5}$$ in (b).

### Q: Which distribution fits each count, with what parameters, and what single fact about the setup decides it? Tiles in a box of 40 are cracked with probability 0.03, independently. (a) The number of cracked tiles in one box. (b) The number of boxes opened until the first box that has at least one cracked tile. (c) Potholes occur along a highway at 1.5 per km; the number of potholes in a 2 km stretch. (d) The distance driven from a pothole to the next one. (e) The morning wait for a bus is exponential with mean 8 minutes; the number of the next 5 mornings on which the wait exceeds 10 minutes.
**Topic:** 3cc Which distribution fits (a fixed n and a count of successes is Binomial · trials until the first success is Geometric · events at a rate in an interval or region is Poisson · the wait for the next event is exponential · a per-trial probability from one model feeds a Binomial count · the 10% condition and the n ≥ 20, np < 5 check decide the shortcuts)  **Lec:** 19  **Type:** apply  **Id:** 2f2e3d55
**A:** Parts:
1. (a) $$\text{Bin}(40, 0.03)$$: a fixed number of trials and a count of successes.
2. (b) $$\text{Geo}(p)$$ with $$p = 1 - 0.97^{40} = 0.704$$: boxes until the first box with a cracked tile.
3. (c) $$\text{Poisson}(1.5 \times 2 = 3)$$: events at a rate over a region with no fixed number of trials.
4. (d) $$\text{Exp}(1.5)$$ per km: the gap until the next event of a Poisson process.
5. (e) $$\text{Bin}(5, p)$$ with $$p = P(T > 10) = e^{-10/8} = 0.2865$$: five fixed trials.

- (a) $$\text{Bin}(40, 0.03)$$: a fixed number of trials and a count of successes.
- (b) $$\text{Geo}(p)$$ with $$p = 1 - 0.97^{40} = 0.704$$: trials until the first success, where one trial is one box and its success probability comes from (a).
- (c) $$\text{Poisson}(1.5 \times 2 = 3)$$: events at a rate over a region with no fixed number of trials.
- (d) $$\text{Exp}(1.5)$$ per km: the gap until the next event of a Poisson process, with distance in the role of time.
- (e) $$\text{Bin}(5, p)$$ with $$p = P(T > 10) = e^{-10/8} = 0.2865$$: five fixed trials, each a success when its exponential wait passes the cutoff.

### Q: Three counts: (a) the number of sixes in 10 rolls of a fair die, (b) the number of rolls until the first six, (c) the number of typos on a page when typos fall at 0.8 per page. Name each distribution and give its mean and variance. Which count has no upper limit, and which has a mean equal to its variance?
**Topic:** 3cc Which distribution fits (a fixed n and a count of successes is Binomial · trials until the first success is Geometric · events at a rate in an interval or region is Poisson · the wait for the next event is exponential · a per-trial probability from one model feeds a Binomial count · the 10% condition and the n ≥ 20, np < 5 check decide the shortcuts)  **Lec:** 19  **Type:** apply  **Id:** de1f583b
**A:** Parts:
1. (a) $$\text{Bin}(10, \frac{1}{6})$$: mean $$\frac{10}{6} = 1.667$$, variance $$10 \times \frac{1}{6} \times \frac{5}{6} = 1.389$$.
2. (b) $$\text{Geo}(\frac{1}{6})$$: mean 6, variance $$\frac{5/6}{(1/6)^2} = 30$$.
3. (c) $$\text{Poisson}(0.8)$$: mean 0.8, variance 0.8.
4. The Geometric and the Poisson have no upper limit; the Binomial stops at 10.
5. Only the Poisson has its mean equal to its variance.

- (a) $$\text{Bin}(10, \frac{1}{6})$$: mean $$\frac{10}{6} = 1.667$$, variance $$10 \times \frac{1}{6} \times \frac{5}{6} = 1.389$$.
- (b) $$\text{Geo}(\frac{1}{6})$$: mean $$6$$, variance $$\frac{5/6}{(1/6)^2} = 30$$.
- (c) $$\text{Poisson}(0.8)$$: mean 0.8, variance 0.8.

The Geometric and the Poisson have no upper limit; the Binomial stops at 10. Only the Poisson has mean equal to variance.

### Q: A classmate models the number of customers arriving at a shop in an hour as $$\text{Bin}(60, p)$$, with $$p$$ the chance that a customer arrives in any given minute. What does this model get wrong about arrivals, which model fits better, and when do the two models agree?
**Topic:** 3cc Which distribution fits (a fixed n and a count of successes is Binomial · trials until the first success is Geometric · events at a rate in an interval or region is Poisson · the wait for the next event is exponential · a per-trial probability from one model feeds a Binomial count · the 10% condition and the n ≥ 20, np < 5 check decide the shortcuts)  **Lec:** 19  **Type:** critique  **Id:** 9c2e0dbb
**A:** Key:
1. The Binomial caps the count at 60 and allows at most one arrival per minute, but two customers can arrive in the same minute.
2. A Poisson process fits better: the hourly count is $$\text{Poisson}(\lambda)$$ with $$\lambda$$ the hourly rate.
3. They agree when $$n$$ is large and $$p$$ small: $$\text{Bin}(60, p)$$ is close to $$\text{Poisson}(60p)$$ when $$60p < 5$$.

The Binomial caps the count at 60 and allows at most one arrival per minute, but two customers can arrive in the same minute and there is no fixed number of trials. Arrivals at a constant rate with independent non-overlapping intervals are a Poisson process, so the hourly count is $$\text{Poisson}(\lambda)$$ with $$\lambda$$ the hourly rate. The two agree when $$n$$ is large and $$p$$ small, which is the Poisson approximation to the Binomial run in reverse: $$\text{Bin}(60, p)$$ is close to $$\text{Poisson}(60p)$$ when $$60p < 5$$.

### Q: A machine's parts fail as a Poisson process at 0.02 per hour. For each question name the model and write the probability: (a) at least one failure in an 8-hour shift; (b) the first failure is more than 100 hours away; (c) the number of the next 5 shifts with no failure, and the probability that all 5 are failure-free.
**Topic:** 3cc Which distribution fits (a fixed n and a count of successes is Binomial · trials until the first success is Geometric · events at a rate in an interval or region is Poisson · the wait for the next event is exponential · a per-trial probability from one model feeds a Binomial count · the 10% condition and the n ≥ 20, np < 5 check decide the shortcuts)  **Lec:** 19  **Type:** apply  **Id:** 03f26f1a
**A:** Parts:
1. (a) $$X \sim \text{Poisson}(0.02 \times 8 = 0.16)$$, so $$P(X \ge 1) = 1 - e^{-0.16} = 0.1479$$.
2. (b) $$T \sim \text{Exp}(0.02)$$, so $$P(T > 100) = e^{-0.02 \times 100} = e^{-2} = 0.1353$$.
3. (c) A shift is failure-free with probability $$e^{-0.16} = 0.8521$$, so the count is $$Y \sim \text{Bin}(5, 0.8521)$$.
4. (c) $$P(Y = 5) = 0.8521^5 = 0.4493$$.

(a) The count in 8 hours is $$X \sim \text{Poisson}(0.02 \times 8 = 0.16)$$:

$$
P(X \ge 1) = 1 - e^{-0.16} = 0.1479
$$

(b) The wait is $$T \sim \text{Exp}(0.02)$$:

$$
P(T > 100) = e^{-0.02 \times 100} = e^{-2} = 0.1353
$$

(c) A shift is failure-free with probability $$e^{-0.16} = 0.8521$$, so the number of failure-free shifts is $$Y \sim \text{Bin}(5, 0.8521)$$ and

$$
P(Y = 5) = 0.8521^5 = 0.4493
$$

which is also $$e^{-0.16 \times 5} = e^{-0.8}$$, no failure in 40 hours.

## Lec 20 — Midterm exam review: the four iClicker questions and how answers are marked (prepared 2026-11-01 from the deck and the recording; numbers changed)

### Q: Nine delivery times, in minutes, are 12, 14, 15, 15, 16, 17, 18, 19, 20. The 20 is mistyped as 200. Which of the mean, median, range, standard deviation, $$Q_1$$, $$Q_3$$ and IQR change, and why?
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** 20  **Type:** apply  **Id:** aca5b342
**A:** Key:
1. The mean, the range and the standard deviation change; the median, $$Q_1$$, $$Q_3$$ and the IQR do not.
2. The mean and the standard deviation use every value, and the range uses the two extremes, so one bad value moves them.
3. With $$n = 9$$, the median is the 5th sorted value, $$Q_1$$ averages the 2nd and 3rd and $$Q_3$$ averages the 7th and 8th, so none of them touches the largest value.

This was the lecture 20 iClicker, where the answer was the IQR. The mean goes from 16.22 to 36.22 and the range from 8 to 188. By the $$np + 0.5$$ rule, $$9 \times 0.25 + 0.5 = 2.75$$, so $$Q_1 = \frac{14 + 15}{2} = 14.5$$, and $$9 \times 0.75 + 0.5 = 7.25$$, so $$Q_3 = \frac{18 + 19}{2} = 18.5$$. Both stay put, so the IQR stays 4, and the median stays 16. The standard deviation jumps from 2.54 to 61.45. A summary built from every value or from the extremes is sensitive to outliers; one built from the middle half is not.

### Q: $$P(A) = 0.3$$ and $$P(B) = 0.6$$. Which statement is true? (a) If $$A$$ and $$B$$ are disjoint, $$P(A \cup B) = 0.72$$. (b) If $$A$$ and $$B$$ are independent, $$P(A \cup B) = 0.90$$. (c) If $$A$$ and $$B$$ are independent, $$P(A \cup B) = 0.72$$. (d) If $$A$$ and $$B$$ are disjoint, $$P(A \cup B) = 0.18$$.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 20  **Type:** apply  **Id:** 09fff8f2
**A:** Key:
1. (c): independent events multiply for the intersection, so $$P(A \cap B) = 0.18$$ and $$P(A \cup B) = 0.3 + 0.6 - 0.18 = 0.72$$.

The general addition rule holds for any two events; the condition only decides the intersection. Disjoint events have $$P(A \cap B) = 0$$, so their union is 0.90, which rules out (a) and (d), and (b) uses the disjoint value for independent events.

$$
\begin{aligned}
P(A \cap B) &= 0.3 \times 0.6 = 0.18 \\
P(A \cup B) &= 0.3 + 0.6 - 0.18 \\
&= 0.72
\end{aligned}
$$

In the lecture 20 iClicker only 68% got the matching question right: most wrong answers took the disjoint sum and missed that the option paired it with independence. Read which condition each option names before you compute.

### Q: $$\operatorname{Var}(W) = 2$$, $$\operatorname{Var}(X) = 5$$, $$\operatorname{Var}(Y) = 1$$ and $$\operatorname{Cov}(X, Y) = 1.5$$. $$W$$ is independent of $$X$$ and of $$Y$$. Find $$\operatorname{Var}(T)$$ for $$T = 3W + 2X - 4Y$$: (a) 51 (b) 54 (c) 78 (d) 30.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 20  **Type:** apply  **Id:** 8edfe8cb
**A:** Key:
1. $$W$$ is independent of $$X$$ and $$Y$$, so $$\operatorname{Cov}(W, X) = \operatorname{Cov}(W, Y) = 0$$ and only the $$X, Y$$ covariance term stays.
2. The variances enter with squared coefficients: $$9(2) + 4(5) + 16(1) = 54$$.
3. The covariance term is $$2(2)(-4)(1.5) = -24$$, so $$\operatorname{Var}(T) = 30$$, answer (d).

$$
\begin{aligned}
\operatorname{Var}(T) &= 3^2(2) + 2^2(5) + (-4)^2(1) \\
&\quad + 2(2)(-4)(1.5) \\
&= 18 + 20 + 16 - 24 \\
&= 30
\end{aligned}
$$

Each wrong option is one slip: (b) 54 ignores the covariance, (c) 78 drops the minus sign on $$Y$$'s coefficient in the covariance term, and (a) 51 leaves the coefficients out of it, $$54 - 2(1.5)$$. In the lecture 20 iClicker this kind of question was answered correctly by only 50%.

### Q: The standard Normal table runs from about $$z = -3.49$$ to $$z = 3.49$$. Give (a) $$P(Z > 4.6)$$, (b) $$P(Z < 6.2)$$ and (c) $$P(-5.1 < Z < 0)$$, and say why no table entry is needed.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x − μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 20  **Type:** apply  **Id:** b87e236a
**A:** Parts:
1. (a) $$P(Z > 4.6) \approx 0$$.
2. (b) $$P(Z < 6.2) \approx 1$$.
3. (c) $$P(-5.1 < Z < 0) \approx 0.5 - 0 = 0.5$$.
4. At the table's ends the left areas are already 0.0002 and 0.9998, so beyond them the probabilities are taken as 0 or 1.

Almost all the area lies within 3 standard deviations of the mean, 99.7% by the empirical rule, which is why the table stops near 3.49. For (c), $$P(Z < 0) = 0.5$$ by symmetry and $$P(Z < -5.1) \approx 0$$. This was the lecture 20 iClicker ($$P(Z > 5)$$, about 0), and the instructor called it an easy mark.

### Q: Bottle fills are Normal with mean 500 mL and standard deviation 8 mL, independently from bottle to bottle. A question asks for the distribution of the mean fill of 16 bottles, and a student writes "$$\bar{X}$$ is Normal with mean 500". What does that earn, and what is the full-marks answer?
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 20  **Type:** critique  **Id:** d2ae7f23
**A:** Key:
1. Part marks only: the random variable is not defined in words and the variance is missing.
2. Define it: $$\bar{X}$$ is the mean fill, in mL, of the 16 bottles.
3. $$\bar{X} \sim N(500, 4)$$, because the variance is $$\frac{\sigma^2}{n} = \frac{64}{16} = 4$$, a standard deviation of 2 mL.
4. $$\bar{X}$$ is Normal because it is a linear combination of independent Normals.

In lecture 20 the instructor said that naming a Normal distribution without its mean and variance earns only part marks, and that the random variable must be defined from the question's wording, because the question will not define it for you.

$$
\begin{aligned}
\bar{X} &\sim N\left(\mu, \frac{\sigma^2}{n}\right) \\
&= N\left(500, \frac{8^2}{16}\right) \\
&= N(500, 4)
\end{aligned}
$$

### Q: The wait for a shuttle is uniform between 5 and 15 minutes. Write the working that earns full marks for the mean and the standard deviation of the wait.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 20  **Type:** apply  **Id:** 0bd3113d
**A:** Key:
1. Define the variable and its distribution first: $$X$$ is the wait in minutes, $$X \sim U(5, 15)$$.
2. $$E(X) = \frac{a + b}{2} = \frac{5 + 15}{2} = 10$$ minutes.
3. $$\operatorname{Var}(X) = \frac{(b - a)^2}{12} = \frac{100}{12} = 8.33$$, so $$\operatorname{SD}(X) = 2.89$$ minutes.

In lecture 20 the instructor named the common mistake: copying numbers from the cheat sheet into a formula without saying what the random variable is or which distribution it has. State $$X$$, the distribution and its parameters, write the general formula, then substitute.

$$
\begin{aligned}
E(X) &= \frac{5 + 15}{2} = 10 \\
\operatorname{Var}(X) &= \frac{(15 - 5)^2}{12} \\
&= 8.33 \\
\operatorname{SD}(X) &= \sqrt{8.33} = 2.89
\end{aligned}
$$

### Q: For which of these may you answer with a tree diagram, and what must the tree still show for full marks? Then answer (c).
- (a) A part comes from one of three machines with known shares and defect rates; find $$P(\text{machine 2} \mid \text{defective})$$.
- (b) A die is rolled twice; find $$P(\text{first roll is 6} \mid \text{sum at least 10})$$.
- (c) A fair coin is flipped three times; find $$P(\text{first flip heads} \mid \text{exactly two heads})$$.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 20  **Type:** apply  **Id:** 241578ae
**A:** Parts:
1. (a) and (c) suit a tree, and (b), with 36 outcomes, does not.
2. A tree still needs each event defined in words with a letter, a probability on every branch, and the conditional probability formula written before the numbers.
3. (c) $$P(H_1 \mid \text{two heads}) = \frac{2}{8} \div \frac{3}{8} = \frac{2}{3}$$.

In lecture 20 the instructor said a tree diagram can replace Bayes' theorem, as long as the events are defined and the formula is written, and that it suits only a small number of outcomes: three coin flips yes, two dice rolls no. For (c), two heads in three flips is HHT, HTH or THH, each with probability $$\frac{1}{8}$$, and the first flip is heads in two of them.

$$
\begin{aligned}
P(H_1 \mid \text{two heads}) &= \frac{P(\text{HHT}, \text{HTH})}{P(\text{HHT}, \text{HTH}, \text{THH})} \\
&= \frac{2}{8} \div \frac{3}{8} = \frac{2}{3}
\end{aligned}
$$

For (b), the table gives 6 outcomes with a sum of at least 10, three of them with a first roll of 6, so the answer is $$\frac{3}{6} = \frac{1}{2}$$.

### Q: True or false, and justify each. (a) A Venn diagram shows that $$A$$ and $$B$$ are independent. (b) Disjoint events show on a Venn diagram as regions that do not overlap. (c) If $$P(A \mid B) = P(A)$$, then $$P(A \cap B) = P(A)\,P(B)$$ and $$P(B \mid A) = P(B)$$. (d) $$P(A) = 0.5$$, $$P(B) = 0.4$$ and $$P(A \cap B) = 0.2$$, so $$A$$ and $$B$$ are independent.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 20  **Type:** critique  **Id:** 8803fa27
**A:** Parts:
1. (a) False: a Venn diagram shows which outcomes the events share, not whether $$P(A \cap B) = P(A)\,P(B)$$, so independence is checked with an equation.
2. (b) True: disjoint events share no outcome, so their regions do not overlap.
3. (c) True: the three tests are equivalent, so if one holds the other two hold.
4. (d) True: $$0.5 \times 0.4 = 0.2 = P(A \cap B)$$.

The instructor made point (a) in lecture 20: disjointness can be drawn, independence cannot. The three equivalent tests are $$P(A \cap B) = P(A)\,P(B)$$, $$P(A \mid B) = P(A)$$ and $$P(B \mid A) = P(B)$$.

## WeBWorK 6 — Ch 6 and Ch 7 (opened by Oct 30, due Thu Nov 12; banked 2026-10-30, numbers changed)

### Q: WeBWorK-style. Bulb lifetimes are exponential with mean 0.8 years. A tester records each bulb as a success when it lasts more than 1.2 years. Find (a) the probability that the first success is the 4th bulb, (b) the probability that the second success is the 7th bulb given that the first was the 2nd, and (c) the probability that the first success falls on an odd-numbered bulb.
**Topic:** 3t–v Geometric distribution (trials until the first success · pmf p(1 − p)^(x − 1) for x = 1, 2, … · mean 1/p is the return period · variance (1 − p)/p² · cdf 1 − (1 − p)^x by the geometric series · P(X > x) = (1 − p)^x, the first x trials fail)  **Lec:** WW6  **Type:** apply  **Id:** d36d9db4
**A:** Key:
1. The bulb count to a success is Geometric with $$p = P(Y > 1.2) = e^{-1.2/0.8}$$.
2. $$p = e^{-1.5} = 0.2231$$.
3. (a) $$P(N = 4) = p(1 - p)^3 = 0.2231 \times 0.7769^3 = 0.105$$.
4. (b) By independence the wait restarts after bulb 2, so the answer is $$p(1 - p)^4 = 0.081$$.
5. (c) Summing the odd terms gives $$\frac{p}{1 - (1 - p)^2} = \frac{1}{2 - p} = 0.56$$.

The per-bulb success probability comes from the exponential upper tail, and the count of bulbs to a success is Geometric with that $$p$$.

$$
\begin{aligned}
p &= P(Y > 1.2) \\
&= e^{-1.2 / 0.8} \\
&= e^{-1.5} = 0.2231
\end{aligned}
$$

(a) Three failures, then a success.

$$
\begin{aligned}
P(N = 4) &= p(1 - p)^3 \\
&= 0.2231 \times 0.7769^3 \\
&= 0.105
\end{aligned}
$$

(b) The trials are independent, so after the first success at bulb 2 the wait starts over: the second success at bulb 7 is a first success 5 bulbs later, $$p(1 - p)^4 = 0.081$$.

(c) Add the odd terms, a geometric series with ratio $$(1 - p)^2$$.

$$
\begin{aligned}
P(\text{odd}) &= \sum_{k = 0}^{\infty} p(1 - p)^{2k} \\
&= \frac{p}{1 - (1 - p)^2} \\
&= \frac{1}{2 - p} = 0.56
\end{aligned}
$$

### Q: WeBWorK-style. A help centre is built for at most 30 visitors a day. Daily visitors are Normal with mean 18 and variance 25. Find (a) the return period of an overloaded day, to the nearest day, and (b) the probability that the design number is not exceeded before the 8th day.
**Topic:** 3t–v Geometric distribution (trials until the first success · pmf p(1 − p)^(x − 1) for x = 1, 2, … · mean 1/p is the return period · variance (1 − p)/p² · cdf 1 − (1 − p)^x by the geometric series · P(X > x) = (1 − p)^x, the first x trials fail)  **Lec:** WW6  **Type:** apply  **Id:** 6682d4ea
**A:** Key:
1. An overloaded day has $$p = P(X > 30) = P\left(Z > \frac{30 - 18}{5}\right)$$, and the days to the first one are Geometric.
2. $$p = P(Z > 2.4) = 0.0082$$.
3. (a) The return period is $$\frac{1}{p} = 122$$ days.
4. (b) Days 1 to 7 must all be fine: $$P(N > 7) = (1 - p)^7 = 0.9918^7 = 0.944$$.

An overloaded day is a success with probability $$p = P(X > 30)$$; the days until the first one are Geometric, and the return period is its mean $$\frac{1}{p}$$. The variance is 25, so $$\sigma = 5$$.

$$
\begin{aligned}
p &= P\left(Z > \frac{30 - 18}{5}\right) \\
&= P(Z > 2.4) = 0.0082 \\
\frac{1}{p} &= 122 \text{ days}
\end{aligned}
$$

(b) "Not exceeded before the 8th day" means days 1 to 7 are all fine, $$P(N > 7) = (1 - p)^7 = 0.9918^7 = 0.944$$. The trap is using $$\sigma = 25$$, the variance, in the z-score.

## WeBWorK 7 — Ch 6 and Ch 7 (opened Nov 11, due Thu Nov 19; banked 2026-11-12, numbers changed)

### Q: WeBWorK-style. A bus's wait time past its scheduled arrival is Uniform on $$[0, 10]$$ minutes, and you record 64 independent waits. Find the approximate probability that (a) the total of the 64 waits is between 300 and 345 minutes, and (b) the average wait exceeds 5.5 minutes.
**Topic:** 4e CLT for averages and sums  **Lec:** WW7  **Type:** apply  **Id:** 6dccdeda
**A:** Key:
1. One wait has $$\mu = 5$$ and $$\sigma = \frac{10}{\sqrt{12}} = 2.887$$, and the CLT applies because $$n = 64 \ge 20$$.
2. (a) The total is $$T \approx N(320, 64 \times 8.333)$$, standard deviation $$2.887 \times 8 = 23.09$$.
3. (a) $$P(300 < T < 345) = \Phi(1.08) - \Phi(-0.87) = 0.668$$.
4. (b) The average has standard error $$\frac{2.887}{8} = 0.361$$, so $$z = \frac{5.5 - 5}{0.361} = 1.39$$.
5. (b) $$P(\bar{X} > 5.5) = 1 - \Phi(1.39) = 0.083$$.

A Uniform on $$[a, b]$$ has mean $$\frac{a + b}{2}$$ and variance $$\frac{(b - a)^2}{12}$$, so one wait has variance $$\frac{100}{12} = 8.333$$.

$$
\begin{aligned}
SD(T) &= \sigma\sqrt{n} \\
&= 2.887 \times 8 = 23.09 \\
z_1 &= \frac{300 - 320}{23.09} = -0.87 \\
z_2 &= \frac{345 - 320}{23.09} = 1.08
\end{aligned}
$$

The average uses the standard error instead.

$$
\begin{aligned}
SE &= \frac{\sigma}{\sqrt{n}} = 0.361 \\
z &= \frac{5.5 - 5}{0.361} = 1.39 \\
P(\bar{X} > 5.5) &= 0.083
\end{aligned}
$$

The trap is using $$\sigma\sqrt{n}$$ for the average or $$\frac{\sigma}{\sqrt{n}}$$ for the total.

### Q: WeBWorK-style. The same bus waits are Uniform on $$[0, 10]$$ minutes, 64 independent waits. Find (a) the exact probability that 62 or more of the 64 waits exceed 1 minute, and (b) with the Normal approximation and continuity correction, the probability that 42 or more of the 64 waits exceed 4 minutes.
**Topic:** 4b Normal approximation to the Binomial  **Lec:** WW7  **Type:** apply  **Id:** 37dedc97
**A:** Key:
1. Each wait is a trial: the count over a cutoff $$c$$ is Binomial with $$p = P(W > c) = \frac{10 - c}{10}$$.
2. (a) $$X \sim \text{Bin}(64, 0.9)$$, and $$P(X \ge 62) = P(62) + P(63) + P(64) = 0.0293 + 0.0084 + 0.0012 = 0.039$$.
3. (b) $$Y \sim \text{Bin}(64, 0.6)$$ has mean 38.4 and standard deviation $$\sqrt{64 \times 0.6 \times 0.4} = 3.919$$.
4. (b) With the continuity correction, $$P(Y \ge 42) \approx P(Z > \frac{41.5 - 38.4}{3.919}) = P(Z > 0.79) = 0.214$$.

The uniform model only supplies $$p$$; the count is Binomial. In (a) $$n(1 - p) = 6.4$$ is small, so the question asks for the exact sum rather than an approximation.

$$
\begin{aligned}
P(X = 64) &= 0.9^{64} = 0.0012 \\
P(X = 63) &= 64 \times 0.9^{63} \times 0.1 \\
&= 0.0084 \\
P(X = 62) &= \binom{64}{2} 0.9^{62} \times 0.1^2 \\
&= 0.0293
\end{aligned}
$$

In (b), "42 or more" starts at 42, so the continuity correction moves the cutoff down to 41.5.

### Q: WeBWorK-style. An exam has 50 multiple-choice questions with four choices each, one mark per correct answer and no penalty. A student guesses every answer. Use the Normal approximation with continuity correction to estimate the probability of a score of 15 or more.
**Topic:** 4b Normal approximation to the Binomial  **Lec:** WW7  **Type:** apply  **Id:** b2943d04
**A:** Key:
1. The score is $$X \sim \text{Bin}(50, 0.25)$$, approximated by a Normal with mean $$np = 12.5$$ and standard deviation $$\sqrt{50 \times 0.25 \times 0.75} = 3.062$$.
2. With the continuity correction, $$P(X \ge 15) \approx P(Z > \frac{14.5 - 12.5}{3.062})$$.
3. $$P(Z > 0.65) = 0.257$$.

Both checks pass: $$np = 12.5$$ and $$n(1 - p) = 37.5$$ are both large enough, so the Normal approximation is fine.

$$
\begin{aligned}
z &= \frac{14.5 - 12.5}{3.062} \\
&= 0.65 \\
P(X \ge 15) &\approx 1 - 0.7422 \\
&= 0.257
\end{aligned}
$$

The trap is cutting at 15.5, which answers "more than 15".

### Q: WeBWorK-style. 70% of the employees in a department are computer science graduates, and a project team has 8 of them, chosen at random. Find (a) the probability that all 8 are graduates, (b) the probability that exactly 3 are, (c) the most likely number of graduates (the smaller one if two tie), and (d) the expected number of teams, out of 40 such teams, with exactly 3 graduates.
**Topic:** 3q–s Bernoulli and Binomial distributions  **Lec:** WW7  **Type:** apply  **Id:** bb970757
**A:** Parts:
1. (a) $$X \sim \text{Bin}(8, 0.7)$$, so $$P(X = 8) = 0.7^8 = 0.058$$.
2. (b) $$P(X = 3) = \binom{8}{3} 0.7^3 \times 0.3^5 = 56 \times 0.343 \times 0.00243 = 0.047$$.
3. (c) The mode is 6, where the pmf peaks at 0.297.
4. (d) The number of such teams is $$\text{Bin}(40, 0.0467)$$, so the expected count is $$40 \times 0.0467 = 1.9$$.

For the mode, the pmf rises while $$x < (n + 1)p = 6.3$$, so it peaks at 6; the values at 5, 6 and 7 are 0.254, 0.297 and 0.198. A tie happens only when $$(n + 1)p$$ is a whole number.

Part (d) stacks a second Binomial on the first: each team is a trial whose success is having exactly 3 graduates, with probability 0.0467 from (b).

### Q: WeBWorK-style. In the same department, 70% of employees are computer science graduates. You meet employees at random, one after another. Find (a) the probability that the third employee you meet is the first graduate, and (b) the mean number of graduates among 50 employees you meet in a day.
**Topic:** 3cc Which distribution fits  **Lec:** WW7  **Type:** apply  **Id:** a9f3d8d7
**A:** Parts:
1. (a) The meetings until the first graduate are Geometric with $$p = 0.7$$, so $$P(N = 3) = 0.3^2 \times 0.7 = 0.063$$.
2. (b) The count among 50 is $$\text{Bin}(50, 0.7)$$, with mean $$np = 35$$.

The same 70% feeds two models: which meeting is the first success is Geometric, and how many successes in a fixed 50 is Binomial. Two failures then a success gives $$(1 - p)^2 p$$.

## Lec 21 — Ch 7: statistics, sampling distributions and the Central Limit Theorem (prepared 2026-11-02 from the deck, updated 2026-11-04 from the recording; Canvas calls it Lecture 22; numbers changed)

### Q: A study of 200 UBC commuters finds a mean commute of 34 minutes. For each, say whether it is a statistic or a parameter: (a) the 34 minutes, (b) the mean commute of all UBC commuters, (c) the standard deviation of the 200 commutes, (d) the proportion of all UBC commuters who bike. Which of them is known in practice?
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** recall  **Id:** 5b93371d
**A:** Parts:
1. (a) is a statistic.
2. (b) is a parameter.
3. (c) is a statistic.
4. (d) is a parameter.
5. Only the statistics are known; a parameter's value is unknown in practice and is estimated by a statistic.

A statistic summarises the sample, and a parameter summarises the population. The 34 minutes is $$\bar{x}$$ and the sample standard deviation is $$s$$, both computed from the 200 people. The mean $$\mu$$ and the proportion of all commuters describe the whole population, which nobody measured. A statistic changes from sample to sample (sampling variability); a parameter is one fixed, unknown number.

### Q: Exam scores in a large course are Normal with mean 70 and standard deviation 12. A random sample of 16 scores is taken. What is the distribution of $$\bar{X}$$, and what is $$P(\bar{X} > 73)$$?
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** 16599f71
**A:** Key:
1. $$\bar{X}$$ is exactly Normal because the population is Normal: $$\bar{X} \sim N(70, \frac{144}{16})$$, standard error $$\frac{12}{\sqrt{16}} = 3$$.
2. $$z = \frac{73 - 70}{3} = 1$$.
3. $$P(\bar{X} > 73) = 1 - \Phi(1) = 0.1587$$.

No CLT is needed here: a sample mean from a Normal population is Normal for any $$n$$, even 16, which is under the book's 20.

$$
\begin{aligned}
SE &= \frac{\sigma}{\sqrt{n}} = \frac{12}{4} = 3 \\
z &= \frac{73 - 70}{3} = 1 \\
P(\bar{X} > 73) &= 1 - 0.8413 \\
&= 0.1587
\end{aligned}
$$

### Q: Call lengths at a help desk are exponential with mean 5 minutes (so the standard deviation is also 5). For a random sample of 36 calls, find the approximate probability that the average call is under 4.5 minutes, and say why a Normal calculation is allowed.
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** 793bde6c
**A:** Key:
1. By the CLT, $$n = 36 \ge 20$$ makes $$\bar{X} \approx N(5, \frac{25}{36})$$ even though the population is skewed; standard error $$\frac{5}{6} = 0.833$$.
2. $$z = \frac{4.5 - 5}{0.833} = -0.6$$.
3. $$P(\bar{X} < 4.5) \approx \Phi(-0.6) = 0.2743$$.

The exponential is strongly right-skewed, so a single call cannot be treated as Normal, but the average of 36 can.

$$
\begin{aligned}
SE &= \frac{5}{\sqrt{36}} = 0.833 \\
z &= \frac{4.5 - 5}{0.833} = -0.6 \\
P(\bar{X} < 4.5) &\approx 0.2743
\end{aligned}
$$

### Q: A shipment holds 40 bags of rice. Each bag's weight has mean 2.0 kg and standard deviation 0.3 kg, and the weights are independent. Find the approximate probability that the shipment's total weight exceeds 81 kg.
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** e6a2b20b
**A:** Key:
1. CLT for a sum: $$T \approx N(n\mu, n\sigma^2) = N(80, 3.6)$$, standard deviation $$0.3\sqrt{40} = 1.897$$.
2. $$z = \frac{81 - 80}{1.897} = 0.53$$.
3. $$P(T > 81) \approx 1 - \Phi(0.53) = 0.298$$.

The question is about a total, so use $$T = n\bar{X}$$ rather than the average. The same answer comes from the average: $$T > 81$$ means $$\bar{X} > 2.025$$, and $$\frac{2.025 - 2}{0.3 / \sqrt{40}} = 0.53$$.

$$
\begin{aligned}
E(T) &= 40 \times 2.0 = 80 \\
\operatorname{Var}(T) &= 40 \times 0.09 = 3.6 \\
\operatorname{SD}(T) &= \sqrt{3.6} = 1.897 \\
z &= \frac{81 - 80}{1.897} = 0.53 \\
P(T > 81) &= 1 - 0.7019 \\
&= 0.298
\end{aligned}
$$

### Q: True or false, and justify: the Central Limit Theorem says that as the sample size grows, the population distribution becomes Normal.
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** 7d76d52c
**A:** Key:
1. False: the CLT is about the sampling distribution of $$\bar{X}$$, not the population.
2. The population keeps its shape; a larger sample only shows that shape more clearly.
3. For large $$n$$ ($$n \ge 20$$), $$\bar{X}$$ is approximately $$N(\mu, \frac{\sigma^2}{n})$$ whatever the population's shape.

A histogram of one big sample from a skewed population is still skewed. What turns Normal is the histogram of many sample means, each from its own sample of size $$n$$, which is what the StatSpace applet in the lecture shows.

### Q: Starting from $$T = n\bar{X}$$, derive the mean and variance of the total $$T = X_1 + \cdots + X_n$$ of a random sample with mean $$\mu$$ and variance $$\sigma^2$$. How does the standard deviation of the total compare with the standard error of the mean as $$n$$ grows?
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** derive  **Id:** 33e31662
**A:** Parts:
1. $$E(T) = nE(\bar{X}) = n\mu$$.
2. The constant $$n$$ comes out of the variance squared: $$\operatorname{Var}(T) = n^2 \operatorname{Var}(\bar{X}) = n^2 \times \frac{\sigma^2}{n} = n\sigma^2$$.
3. $$\operatorname{SD}(T) = \sigma\sqrt{n}$$ grows with $$n$$, while the standard error $$\frac{\sigma}{\sqrt{n}}$$ shrinks.

$$
\begin{aligned}
E(T) &= E(n\bar{X}) \\
&= nE(\bar{X}) = n\mu \\
\operatorname{Var}(T) &= \operatorname{Var}(n\bar{X}) \\
&= n^2 \operatorname{Var}(\bar{X}) \\
&= n^2 \times \frac{\sigma^2}{n} \\
&= n\sigma^2
\end{aligned}
$$

Adding up more values makes the total less predictable in absolute terms, but averaging divides by $$n$$, so the average gets more precise. With the CLT, $$T \approx N(n\mu, n\sigma^2)$$ for large $$n$$.

### Q: A population has standard deviation $$\sigma = 6$$. (a) What sample size makes the standard error of $$\bar{X}$$ equal to 1.5? (b) If the sample size is then multiplied by 4, what happens to the standard error?
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** e4e09c82
**A:** Parts:
1. (a) $$\frac{6}{\sqrt{n}} = 1.5$$ gives $$\sqrt{n} = 4$$, so $$n = 16$$.
2. (b) The standard error halves, to 0.75.

$$
\begin{aligned}
\frac{6}{\sqrt{n}} &= 1.5 \\
\sqrt{n} &= 4 \\
n &= 16 \\
\frac{6}{\sqrt{64}} &= 0.75
\end{aligned}
$$

The standard error falls with $$\sqrt{n}$$ and $$\sqrt{4} = 2$$, so to halve the standard error you need four times the data, not twice. A common slip is dividing $$\sigma$$ by $$n$$ instead of $$\sqrt{n}$$.

### Q: A survey firm studies the monthly rents of Vancouver renters by drawing a random sample of 40 renters. Which of these has a sampling distribution?
- (a) The mean rent of all Vancouver renters, $$\mu$$.
- (b) The mean rent $$\bar{x}$$ of the 40 renters in the sample.
- (c) Both (a) and (b).
- (d) Neither (a) nor (b).
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** 02cf85d0
**A:** Key:
1. (b): a sampling distribution is the distribution of a statistic.

$$\bar{x}$$ changes from one sample of 40 to the next, so the sample mean is a random variable and has a distribution. $$\mu$$ is one fixed number, unknown but constant, so it has no distribution, which rules out (a) and (c). This is the lecture 21 clicker question ("Sampling distributions describe the distribution of ...", answer (B), statistics) on a concrete stem. The trap is (c). The sampling distribution of $$\bar{X}$$ is centred at $$\mu$$ and shows how close $$\bar{x}$$ tends to land to it, so $$\mu$$ appears in it, but $$\mu$$ itself does not change from sample to sample.

### Q: True or false, and justify: a random sample of at least 30 guarantees that the sampling distribution of $$\bar{X}$$ is Normal, whatever the population.
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** critique  **Id:** 26c42b91
**A:** Key:
1. False: the CLT only makes $$\bar{X}$$ approximately Normal, and 30 is a rule of thumb, not a guarantee.
2. How large $$n$$ must be depends on the population's shape; a highly skewed population can need more than 30.
3. $$\bar{X}$$ is exactly Normal only when the population is Normal, and then for any $$n$$.

In lecture 21 the instructor said there is no clear-cut rule. The usual rule of thumb is $$n > 30$$. The textbook uses 20, and using 20 in this course is fine. Sometimes 15 is enough, and even 30 is not enough for a highly skewed population. The StatSpace applet showed it: from a right-skewed population of weekly coffee cups, samples of 30 gave a sampling distribution of $$\bar{x}$$ that was still a bit skewed, while samples of 50 gave an approximately Normal one. When you do use the CLT in a written answer, write "by CLT".

### Q: The number of library books a UBC student borrows in a term is right-skewed: most borrow 0 to 2 and a few borrow 20 or more. The mean is 3 books and the standard deviation is 4 books. A simulation draws 1000 random samples of size $$n$$ and plots a histogram of the 1000 sample means.
- (a) For $$n = 8$$, what shape does that histogram have?
- (b) For $$n = 64$$, give that histogram's centre, its standard error and its shape.
- (c) What shape does the histogram of the 64 values in one of those samples have?
**Topic:** 4e CLT for averages and sums (statistic vs parameter · sampling distribution of X̄ · mean μ and standard error σ/√n · exactly Normal from a Normal population · any population with n ≥ 20 gives X̄ ≈ N(μ, σ²/n) · the total T ≈ N(nμ, nσ²))  **Lec:** 21  **Type:** apply  **Id:** 15ec20be
**A:** Parts:
1. (a) Still right-skewed.
2. (b) The centre is 3.
3. (b) The standard error is $$\frac{4}{\sqrt{64}} = 0.5$$.
4. (b) By the CLT the shape is approximately Normal, $$\bar{X} \approx N(3, 0.25)$$.
5. (c) Right-skewed like the population.

$$
\begin{aligned}
SE &= \frac{4}{\sqrt{64}} = 0.5 \\
\operatorname{Var}(\bar{X}) &= 0.5^2 = 0.25
\end{aligned}
$$

(a) stays skewed because 8 values from a skewed population are too few for the CLT, and (c) is skewed because that histogram is the sample distribution, not a sampling distribution. This is the lecture 21 StatSpace applet with new numbers. There the population was cups of coffee per week, right-skewed with mean 2.5. Samples of 10 gave a sampling distribution that was still skewed, samples of 50 gave an approximately Normal one centred at 2.5, and samples of 100 gave a narrower one. In the histogram of means, the horizontal axis is the value of $$\bar{x}$$ and each observation is one whole sample's mean. The centre and the standard error hold for any $$n$$; only the Normal shape needs the CLT. For $$n = 8$$ the histogram of means is also centred at 3, with standard error $$\frac{4}{\sqrt{8}} = 1.41$$, but it is not yet Normal. A bigger sample does two different things: one sample's histogram looks more like the skewed population, with a mean near 3 and a standard deviation near 4, while the histogram of means looks more Normal and gets narrower. The trap is answering Normal for (c), as if a large sample made the data themselves Normal.

## Lec 22 — Ch 7: CLT examples, the CLT activity and the Normal approximation to the Binomial (prepared 2026-11-04 from the after-class deck, the activity solutions and the recording's slide index; Canvas calls it Lecture 23; numbers changed)

### Q: Repair bills at a garage are right-skewed with mean 300 dollars and standard deviation 240 dollars. Find the approximate probability that the mean of a random sample of 45 bills is under 250 dollars, and say what allows a Normal calculation.
**Topic:** 4e CLT for averages and sums  **Lec:** 22  **Type:** apply  **Id:** 458a271c
**A:** Key:
1. The CLT: the bills are skewed, but $$n = 45 \ge 20$$, so $$\bar{X} \approx N\left(300, \frac{240^2}{45}\right)$$ with standard error $$\frac{240}{\sqrt{45}} = 35.78$$.
2. $$z = \frac{250 - 300}{35.78} = -1.40$$.
3. $$P(\bar{X} < 250) \approx 1 - \Phi(1.40) = 0.0808$$.

One bill is not Normal, so the exact lecture 14 result does not apply; the sample size is what lets the average be treated as Normal. This is the deck's Example 1 with new numbers.

$$
\begin{aligned}
SE &= \frac{240}{\sqrt{45}} = 35.78 \\
z &= \frac{250 - 300}{35.78} \\
&= -1.40 \\
P(\bar{X} < 250) &\approx P(Z > 1.40) \\
&= 1 - 0.9192 \\
&= 0.0808
\end{aligned}
$$

The trap is dividing by 240, one bill's standard deviation, which gives $$z = -0.21$$ and treats the average as if it varied as much as one bill.

### Q: Checkout times at a café are Normal with mean 4 minutes and standard deviation 1.5 minutes. For 6 randomly chosen customers, find the probability that their average checkout time is at most 4.5 minutes, and say whether the CLT is needed.
**Topic:** 4e CLT for averages and sums  **Lec:** 22  **Type:** apply  **Id:** ecac0549
**A:** Key:
1. No CLT is needed: the times are Normal, so $$\bar{X}$$ is exactly $$N\left(4, \frac{1.5^2}{6}\right)$$ for any $$n$$, with standard error $$\frac{1.5}{\sqrt{6}} = 0.612$$.
2. $$z = \frac{4.5 - 4}{0.612} = 0.82$$.
3. $$P(\bar{X} \le 4.5) = \Phi(0.82) = 0.7939$$.

The average of independent Normal values is a linear combination of Normals, so it is Normal whatever $$n$$ is (lecture 14). That $$n = 6$$ is under 20 does not matter here. This is the deck's Example 2 with new numbers.

$$
\begin{aligned}
SE &= \frac{1.5}{\sqrt{6}} = 0.612 \\
z &= \frac{4.5 - 4}{0.612} \\
&= 0.82 \\
P(\bar{X} \le 4.5) &= 0.7939
\end{aligned}
$$

The trap is using 1.5 instead of the standard error, which gives $$z = 0.33$$ and 0.6293.

### Q: Commute distances of a city's workers are right-skewed with mean 14 km and standard deviation 9 km. For each probability, say whether the CLT can be used to find it, and why.
- (a) The average distance of 50 randomly chosen workers is over 15 km.
- (b) One randomly chosen worker commutes over 15 km.
- (c) The average distance of 10 randomly chosen workers is over 15 km.
**Topic:** 4e CLT for averages and sums  **Lec:** 22  **Type:** apply  **Id:** 26b9e365
**A:** Parts:
1. (a) Yes: $$n = 50 \ge 20$$, so the average is approximately $$N\left(14, \frac{81}{50}\right)$$ whatever the shape of one distance.
2. (b) No: one worker's distance keeps the population's skewed shape; the CLT is about an average or a sum of many values.
3. (c) No: $$n = 10 < 20$$ and the population is not Normal, so neither the CLT nor the exact Normal result applies.

This is the lecture's first clicker question ("Can the CLT be used?") on a new scenario, with two contrasts added. The CLT never changes the population: one value from a skewed population is still skewed. It only says that the average of many values is close to Normal, and this course counts 20 or more as many.

### Q: Juice bottle fill volumes are Normal with mean 500 mL and standard deviation 4 mL, and an inspector averages 4 bottles. True or false, and justify: because 4 is fewer than 20, the Normal table cannot be used for the average.
**Topic:** 4e CLT for averages and sums  **Lec:** 22  **Type:** apply  **Id:** cc9da1b0
**A:** Key:
1. False: the volumes are Normal, so the average is exactly Normal for any $$n$$, here $$N\left(500, \frac{4^2}{4}\right)$$ with standard error 2 mL.
2. The reason is that $$\bar{X}$$ is a linear combination of independent Normals, not the CLT.
3. The $$n \ge 20$$ rule belongs to the CLT, which is needed only when the population is not Normal.

This is the lecture's second clicker question ("Do we need the CLT?", answer No) on a new scenario. The linear-combination result is from lecture 14. For example, $$P(\bar{X} < 497) = P(Z < -1.50) = 1 - 0.9332 = 0.0668$$ is an exact answer, not an approximation.

### Q: Repair times at a bike shop are exponential with rate $$\lambda = 0.05$$ per minute. For a random sample of 64 repairs, find the approximate probability that the average repair time is between 18 and 23 minutes.
**Topic:** 4e CLT for averages and sums  **Lec:** 22  **Type:** apply  **Id:** c7001579
**A:** Key:
1. By the CLT, since $$n = 64 \ge 20$$, $$\bar{X} \approx N\left(\mu, \frac{\sigma^2}{n}\right)$$ with $$\mu = \sigma = \frac{1}{\lambda} = 20$$ minutes.
2. The standard error is $$\frac{20}{\sqrt{64}} = 2.5$$ minutes.
3. $$z = \frac{18 - 20}{2.5} = -0.80$$ and $$z = \frac{23 - 20}{2.5} = 1.20$$.
4. $$P \approx \Phi(1.20) - \Phi(-0.80) = 0.8849 - 0.2119 = 0.6730$$.

This is the in-class CLT activity with new numbers. For an exponential the standard deviation equals the mean, $$\frac{1}{\lambda}$$, because the variance is $$\frac{1}{\lambda^2}$$. One repair time is strongly skewed, so only the CLT makes the average Normal.

$$
\begin{aligned}
SE &= \frac{20}{\sqrt{64}} = 2.5 \\
&P(18 < \bar{X} < 23) \\
&= P(-0.80 < Z < 1.20) \\
&= 0.8849 - (1 - 0.7881) \\
&= 0.6730
\end{aligned}
$$

### Q: 30% of a city's adults cycle to work. In a random sample of 50 adults, $$X$$ is the number who cycle. Check that the Normal approximation is allowed, then use it with the continuity correction to find the probability that fewer than 12 cycle.
**Topic:** 4b Normal approximation to the Binomial  **Lec:** 22  **Type:** apply  **Id:** 0c5d2d78
**A:** Key:
1. $$np = 15 \ge 5$$ and $$n(1 - p) = 35 \ge 5$$, so $$X \approx N(15, 10.5)$$ with $$\sigma = \sqrt{10.5} = 3.240$$.
2. Fewer than 12 is at most 11, so $$P(X < 12) = P(X \le 11) \approx P(Y \le 11.5)$$.
3. $$z = \frac{11.5 - 15}{3.240} = -1.08$$.
4. $$P \approx 1 - \Phi(1.08) = 1 - 0.8599 = 0.1401$$.

$$X \sim \text{Bin}(50, 0.3)$$, with mean $$np = 50 \times 0.3 = 15$$ and variance $$np(1 - p) = 15 \times 0.7 = 10.5$$. The bar for 11 runs from 10.5 to 11.5, so "at most 11" ends at 11.5.

$$
\begin{aligned}
z &= \frac{11.5 - 15}{\sqrt{10.5}} \\
&= -1.08 \\
P(Y \le 11.5) &= 1 - 0.8599 \\
&= 0.1401
\end{aligned}
$$

The exact Binomial answer is 0.1390. Cutting at 12 instead gives 0.1762, because it adds half of the bar for 12, which is not in the event. Cutting at 11 gives 0.1093, because it drops half of the bar for 11.

### Q: $$X$$ is a Binomial count and $$Y$$ is the Normal variable that approximates it. With the continuity correction, which probability for $$Y$$ replaces each of these?
- (a) $$P(X \le 12)$$
- (b) $$P(X < 12)$$
- (c) $$P(X \ge 12)$$
- (d) $$P(X > 12)$$
**Topic:** 4d Continuity correction  **Lec:** 22  **Type:** apply  **Id:** e4f37e26
**A:** Parts:
1. (a) $$P(Y \le 12.5)$$.
2. (b) $$X < 12$$ is $$X \le 11$$, so $$P(Y \le 11.5)$$.
3. (c) $$P(Y \ge 11.5)$$.
4. (d) $$X > 12$$ is $$X \ge 13$$, so $$P(Y \ge 12.5)$$.

Each whole number $$k$$ stands for the bar from $$k - 0.5$$ to $$k + 0.5$$. Turn $$<$$ and $$>$$ into $$\le$$ and $$\ge$$ first, then include the whole bar. This is the deck's slide 12 table with 12 in place of 4. "At most 12" contains the bar for 12, which ends at 12.5. "At least 12" also contains it, and it starts at 11.5. The strict versions leave the bar for 12 out, so (b) ends where the bar for 11 ends and (d) starts where the bar for 13 starts. The usual slip is (b) or (d): writing $$P(Y \le 12.5)$$ for $$P(X < 12)$$ counts the value 12, which "fewer than 12" excludes.

### Q: A student guesses every answer on a 40-question true-or-false quiz, so the number correct is $$X \sim \text{Bin}(40, 0.5)$$. Why does the Normal approximation to $$P(X = 20)$$ need the continuity correction? Check the conditions and find the approximation.
**Topic:** 4d Continuity correction  **Lec:** 22  **Type:** apply  **Id:** 68648863
**A:** Key:
1. A continuous $$Y$$ has $$P(Y = 20) = 0$$, so the value 20 must become its bar: $$P(X = 20) \approx P(19.5 \le Y \le 20.5)$$.
2. $$np = 20 \ge 5$$ and $$n(1 - p) = 20 \ge 5$$, so $$Y \sim N(20, 10)$$ with $$\sigma = \sqrt{10} = 3.162$$.
3. $$z = \pm \frac{0.5}{3.162} = \pm 0.16$$.
4. $$P \approx \Phi(0.16) - \Phi(-0.16) = 0.5636 - 0.4364 = 0.1272$$.

The variance is $$np(1 - p) = 40 \times 0.5 \times 0.5 = 10$$. Without the correction the approximation would say 0, which is clearly wrong, since 20 is the most likely score.

$$
\begin{aligned}
z &= \frac{20.5 - 20}{\sqrt{10}} \\
&= 0.16 \\
P &= 0.5636 - (1 - 0.5636) \\
&= 0.1272
\end{aligned}
$$

The exact Binomial answer is $$\binom{40}{20}0.5^{40} = 0.1254$$.

### Q: For each Binomial count, say whether you may use the Poisson approximation, the Normal approximation, or neither, and why.
- (a) $$\text{Bin}(300, 0.01)$$
- (b) $$\text{Bin}(40, 0.3)$$
- (c) $$\text{Bin}(30, 0.9)$$
**Topic:** 4b Normal approximation to the Binomial  **Lec:** 22  **Type:** apply  **Id:** 031ccfd0
**A:** Parts:
1. (a) Poisson: $$n = 300 \ge 20$$ and $$np = 3 < 5$$, so $$\text{Poisson}(3)$$; the small $$np$$ also rules out the Normal.
2. (b) Normal: $$np = 12$$ and $$n(1 - p) = 28$$ are both at least 5, so $$N(12, 8.4)$$; $$np \ge 5$$ rules out the Poisson.
3. (c) Neither: $$n(1 - p) = 3 < 5$$ rules out the Normal and $$np = 27$$ rules out the Poisson, so use the exact Binomial.

The Poisson approximation needs $$n \ge 20$$ and $$np < 5$$. The Normal approximation needs $$np \ge 5$$ and $$n(1 - p) \ge 5$$. The two approximations cover different shapes. The Poisson is for rare successes (few expected, $$np < 5$$), where the Binomial piles up near 0. The Normal is for counts with at least 5 expected successes and at least 5 expected failures, where the Binomial is bell-shaped. In (c) the failures are rare, so the counts pile up near 30 and the Normal's bell does not fit. The Poisson rule is from lecture 18 and the Normal rule from lecture 22.

### Q: Use the Central Limit Theorem to explain why $$X \sim \text{Bin}(n, p)$$ is approximately Normal when $$n$$ is large, and derive its mean and variance that way. Why is the condition written with $$np$$ and $$n(1 - p)$$ instead of $$n$$ alone?
**Topic:** 4b Normal approximation to the Binomial  **Lec:** 22  **Type:** derive  **Id:** 1c669b0b
**A:** Key:
1. $$X = B_1 + \cdots + B_n$$ is a sum of $$n$$ independent $$\text{Bernoulli}(p)$$ trials, so the CLT for a sum makes it approximately Normal.
2. Each trial has mean $$p$$ and variance $$p(1 - p)$$, so the sum has mean $$np$$ and variance $$np(1 - p)$$.
3. So $$X \approx N(np, np(1 - p))$$.
4. $$np$$ and $$n(1 - p)$$ are the expected successes and failures; with $$p$$ near 0 or 1 the counts pile up at one end, so both must be at least 5.

Each $$B_i$$ is 1 for a success and 0 for a failure, so adding them counts the successes. The CLT for a sum (lecture 21) says $$T \approx N(n\mu, n\sigma^2)$$, and here $$\mu = p$$ and $$\sigma^2 = p(1 - p)$$.

$$
\begin{aligned}
E(X) &= E(B_1) + \cdots + E(B_n) \\
&= np \\
\operatorname{Var}(X) &= \operatorname{Var}(B_1) + \cdots \\
&\quad + \operatorname{Var}(B_n) \\
&= np(1 - p)
\end{aligned}
$$

The variances add because the trials are independent. The deck states the result without this reason; the reason is what connects it to the CLT. For an example of why $$n$$ alone is not enough, $$\text{Bin}(20, 0.05)$$ has $$np = 1$$, and its probabilities for 0, 1, 2 and 3 are 0.358, 0.377, 0.189 and 0.060, a lopsided shape with no bell.

## Lec 23 — Ch 7: the Normal approximation to the Poisson; Ch 8: point estimation and unbiased estimators (prepared 2026-11-06 from the after-class deck, the Chapter 8 deck and the recording; Canvas calls it Lecture 24; numbers changed)

### Q: Calls reach a help desk as a Poisson count with a mean of 40 per hour. Find the approximate probability of more than 45 calls in an hour, and say what allows a Normal calculation.
**Topic:** 4c Normal approximation to the Poisson  **Lec:** 23  **Type:** apply  **Id:** f071073b
**A:** Key:
1. $$X \sim \text{Poisson}(40)$$ and $$\lambda = 40 \ge 20$$, so $$X \approx N(40, 40)$$ with standard deviation $$\sqrt{40} = 6.325$$.
2. Continuity correction: $$P(X > 45) = P(X \ge 46) \approx P(Y \ge 45.5)$$.
3. $$z = \frac{45.5 - 40}{6.325} = 0.87$$.
4. $$P \approx 1 - \Phi(0.87) = 0.1922$$.

This is the deck's Example 4(a) with new numbers. The exact Poisson answer is 0.1903, so the approximation is close.

$$
\begin{aligned}
P(X > 45) &= P(X \ge 46) \\
&\approx P(Y \ge 45.5) \\
&= P\left(Z \ge \frac{45.5 - 40}{\sqrt{40}}\right) \\
&= P(Z \ge 0.87) \\
&= 1 - 0.8078 \\
&= 0.1922
\end{aligned}
$$

The trap is starting at 45 or 46 instead of 45.5: "more than 45" is "at least 46", and the bar for 46 starts at 45.5.

### Q: Calls reach a help desk as a Poisson count with a mean of 40 per hour. Find the approximate probability of between 35 and 48 calls in an hour, inclusive.
**Topic:** 4c Normal approximation to the Poisson  **Lec:** 23  **Type:** apply  **Id:** 3d6a5a5d
**A:** Key:
1. $$X \approx N(40, 40)$$ because $$\lambda = 40 \ge 20$$, with standard deviation $$\sqrt{40} = 6.325$$.
2. Inclusive, so both end bars count: $$P(35 \le X \le 48) \approx P(34.5 \le Y \le 48.5)$$.
3. $$z_1 = \frac{34.5 - 40}{6.325} = -0.87$$ and $$z_2 = \frac{48.5 - 40}{6.325} = 1.34$$.
4. $$P \approx \Phi(1.34) - \Phi(-0.87) = 0.7177$$.

This is the deck's Example 4(b) with new numbers. "Inclusive" is what decides the correction: the bar for 35 starts at 34.5 and the bar for 48 ends at 48.5.

$$
\begin{aligned}
z_1 &= \frac{34.5 - 40}{\sqrt{40}} = -0.87 \\
z_2 &= \frac{48.5 - 40}{\sqrt{40}} = 1.34 \\
P &= 0.9099 - 0.1922 \\
&= 0.7177
\end{aligned}
$$

### Q: Calls reach a help desk as a Poisson count with a mean of 40 per hour. Use the Normal approximation to find the probability of exactly 40 calls in an hour. What would you get without the continuity correction, and why?
**Topic:** 4d Continuity correction  **Lec:** 23  **Type:** apply  **Id:** fb874946
**A:** Key:
1. With the correction, exactly 40 is the bar from 39.5 to 40.5: $$P(39.5 \le Y \le 40.5)$$ with $$Y \sim N(40, 40)$$.
2. $$z = \pm\frac{0.5}{6.325} = \pm 0.08$$, so $$P \approx 2\Phi(0.08) - 1 = 0.0638$$.
3. Without it the answer is 0, because a continuous variable has probability 0 at a single point.

The exact Poisson probability is 0.0629. This is the one case where leaving out the correction does not just make the answer worse but makes it 0.

$$
\begin{aligned}
P(X = 40) &\approx P(39.5 \le Y \le 40.5) \\
&= \Phi(0.08) - \Phi(-0.08) \\
&= 0.5319 - 0.4681 \\
&= 0.0638
\end{aligned}
$$

### Q: A count $$X$$ is approximated by a Normal variable $$Y$$. Rewrite each event with the continuity correction.
- (a) $$X < 12$$
- (b) $$X \ge 12$$
- (c) $$X > 12$$
- (d) $$X \le 12$$
- (e) $$X = 12$$
**Topic:** 4d Continuity correction  **Lec:** 23  **Type:** recall  **Id:** b8390ef6
**A:** Parts:
1. (a) $$X \le 11$$, so $$Y \le 11.5$$.
2. (b) $$Y \ge 11.5$$.
3. (c) $$X \ge 13$$, so $$Y \ge 12.5$$.
4. (d) $$Y \le 12.5$$.
5. (e) $$11.5 \le Y \le 12.5$$.

The bar for a whole number $$k$$ runs from $$k - 0.5$$ to $$k + 0.5$$, because neighbouring counts are 1 apart. Rewrite a strict inequality on whole numbers first, then include every bar the event covers in full. The instructor's advice was to draw the bars rather than memorise the table.

### Q: For each case, say whether a Normal approximation with a continuity correction is appropriate, and why.
- (a) $$X \sim \text{Poisson}(8)$$
- (b) $$X \sim \text{Poisson}(30)$$
- (c) A continuous uniform variable approximated by a Normal
**Topic:** 4c Normal approximation to the Poisson  **Lec:** 23  **Type:** apply  **Id:** 8f0f69f5
**A:** Parts:
1. (a) No: $$\lambda = 8 < 20$$, so the Normal approximation is not allowed; use the Poisson pmf.
2. (b) Yes: $$\lambda = 30 \ge 20$$, so $$X \approx N(30, 30)$$, with the continuity correction because $$X$$ is a count.
3. (c) No continuity correction: the uniform is already continuous, and the correction is only for a discrete variable approximated by a continuous one.

A student asked in class whether a small rate can be scaled up, for example 1 per second becoming 20 per 20 seconds. The instructor said that changes the question: the rate has to match the interval the question asks about.

### Q: $$X \sim \text{Binomial}(100, 0.3)$$ is approximated by a Normal. A student standardises with $$z = \frac{x - 30}{\sqrt{21} / \sqrt{100}}$$. True or false, and justify: this is correct, because the CLT always divides by $$\sqrt{n}$$.
**Topic:** 4b Normal approximation to the Binomial  **Lec:** 23  **Type:** apply  **Id:** eb5d8213
**A:** Key:
1. False: the random variable is one count $$X$$, not a sample mean $$\bar{X}$$.
2. The count's own standard deviation is $$\sqrt{np(1 - p)} = \sqrt{21} = 4.58$$, so $$z = \frac{x - 30}{4.58}$$.
3. Dividing by $$\sqrt{n}$$ is only for $$\bar{X}$$, whose standard error is $$\frac{\sigma}{\sqrt{n}}$$.

A student asked this in class. The instructor's answer was to ask first which random variable the question is about, then use that variable's mean and standard deviation. The student's version gives a standard deviation of 0.46, ten times too small.

### Q: In a written STAT 251 answer that uses a Normal approximation to a count, name the four things the instructor said earn part marks besides the final number.
**Topic:** 4d Continuity correction  **Lec:** 23  **Type:** recall  **Id:** fba50be7
**A:** Parts:
1. Define the random variable in words, for example "X is the number of particles emitted in 1 second".
2. Name its distribution and parameter, for example $$X \sim \text{Poisson}(55)$$.
3. Check the condition for the approximation, for example $$\lambda \ge 20$$, and give the Normal's mean and variance.
4. Write "continuity correction" where the 0.5 is added or subtracted.

He said the TAs found many midterm answers that reached the right number with no method shown, which loses marks. A multiple-choice question needs no work shown.

### Q: Define a point estimate and an interval estimate, say which is more useful and why, and give the catch with an interval.
**Topic:** 5b–d Point and interval estimation and unbiased estimators  **Lec:** 23  **Type:** recall  **Id:** 4eb9bf87
**A:** Parts:
1. A point estimate gives the parameter one value.
2. An interval estimate gives a range with a lower and an upper bound.
3. The interval is more useful, because a point estimate does not say how close it is likely to be to the parameter.
4. The catch: an interval that is too wide is useless even though it contains the parameter, so its width, set by the sampling distribution's variability, matters.

The instructor's example: "the mean is 100 dollars" against "between 90 and 110 dollars" against "between 50 and 150 dollars". Estimation is needed only because the population's data are not available; with the whole population, the parameters could be calculated directly.

### Q: What is the difference between an estimator and an estimate? Give an example of each for the population mean.
**Topic:** 5b–d Point and interval estimation and unbiased estimators  **Lec:** 23  **Type:** recall  **Id:** 4deb18a0
**A:** Parts:
1. An estimator is the formula or rule, for example $$\bar{X} = \frac{1}{n}\sum X_i$$.
2. An estimate is the number that formula gives for one sample, for example $$\bar{x} = 78$$.

The estimator is a random variable with a sampling distribution; the estimate is one observed value of it. The pairs used in the course are $$\bar{x}$$ for $$\mu$$, $$s$$ for $$\sigma$$ and $$\hat{p}$$ for $$p$$.

### Q: $$X_1, X_2, X_3, X_4$$ is a random sample from a population with mean $$\mu$$ and variance $$\sigma^2$$. For the estimators $$\hat{\theta}_1 = X_1$$, $$\hat{\theta}_2 = \bar{X}$$ and $$\hat{\theta}_3 = \frac{X_1 + X_2 + X_3}{4}$$ of $$\mu$$, find each bias, and say which one is best and why.
**Topic:** 5b–d Point and interval estimation and unbiased estimators  **Lec:** 23  **Type:** derive  **Id:** 63e9dd3e
**A:** Parts:
1. Bias is $$E(\hat{\theta}) - \mu$$, and $$E(X_1) = \mu$$, so $$\hat{\theta}_1$$ has bias 0.
2. $$E(\bar{X}) = \mu$$, so $$\hat{\theta}_2$$ has bias 0.
3. $$\hat{\theta}_3$$ has $$E = \frac{3\mu}{4}$$, so bias $$-\frac{\mu}{4}$$.
4. $$\bar{X}$$ is best: it is unbiased and has the smaller standard error, $$\frac{\sigma}{2}$$ against $$\sigma$$ for $$X_1$$.

An estimator is unbiased when $$E(\hat{\theta}) = \theta$$. Among unbiased estimators the one with the smaller standard error is better, which is the deck's second property of a good estimator.

$$
\begin{aligned}
E(\hat{\theta}_3) &= \frac{\mu + \mu + \mu}{4} \\
&= \frac{3\mu}{4} \\
\operatorname{bias}(\hat{\theta}_3) &= \frac{3\mu}{4} - \mu \\
&= -\frac{\mu}{4} \\
\operatorname{Var}(\bar{X}) &= \frac{\sigma^2}{4} \\
\operatorname{SD}(\bar{X}) &= \frac{\sigma}{2}
\end{aligned}
$$

## Lec 24 — Ch 8: the confidence interval for the mean when σ is known (prepared 2026-11-13 from the deck; Canvas calls it Lecture 25; numbers changed)

### Q: A population has $$\sigma = 12$$. A random sample of $$n = 36$$ gives $$\bar{x} = 84$$. Find the 95% confidence interval for $$\mu$$.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** apply  **Id:** bfb92ff8
**A:** Key:
1. Use $$\bar{x} \pm Z_{0.025} \frac{\sigma}{\sqrt{n}}$$ with $$84 \pm 1.96 \times \frac{12}{\sqrt{36}}$$.
2. The margin of error is $$1.96 \times 2 = 3.92$$.
3. The interval is $$(80.08, 87.92)$$.

$$n = 36$$ is large, so the CLT makes $$\bar{X}$$ approximately Normal even without knowing the population's shape.

$$
\begin{aligned}
\frac{\sigma}{\sqrt{n}} &= \frac{12}{6} \\
&= 2 \\
84 - 3.92 &= 80.08 \\
84 + 3.92 &= 87.92
\end{aligned}
$$

### Q: Bolt lengths are Normal with $$\sigma = 8$$ mm. A sample of $$n = 25$$ bolts has $$\bar{x} = 50.3$$ mm. Find the 90% confidence interval for the mean length.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** apply  **Id:** cd9246bb
**A:** Key:
1. Use $$\bar{x} \pm Z_{0.05} \frac{\sigma}{\sqrt{n}}$$ with $$50.3 \pm 1.645 \times \frac{8}{\sqrt{25}}$$.
2. The margin of error is $$1.645 \times 1.6 = 2.632$$.
3. The interval is $$(47.668, 52.932)$$ mm.

A 90% level means $$\alpha = 0.10$$, so the table value is $$Z_{\alpha/2} = Z_{0.05} = 1.645$$. The sample is small, but the population is Normal, so $$\bar{X}$$ is exactly Normal and the interval is valid.

### Q: Give $$\alpha$$ and $$Z_{\alpha/2}$$ for a 90%, a 95% and a 99% confidence interval.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** recall  **Id:** 80fece64
**A:** Parts:
1. 90%: $$\alpha = 0.10$$ and $$Z_{0.05} = 1.645$$.
2. 95%: $$\alpha = 0.05$$ and $$Z_{0.025} = 1.96$$.
3. 99%: $$\alpha = 0.01$$ and $$Z_{0.005} = 2.575$$.

$$Z_{\alpha/2}$$ is the value with an area of $$\frac{\alpha}{2}$$ above it, because the $$\alpha$$ left outside the interval is split between the two tails.

### Q: A 95% confidence interval for $$\mu$$ (σ known) is 6 units wide. Say how wide it becomes if (a) the level is raised to 99% with the same sample, and (b) the sample size is multiplied by 4 at 95%, and say why in each case.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** apply  **Id:** 9adf9b06
**A:** Parts:
1. (a) About $$6 \times \frac{2.575}{1.96} \approx 7.88$$, wider, because a higher confidence level needs a larger $$Z_{\alpha/2}$$.
2. (b) 3 units, half as wide, because the width has $$\sqrt{n}$$ in the denominator and $$\sqrt{4} = 2$$.

The width is $$2 Z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$$, so the level acts through $$Z_{\alpha/2}$$ and the sample size through $$\frac{1}{\sqrt{n}}$$.

### Q: When can the interval $$\bar{x} \pm Z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$$ be used? Give the two situations that make it valid and the condition it always needs.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** recall  **Id:** 4fc2c870
**A:** Key:
1. It needs $$\bar{X}$$ to be Normal, which holds in either of two situations.
2. The sample size $$n$$ is large, so the CLT makes $$\bar{X}$$ approximately Normal.
3. Or the population is Normal, so $$\bar{X}$$ is exactly Normal for any $$n$$.
4. It always needs the population standard deviation $$\sigma$$ to be known.

When $$\sigma$$ is not known and is estimated by $$s$$, the next lecture replaces $$Z_{\alpha/2}$$ with a value from the t-distribution.

### Q: A 95% confidence interval for a mean (σ known) is $$(46.2, 53.8)$$. Find the point estimate and the margin of error, and say what each one is.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** apply  **Id:** 30da4f21
**A:** Key:
1. The point estimate is the midpoint, $$\bar{x} = \frac{46.2 + 53.8}{2} = 50$$.
2. The margin of error is half the width, $$\frac{53.8 - 46.2}{2} = 3.8$$.
3. The point estimate is the single best guess for $$\mu$$, and the margin of error, $$Z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$$, is how far the guess may be from $$\mu$$.

Every interval in the course has the form point estimate plus or minus margin of error, so the two can always be read back off the endpoints.

### Q: Starting from $$P\left(-1.96 \le \frac{\bar{X} - \mu}{\sigma / \sqrt{n}} \le 1.96\right) = 0.95$$, derive the 95% confidence interval for $$\mu$$.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 24  **Type:** derive  **Id:** 283f862e
**A:** Steps:
1. Multiply every part of the inequality by $$\frac{\sigma}{\sqrt{n}}$$.
2. Subtract $$\bar{X}$$ from every part, which leaves $$-\mu$$ in the middle.
3. Multiply by $$-1$$, which flips both inequalities.
4. Read off $$\left(\bar{X} - 1.96 \frac{\sigma}{\sqrt{n}}, \bar{X} + 1.96 \frac{\sigma}{\sqrt{n}}\right)$$.

$$
\begin{aligned}
0.95 &= P\left(-1.96 \frac{\sigma}{\sqrt{n}} \le \bar{X} - \mu \le 1.96 \frac{\sigma}{\sqrt{n}}\right) \\
&= P\left(-\bar{X} - 1.96 \frac{\sigma}{\sqrt{n}} \le -\mu \le -\bar{X} + 1.96 \frac{\sigma}{\sqrt{n}}\right) \\
&= P\left(\bar{X} - 1.96 \frac{\sigma}{\sqrt{n}} \le \mu \le \bar{X} + 1.96 \frac{\sigma}{\sqrt{n}}\right)
\end{aligned}
$$

## Lec 25 — Ch 8: confidence interval examples, the t-distribution and the interval for μ with σ unknown (prepared 2026-11-16 from the after-class deck; Canvas calls it Lecture 26; numbers changed)

### Q: Lead levels at $$n = 49$$ sites average $$\bar{x} = 12.4$$ ppb, and $$\sigma = 2.1$$ ppb is known. Give the point estimate of $$\mu$$ and the 95% confidence interval, and interpret the interval in a sentence.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 25  **Type:** apply  **Id:** aa6e43c7
**A:** Key:
1. Use $$\bar{x} \pm Z_{0.025} \frac{\sigma}{\sqrt{n}}$$ with $$12.4 \pm 1.96 \times \frac{2.1}{\sqrt{49}}$$.
2. The point estimate is $$\hat{\mu} = \bar{x} = 12.4$$ ppb.
3. The margin of error is $$1.96 \times 0.3 = 0.588$$, so the interval is $$(11.812, 12.988)$$.
4. We are 95% confident that the true mean lead level is between 11.812 and 12.988 ppb.

$$
\begin{aligned}
\frac{\sigma}{\sqrt{n}} &= \frac{2.1}{7} \\
&= 0.3
\end{aligned}
$$

This is the deck's zinc example with the numbers changed.

### Q: For the same lead data ($$n = 49$$, $$\bar{x} = 12.4$$, $$\sigma = 2.1$$), find the 99% confidence interval and say how it compares with the 95% one.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 25  **Type:** apply  **Id:** c87335a3
**A:** Key:
1. Use $$12.4 \pm Z_{0.005} \times 0.3$$ with $$Z_{0.005} = 2.575$$.
2. The margin of error is $$0.7725$$, so the interval is $$(11.6275, 13.1725)$$.
3. It is wider than the 95% interval, because a higher confidence level needs a larger $$Z_{\alpha/2}$$.

### Q: With $$\sigma = 4$$ known, how many observations are needed for a 95% confidence interval for $$\mu$$ with a margin of error of 1? Say how you round and why.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 25  **Type:** apply  **Id:** 1c10ede8
**A:** Key:
1. Set $$1 = 1.96 \times \frac{4}{\sqrt{n}}$$ and solve, $$n = \left(\frac{1.96 \times 4}{1}\right)^2$$.
2. That gives $$n = 61.47$$.
3. Round up to $$n = 62$$, because rounding down would leave the margin of error above 1.

The general rule is $$n = \left(\frac{Z_{\alpha/2} \, \sigma}{m}\right)^2$$, always rounded up, where $$m$$ is the margin of error wanted.

### Q: A random sample of $$n = 16$$ bags from a Normal population has $$\bar{x} = 31.5$$ g and $$s = 4.8$$ g; $$\sigma$$ is unknown. Find the 95% confidence interval for $$\mu$$. Use $$t_{0.025, 15} = 2.131$$.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 25  **Type:** apply  **Id:** bc906a7e
**A:** Key:
1. Use $$\bar{x} \pm t_{0.025, 15} \frac{s}{\sqrt{n}}$$ with $$31.5 \pm 2.131 \times \frac{4.8}{\sqrt{16}}$$.
2. The standard error is $$\frac{4.8}{4} = 1.2$$, so the margin of error is $$2.5572$$.
3. The interval is $$(28.9428, 34.0572)$$ g.

The degrees of freedom are $$n - 1 = 15$$. The sample is small, so the interval relies on the population being Normal.

### Q: Why does the interval for $$\mu$$ use a t-value instead of $$Z_{\alpha/2}$$ when $$\sigma$$ is unknown, and why is the t-value larger?
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 25  **Type:** recall  **Id:** 9a23912e
**A:** Key:
1. $$\sigma$$ is estimated by the sample standard deviation $$s$$, and that substitution adds extra error.
2. With $$s$$, the statistic $$\frac{\bar{X} - \mu}{s / \sqrt{n}}$$ follows the t-distribution with $$n - 1$$ degrees of freedom, not the standard Normal.
3. The t-distribution has thicker tails, so its cut-off for the same level is larger, which widens the interval to cover the extra error.

### Q: Give five properties of the t-distribution from the lecture.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 25  **Type:** recall  **Id:** 9aae4aeb
**A:** Parts:
1. Bell shaped and symmetric about 0.
2. Its probabilities depend on the degrees of freedom, $$df = n - 1$$.
3. It has longer, thicker tails and is more spread out than the standard Normal.
4. As $$n \to \infty$$, $$t_{n-1}$$ approaches the standard Normal.
5. When $$n \ge 30$$, $$t_{n-1}$$ can be replaced with $$Z$$.

### Q: What conditions does a t confidence interval for $$\mu$$ need?
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 25  **Type:** recall  **Id:** 0b9a24e2
**A:** Key:
1. A random sample from the population.
2. A Normal population, which is the basic assumption of the t interval.
3. If the sample is large, the population need not be Normal, because of the CLT.

### Q: True or false, and justify: a 95% confidence interval for $$\mu$$ of $$(2.50, 2.70)$$ means there is a 95% probability that $$\mu$$ lies between 2.50 and 2.70.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 25  **Type:** apply  **Id:** a0478898
**A:** Key:
1. False: $$\mu$$ is fixed, so this one interval either contains it or does not.
2. The 95% describes the method: if samples of size $$n$$ were taken repeatedly and an interval built from each, on average 95% of the intervals would contain $$\mu$$.

The class showed this with an applet that simulates many intervals; it also shows a larger $$n$$ giving narrower intervals. The correct wording for one interval is "we are 95% confident that $$\mu$$ is between 2.50 and 2.70".

### Q: For each case, say whether the 90% interval for $$\mu$$ uses $$Z$$ or $$t$$, and give the table value: (a) $$n = 10$$, $$s = 3$$, Normal population; (b) $$n = 10$$, $$\sigma = 3$$ known, Normal population. Use $$t_{0.05, 9} = 1.833$$.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 25  **Type:** apply  **Id:** bcda8221
**A:** Parts:
1. (a) $$\sigma$$ is unknown, so $$t$$ with $$df = 9$$: $$t_{0.05, 9} = 1.833$$.
2. (b) $$\sigma$$ is known, so $$Z$$: $$Z_{0.05} = 1.645$$.

The choice depends on whether $$\sigma$$ is known, not on the sample size. The t-value is larger because the t-distribution has thicker tails.

## Lec 26 — Ch 8: a t interval example, hypothesis tests about μ, and Type I and Type II errors (prepared 2026-11-18 from the after-class deck, logged the same day with the recording and his notes; Canvas calls it Lecture 27; numbers changed)

### Q: A sample of $$n = 25$$ one-bedroom apartments from a Normal population has $$\bar{x} = 840$$ dollars and $$s = 120$$ dollars; $$\sigma$$ is unknown. Find the 95% confidence interval for the mean rent and interpret it. Use $$t_{0.025, 24} = 2.064$$.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 26  **Type:** apply  **Id:** f51e4438
**A:** Key:
1. Use $$\bar{x} \pm t_{0.025, 24} \frac{s}{\sqrt{n}}$$ with $$840 \pm 2.064 \times \frac{120}{\sqrt{25}}$$.
2. The standard error is $$24$$, so the margin of error is $$49.536$$.
3. The interval is $$(790.464, 889.536)$$ dollars.
4. We are 95% confident that the true mean rent is between about 790 and 890 dollars.

This is the deck's studio-apartment example with the numbers changed. The degrees of freedom are $$n - 1 = 24$$.

### Q: In a hypothesis test, what does the null hypothesis state, what does the alternative state, and which one holds the equality?
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** recall  **Id:** fbe0244d
**A:** Key:
1. The null $$H_0$$ is a tentative assumption about the parameter; the alternative $$H_a$$ is its opposite and is what the test tries to establish.
2. The equality part always goes in $$H_0$$.

The hypotheses are written before the data are seen.

### Q: A maker claims its batteries last more than 10 hours on average, and a test is run to establish the claim. Write $$H_0$$ and $$H_a$$, and name the kind of test.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** 849c7305
**A:** Key:
1. $$H_0: \mu \le 10$$ against $$H_a: \mu > 10$$.
2. It is a one-tailed, upper-tail test.

The claim to establish goes in $$H_a$$, and the equality stays in $$H_0$$.

### Q: Name the three forms a hypothesis test about $$\mu$$ can take, with each pair of hypotheses.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** recall  **Id:** 31416617
**A:** Parts:
1. Lower-tail test: $$H_0: \mu \ge \mu_0$$ against $$H_a: \mu < \mu_0$$.
2. Upper-tail test: $$H_0: \mu \le \mu_0$$ against $$H_a: \mu > \mu_0$$.
3. Two-tailed test: $$H_0: \mu = \mu_0$$ against $$H_a: \mu \ne \mu_0$$.

The first two are one-tailed tests; $$\mu_0$$ is the hypothesised value.

### Q: Define the p-value.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** recall  **Id:** 4cc7e15e
**A:** Key:
1. The probability of a result as extreme as the one observed, or more extreme in the direction of $$H_a$$, assuming $$H_0$$ is true.

It describes how unusual the data would be if $$H_0$$ were true, so a small p-value is evidence against $$H_0$$.

### Q: A test gives a p-value of 0.032. State the decision (a) at $$\alpha = 0.05$$ and (b) at $$\alpha = 0.01$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** c16cf546
**A:** Parts:
1. (a) $$0.032 \le 0.05$$, so reject $$H_0$$; the result is statistically significant.
2. (b) $$0.032 > 0.01$$, so do not reject $$H_0$$.

The rule is to reject $$H_0$$ when the p-value is at most $$\alpha$$. Say "do not reject", never "accept".

### Q: Test $$H_0: \mu \le 50$$ against $$H_a: \mu > 50$$ at $$\alpha = 0.05$$ for a Normal population with $$\sigma$$ unknown, given $$n = 16$$, $$\bar{x} = 52.4$$ and $$s = 6$$. Use the critical value approach with $$t_{0.05, 15} = 1.753$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** 80ccfd90
**A:** Key:
1. Use $$t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}} = \frac{52.4 - 50}{6 / 4} = 1.6$$ with $$df = 15$$.
2. The rejection rule is to reject $$H_0$$ when $$t \ge 1.753$$.
3. $$1.6 < 1.753$$, so do not reject $$H_0$$: the data do not show the mean is above 50.

The statistic uses $$\mu_0$$ because it is built assuming $$H_0$$ is true, and $$s$$ with $$t_{n-1}$$ because $$\sigma$$ is unknown.

### Q: Give the rejection rule for a Z test at $$\alpha = 0.05$$ that is (a) two-tailed and (b) lower-tail.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** cf25a8fa
**A:** Parts:
1. (a) Reject $$H_0$$ when $$Z \le -1.96$$ or $$Z \ge 1.96$$, with 0.025 in each tail.
2. (b) Reject $$H_0$$ when $$Z \le -1.645$$, with all 0.05 in the lower tail.

### Q: List the steps of a hypothesis test by the p-value approach.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** recall  **Id:** 0c4e3542
**A:** Parts:
1. Write $$H_0$$ and $$H_a$$, then choose the significance level $$\alpha$$.
2. Collect the data and compute the test statistic.
3. Use the test statistic to compute the p-value.
4. Reject $$H_0$$ if the p-value is at most $$\alpha$$.
5. State the conclusion in context.

The critical value approach shares the first two points, then uses $$\alpha$$ to find the critical value and rejection rule, and compares the test statistic with that rule.

### Q: Define a Type I error and a Type II error, and give the symbol for the probability of each.
**Topic:** 5l–m Type I and Type II errors  **Lec:** 26  **Type:** recall  **Id:** 0faf9437
**A:** Parts:
1. Type I error: rejecting $$H_0$$ when $$H_0$$ is true, with probability $$\alpha$$.
2. Type II error: not rejecting $$H_0$$ when $$H_0$$ is false, with probability $$\beta$$.

A good test rarely makes either error.

### Q: A bottler tests $$H_0: \mu \ge 500$$ ml against $$H_a: \mu < 500$$ ml to decide whether its bottles are underfilled. Describe a Type I error and a Type II error in this context.
**Topic:** 5l–m Type I and Type II errors  **Lec:** 26  **Type:** apply  **Id:** 5e7b8b8e
**A:** Parts:
1. Type I: concluding the bottles are underfilled (mean below 500 ml) when the mean is really at least 500 ml.
2. Type II: not concluding they are underfilled when the mean really is below 500 ml.

Name the decision and the true state of $$H_0$$ in the words of the problem; bare definitions earn less on the exam.

### Q: A 95% confidence interval for $$\mu$$ is $$(1840, 1910)$$. Which statement gives the meaning of 95% confidence? (A) 95% of the population's values fall in $$(1840, 1910)$$. (B) In repeated sampling, $$\mu$$ would fall in $$(1840, 1910)$$ 95% of the time. (C) 95% of the sample's values fall in $$(1840, 1910)$$. (D) In repeated sampling, 95% of the intervals built this way would contain $$\mu$$. Choose one, and say why B is wrong.
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** 26  **Type:** apply  **Id:** 1796db47
**A:** Key:
1. D.
2. B is wrong because $$\mu$$ is a fixed number; it is the interval, not $$\mu$$, that changes from sample to sample.

A and C describe observations, but a confidence interval is about the parameter. The 95% describes the method: about 95 of every 100 intervals built from repeated samples contain $$\mu$$. This was an iClicker question in class; 59% chose D, and most of the rest chose B.

### Q: A simple random sample of 64 granola bars has a mean weight of 42 g, and the population standard deviation is unknown. A 95% confidence interval for the mean weight is based on which model? (A) the standard Normal model (B) t with 64 degrees of freedom (C) t with 63 degrees of freedom (D) none can be named without $$s$$. Choose the best answer and say why.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 26  **Type:** apply  **Id:** a6e8cf4e
**A:** Key:
1. C, t with 63 degrees of freedom.
2. $$\sigma$$ is unknown, so $$s$$ replaces it, and that gives t with $$n - 1 = 63$$ degrees of freedom.

A is only an approximation, valid because $$n$$ is large; when one answer must be chosen, choose the exact model. D is wrong because the question asks for the model, and $$s$$ can always be computed from a random sample. This was an iClicker question in class with $$n = 100$$; 72% chose t with 99 degrees of freedom.

### Q: Which pair of hypotheses tests whether the average time a coffee order takes is less than 4 minutes? (A) $$H_0: \bar{x} \ge 4$$, $$H_a: \bar{x} < 4$$ (B) $$H_0: \bar{x} < 4$$, $$H_a: \bar{x} \ge 4$$ (C) $$H_0: \mu \ge 4$$, $$H_a: \mu < 4$$ (D) $$H_0: \mu < 4$$, $$H_a: \mu \ge 4$$. Choose one, and say why A and B are ruled out.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** 14be73a0
**A:** Key:
1. C.
2. A and B are about $$\bar{x}$$, but hypotheses are about the population parameter $$\mu$$; the sample mean is already known from the data.

"Less than 4" is what the test tries to establish, so it goes in $$H_a$$, and the equality stays with $$H_0$$. D swaps the two. This was an iClicker question in class.

### Q: Two tests of the same $$H_0$$ give p-values of 0.30 and 0.0005. For each, say how unusual the data would be if $$H_0$$ were true, and give the decision at $$\alpha = 0.05$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 26  **Type:** apply  **Id:** d1d15a82
**A:** Parts:
1. 0.30: data like these would turn up about 3 times in 10 if $$H_0$$ were true, which is not unusual, so do not reject $$H_0$$.
2. 0.0005: data this extreme would almost never turn up if $$H_0$$ were true, so reject $$H_0$$; the result is statistically significant.

The p-value measures how unusual the sample is under $$H_0$$. The smaller it is, the stronger the evidence against $$H_0$$, and the cut-off is $$\alpha$$.

## WeBWorK 8 — Ch 8 (open by Nov 21, due Fri Nov 27; banked 2026-11-21, numbers changed)

### Q: WeBWorK-style. A random sample of 1600 voters is polled and $$X$$ is the number who support a proposal. The estimator used is $$\hat{p} = \frac{X + \sqrt{1600}/2}{1600}$$. What is the bias of $$\hat{p}$$ as an estimator of the true proportion $$p$$?
**Topic:** 5b–d Point and interval estimation and unbiased estimators  **Lec:** WW8  **Type:** apply  **Id:** 2b930f51
**A:** Key:
1. Bias is $$E(\hat{p}) - p = \frac{20}{1600} = \frac{1}{80}$$.

$$E(X) = np$$, so $$\frac{X}{1600}$$ alone is unbiased and only the added constant is left.

$$
\begin{aligned}
E(\hat{p}) &= \frac{E(X) + 20}{1600} \\
&= \frac{1600p + 20}{1600} \\
&= p + \frac{1}{80}
\end{aligned}
$$

In general the added $$\frac{\sqrt{n}}{2}$$ gives bias $$\frac{1}{2\sqrt{n}}$$, which shrinks as $$n$$ grows. The trap is answering 0 because $$\frac{X}{n}$$ alone is unbiased.

### Q: WeBWorK-style. Vehicle speeds on a bridge are Normal. A sample of 25 vehicles has mean 88.40 km/h and sample standard deviation 5.20 km/h. (a) How many degrees of freedom does the t distribution have? (b) Give the 95% confidence interval for the mean speed. (c) At the 5% level, what do you conclude about $$H_0: \mu = 80$$, and why? (d) What does lowering the significance level do to the Type I error probability?
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** WW8  **Type:** apply  **Id:** 936aac66
**A:** Key:
1. (b) $$88.40 \pm t_{0.025, 24} \times \frac{5.20}{\sqrt{25}} = 88.40 \pm 2.064 \times 1.04$$.
2. (a) $$df = n - 1 = 24$$.
3. (b) The interval is $$(86.25, 90.55)$$.
4. (c) Reject $$H_0$$, because 80 is not in the 95% interval.
5. (d) It decreases the Type I error probability.

$$
\begin{aligned}
SE &= \frac{5.20}{5} = 1.04 \\
ME &= 2.064 \times 1.04 \\
&= 2.147
\end{aligned}
$$

A two-sided test at level $$\alpha$$ rejects exactly when the hypothesised mean falls outside the $$(1 - \alpha)$$ interval. Lowering $$\alpha$$ also raises the Type II probability. The traps are rejecting because the sample mean is not 80, and thinking a smaller $$\alpha$$ leaves Type II unchanged.

### Q: WeBWorK-style. Two tire brands are compared on mileage before uneven wear, assumed Normal with equal variances. Brand A: 12 cars, mean 24.10, variance 6.00. Brand B: 10 cars, mean 22.30, variance 5.00 (thousands of miles). (a) Find the pooled variance. (b) Give the 95% confidence interval for $$\mu_A - \mu_B$$. (c) At $$\alpha = 0.05$$, do you reject $$H_0: \mu_A = \mu_B$$, and why?
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** WW8  **Type:** apply  **Id:** 0e19ae29
**A:** Key:
1. (b) $$1.80 \pm t_{0.025, 20} \times s_p \sqrt{\frac{1}{12} + \frac{1}{10}}$$ with $$df = 12 + 10 - 2 = 20$$.
2. (a) $$s_p^2 = \frac{11 \times 6.00 + 9 \times 5.00}{20} = 5.55$$.
3. (b) $$SE = 1.009$$, so the interval is $$1.80 \pm 2.086 \times 1.009 = (-0.30, 3.90)$$.
4. (c) Do not reject $$H_0$$, because 0 is inside the interval.

$$
\begin{aligned}
s_p^2 &= \frac{66 + 45}{20} \\
&= 5.55 \\
SE &= \sqrt{5.55 \times 0.1833} \\
&= 1.009 \\
ME &= 2.086 \times 1.009 \\
&= 2.104
\end{aligned}
$$

The pooled variance weights each sample variance by its degrees of freedom, $$n - 1$$. The trap is checking whether the observed difference is inside the interval: it always is. The question is whether 0 is.

### Q: WeBWorK-style. A test's significance level is changed from 0.05 to 0.01. Which of these happen? (A) The probability that $$H_0$$ is true changes from 0.05 to 0.01. (B) It becomes harder to reject $$H_0$$. (C) It becomes easier to prove $$H_0$$ true. (D) The Type II error probability changes from 0.05 to 0.01. (E) The Type I error probability changes from 0.05 to 0.01.
**Topic:** 5l–m Type I and Type II errors  **Lec:** WW8  **Type:** apply  **Id:** c140313e
**A:** Parts:
1. B is true: a smaller $$\alpha$$ makes rejection harder.
2. E is true: $$\alpha$$ is the Type I error probability.

A, C and D are false. $$\alpha$$ is not the probability that $$H_0$$ is true, a test never proves $$H_0$$, and $$\beta$$ is not set by $$\alpha$$ (it rises when $$\alpha$$ falls).

## WeBWorK 9 — Ch 10: one-way ANOVA (open by Nov 28, due Thu Dec 3; banked 2026-11-28, numbers changed)

### Q: WeBWorK-style. A store shelves a brand of tea at a low, middle or top shelf, one height per day at random, and records daily sales. For a one-way ANOVA on these data, say true or false for each: (i) we must assume the three sample means are equal; (ii) we must assume each height's daily sales come from a Normal distribution; (iii) we must assume the daily sales within one height are independent; (iv) we must assume the three sample standard deviations are independent; (v) we must assume the sales for different heights are independent.
**Topic:** 7b ANOVA modelling assumptions  **Lec:** WW9  **Type:** apply  **Id:** 5e4550d0
**A:** Parts:
1. (i) False.
2. (ii) True.
3. (iii) True.
4. (iv) False.
5. (v) True.

The model assumes independent observations, a Normal population in each group and a common variance $$\sigma^2$$. Equal means is what the test checks, and only for the population means, as $$H_0$$; it is never an assumption. Nothing in the model is about the sample standard deviations being independent; the variance assumption is that the population variances are equal.

## Lec 27 — Ch 8: Type I and Type II errors, power, and a Z test worked in full (prepared 2026-11-28 from the after-class deck; Canvas calls it Lecture 28; numbers changed)

### Q: A report on a hypothesis test says "we accept $$H_0$$". Give the correct wording, and say why "accept" is avoided.
**Topic:** 5l–m Type I and Type II errors  **Lec:** 27  **Type:** recall  **Id:** 08d24230
**A:** Key:
1. "Do not reject $$H_0$$."
2. "Accept" claims $$H_0$$ is true, which is a Type II error whenever $$H_0$$ is false, and its probability $$\beta$$ is not under the tester's control.

Not rejecting only means the sample was not strong enough evidence against $$H_0$$.

### Q: A test of $$H_0: \mu = 40$$ against $$H_a: \mu > 40$$ uses $$\alpha = 0.01$$. Suppose $$\mu$$ really is 40 and the test is run on many independent samples. About what percent of the tests reject $$H_0$$, and what kind of error is each of those rejections?
**Topic:** 5l–m Type I and Type II errors  **Lec:** 27  **Type:** apply  **Id:** 15c7df72
**A:** Key:
1. About 1% of the tests.
2. Each one is a Type I error, rejecting a true $$H_0$$.

The significance level is the probability of a Type I error, so $$\alpha = 0.01$$ means a true $$H_0$$ is wrongly rejected 1% of the time.

### Q: Define the power of a test, and give its formula in terms of $$\beta$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** recall  **Id:** aa6528b8
**A:** Key:
1. Power is the probability of rejecting $$H_0$$ when $$H_0$$ is false.
2. $$\text{power} = 1 - \beta$$.

Power and $$\beta$$ split the case "$$H_0$$ is false" into rejecting, which is correct, and not rejecting, which is the Type II error. A good test has large power.

### Q: True or false, and say why: once $$\alpha$$ is chosen, the probability of a Type II error is fixed.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** critique  **Id:** 9863d419
**A:** Key:
1. False.
2. $$\beta$$ also depends on the sample size and on the effect size, the distance between the value in $$H_0$$ and the true value.

The tester sets $$\alpha$$ directly. $$\beta$$ is harder to control, because it changes with all three.

### Q: With everything else held fixed, say whether the power of a test rises or falls when (a) the sample size increases, (b) $$\alpha$$ is lowered from 0.05 to 0.01, (c) the true mean is farther from the value in $$H_0$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** apply  **Id:** 29412a9f
**A:** Parts:
1. (a) Power rises.
2. (b) Power falls.
3. (c) Power rises.

$$\beta$$ moves the opposite way each time, because power is $$1 - \beta$$. A larger sample shrinks the standard error, a smaller $$\alpha$$ pushes the cut-off farther out, and a larger effect size moves the true distribution away from the cut-off.

### Q: A packing line is re-tooled only if its mean fill is more than 500 g. A random sample of 64 packs has a mean of 507 g, and fills are Normal with known $$\sigma = 24$$ g. State the hypotheses, compute the test statistic and give the decision at $$\alpha = 0.05$$, using $$Z_{0.05} = 1.645$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 27  **Type:** apply  **Id:** 27a3c917
**A:** Key:
1. $$Z = \frac{507 - 500}{24 / \sqrt{64}} = \frac{7}{3} = 2.33$$.
2. $$H_0: \mu \le 500$$ against $$H_a: \mu > 500$$.
3. $$2.33 > 1.645$$, so reject $$H_0$$: the mean fill is more than 500 g.

"More than 500" is what the test tries to establish, so it is the alternative, and the test is upper-tail. $$\sigma$$ is known, so the statistic is Z.

### Q: An upper-tail Z test of $$H_0: \mu \le 500$$ against $$H_a: \mu > 500$$ gives $$Z = 2.33$$. Find the p-value, and give the decision at $$\alpha = 0.05$$ and at $$\alpha = 0.005$$. The table gives $$P(Z \le 2.33) = 0.9901$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 27  **Type:** apply  **Id:** 2e869da2
**A:** Key:
1. The p-value is $$P(Z \ge 2.33) = 1 - 0.9901 = 0.0099$$.
2. At $$\alpha = 0.05$$: $$0.0099 < 0.05$$, so reject $$H_0$$.
3. At $$\alpha = 0.005$$: $$0.0099 > 0.005$$, so do not reject $$H_0$$.

For an upper-tail test the p-value is the area above the observed statistic. The same data can reject at one significance level and not at a smaller one.

### Q: A test of $$H_0: \mu \le 500$$ against $$H_a: \mu > 500$$ at $$\alpha = 0.05$$ uses $$n = 64$$ and known $$\sigma = 24$$. Write the rejection region in terms of the sample mean $$\bar{x}$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** apply  **Id:** e6f07548
**A:** Key:
1. Solve $$\frac{\bar{x} - 500}{24 / \sqrt{64}} > 1.645$$ for $$\bar{x}$$.
2. $$\bar{x} > 500 + 1.645 \times 3 = 504.94$$.

The cut-off is built from the value in $$H_0$$, because the rejection rule is set assuming $$H_0$$ is true. This is the first step of every $$\beta$$ or power calculation.

### Q: A test rejects $$H_0: \mu \le 500$$ when $$\bar{x} > 504.94$$. The standard error of $$\bar{x}$$ is 3. Find the probability of a Type II error and the power when the true mean is 510. The table gives $$P(Z < -1.69) = 0.0455$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** apply  **Id:** d8fa20fe
**A:** Key:
1. $$\beta = P(\bar{x} < 504.94 \mid \mu = 510) = P\left(Z < \frac{504.94 - 510}{3}\right) = P(Z < -1.69)$$.
2. $$\beta = 0.0455$$.
3. The power is $$1 - 0.0455 = 0.9545$$.

A Type II error is not rejecting, which means landing below the cut-off. Standardise with the true mean, 510, not with the 500 from $$H_0$$.

## Lec 28 — Ch 8: a two-tailed t test done three ways, and the clicker review (prepared 2026-11-28 from the after-class deck and the clicker file; Canvas calls it Lecture 29; numbers changed)

### Q: A filling machine should put a mean of 250 ml in each bottle. A random sample of 9 bottles from a Normal population has $$\bar{x} = 243.4$$ ml and $$s = 8.1$$ ml. State the hypotheses and test whether the requirement is met at $$\alpha = 0.05$$, using $$t_{0.025, 8} = 2.306$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 28  **Type:** apply  **Id:** 5c00dd13
**A:** Key:
1. $$t = \frac{243.4 - 250}{8.1 / \sqrt{9}} = \frac{-6.6}{2.7} = -2.444$$ with $$df = 8$$.
2. $$H_0: \mu = 250$$ against $$H_a: \mu \ne 250$$.
3. $$|-2.444| > 2.306$$, so reject $$H_0$$: the requirement is not met.

The requirement is one exact value that can be missed on either side, so the test is two-tailed and each tail gets $$\frac{\alpha}{2} = 0.025$$.

### Q: A random sample of 9 bottles from a Normal population has $$\bar{x} = 243.4$$ ml and $$s = 8.1$$ ml. Find the 95% confidence interval for $$\mu$$ with $$t_{0.025, 8} = 2.306$$, and use it to test $$H_0: \mu = 250$$ against $$H_a: \mu \ne 250$$ at $$\alpha = 0.05$$.
**Topic:** 5j Confidence intervals and two-tailed tests  **Lec:** 28  **Type:** apply  **Id:** 0ed1d6ad
**A:** Key:
1. $$243.4 \pm 2.306 \times \frac{8.1}{\sqrt{9}} = 243.4 \pm 6.23 = (237.17, 249.63)$$.
2. 250 is outside the interval, so reject $$H_0$$.

The 95% interval holds every value of $$\mu_0$$ that a two-tailed test at $$\alpha = 0.05$$ would not reject, so a value outside it is rejected.

### Q: A two-tailed t test with 8 degrees of freedom gives $$t = -2.444$$. The table row for 8 degrees of freedom has $$t_{0.025} = 2.306$$ and $$t_{0.01} = 2.896$$. Bracket the p-value, and give the decision at $$\alpha = 0.05$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 28  **Type:** apply  **Id:** ef7ad6cc
**A:** Key:
1. The one-tail area is between 0.01 and 0.025, so the p-value, which is twice that, is between 0.02 and 0.05.
2. The p-value is below 0.05, so reject $$H_0$$.

2.444 lies between 2.306 and 2.896, so the area beyond it lies between their tail areas. A two-tailed p-value doubles the one-tail area. The t table cannot give the exact value, only a bracket.

### Q: State the rule for testing $$H_0: \mu = \mu_0$$ against $$H_a: \mu \ne \mu_0$$ at level $$\alpha$$ with a confidence interval, and say which confidence level matches $$\alpha = 0.01$$.
**Topic:** 5j Confidence intervals and two-tailed tests  **Lec:** 28  **Type:** recall  **Id:** bf28b2a8
**A:** Key:
1. Reject $$H_0$$ when the $$(1 - \alpha)100\%$$ confidence interval for $$\mu$$ does not include $$\mu_0$$.
2. The 99% interval.

### Q: A 99% confidence interval for a population mean is $$(40, 46)$$. Based on the same data, would a two-sided test reject $$H_0: \mu = 47$$ (a) at $$\alpha = 0.01$$ and (b) at $$\alpha = 0.05$$? Say why for each.
**Topic:** 5j Confidence intervals and two-tailed tests  **Lec:** 28  **Type:** apply  **Id:** 75acb2f2
**A:** Parts:
1. (a) Yes: 47 is outside the 99% interval, which matches a two-sided test at $$\alpha = 0.01$$.
2. (b) Yes: rejecting at 0.01 means the p-value is at most 0.01, which is also below 0.05.

Another way to see (b): the 95% interval is narrower than the 99% interval, so 47 is outside it too. Both were clicker questions in class.

### Q: A 95% confidence interval for $$\mu$$ is $$(40, 46)$$. Based on the same data, can you tell whether a two-sided test of $$H_0: \mu = 47$$ rejects at $$\alpha = 0.01$$? Answer yes, no or cannot tell, and say why.
**Topic:** 5j Confidence intervals and two-tailed tests  **Lec:** 28  **Type:** critique  **Id:** 35fea86c
**A:** Key:
1. Cannot tell.
2. The matching interval is the 99% one, which is wider than $$(40, 46)$$ and might or might not include 47.

A value outside the 95% interval is rejected at 0.05 only. The rule carries over to a larger $$\alpha$$, never to a smaller one.

### Q: For a test of $$H_0: \mu \le 30$$ against $$H_a: \mu > 30$$, classify each outcome as a correct decision, a Type I error or a Type II error: (a) the test rejects $$H_0$$ and the true mean is 34; (b) the test rejects $$H_0$$ and the true mean is 29; (c) the test does not reject $$H_0$$ and the true mean is 33.
**Topic:** 5l–m Type I and Type II errors  **Lec:** 28  **Type:** apply  **Id:** 6984f9e3
**A:** Parts:
1. (a) Correct decision.
2. (b) Type I error.
3. (c) Type II error.

First decide whether $$H_0$$ is true for the given mean, then match it with the decision. In (a) $$H_0$$ is false and was rejected. In (b) $$H_0$$ is true and was rejected. In (c) $$H_0$$ is false and was kept.

### Q: A cereal box label lists a content weight of 500 g. A random sample of 64 boxes has a mean of 494 g, and $$\sigma = 16$$ g is known. To test whether the label is correct, (a) name the parameter of interest, (b) state the hypotheses, and (c) compute the test statistic.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 28  **Type:** apply  **Id:** 96cc2079
**A:** Parts:
1. (a) The mean content weight $$\mu$$ of all boxes of this cereal.
2. (b) $$H_0: \mu = 500$$ against $$H_a: \mu \ne 500$$.
3. (c) $$Z = \frac{494 - 500}{16 / \sqrt{64}} = \frac{-6}{2} = -3$$.

The parameter describes the population, so it is neither 500, a claimed value, nor 494, a sample statistic. Hypotheses are about the population mean, never about the sampled boxes. "Correct" can fail in either direction, so the test is two-tailed.

### Q: A two-tailed Z test of $$H_0: \mu = 500$$ gives $$Z = -3$$ and a p-value of 0.0027. Which conclusion is right at the 5% level? (A) Reject $$H_0$$. (B) Do not reject $$H_0$$. (C) We have proved that $$H_0$$ is false. (D) Both A and C. Choose one, and say why "proved" is wrong.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 28  **Type:** critique  **Id:** bb383554
**A:** Key:
1. A.
2. A test gives evidence against $$H_0$$ from one sample; the rejection could still be a Type I error, so nothing is proved.

This was a clicker question in class.

### Q: Test scores are believed to be Normal. Twelve randomly chosen students have a mean of 68 and an SD of 9. Which model gives the critical value for a confidence interval for the population mean? (A) The standard Normal. (B) t with 11 degrees of freedom. (C) t with 12 degrees of freedom. (D) None, because 12 is too small a sample. Choose one, and say why D is wrong.
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 28  **Type:** apply  **Id:** 9aea3f11
**A:** Key:
1. B.
2. The population is Normal, so the t interval is valid for any sample size.

The SD comes from the sample, so $$\sigma$$ is unknown and the model is t with $$n - 1 = 11$$ degrees of freedom. A large sample is only needed when the population is not Normal.

### Q: The sample standard deviation of a random sample is 12, and the standard error of the sample mean is 1.5. How many observations are in the sample?
**Topic:** 5k t-distribution and the confidence interval for μ with σ unknown  **Lec:** 28  **Type:** apply  **Id:** e428b553
**A:** Key:
1. $$\frac{s}{\sqrt{n}} = 1.5$$ gives $$\sqrt{n} = \frac{12}{1.5} = 8$$.
2. $$n = 64$$.

The standard error of the mean is the standard deviation divided by $$\sqrt{n}$$, so remember to square at the end.

## Lec 29 — Ch 8: comparing two means with a pooled variance (prepared 2026-11-28 from the after-class deck and the More Examples file; Canvas calls it Lecture 30; numbers changed)

### Q: List the four assumptions of the pooled two-sample t test.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** recall  **Id:** 188f8ab5
**A:** Parts:
1. A random sample is drawn from each population.
2. The sampled individuals are independent of each other.
3. Both populations are Normal, or both samples are large enough for the Central Limit Theorem.
4. The two populations have equal variances.

### Q: For the pooled two-sample t test, give the pooled variance, the test statistic and its degrees of freedom.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** recall  **Id:** 861a79f5
**A:** Parts:
1. $$s_p^2 = \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}$$.
2. $$t = \frac{(\bar{x}_1 - \bar{x}_2) - \Delta_0}{s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}$$.
3. $$df = n_1 + n_2 - 2$$.

$$\Delta_0$$ is the hypothesised difference, which is 0 when the question asks whether the means are equal. The confidence interval uses the same standard error and degrees of freedom: $$(\bar{x}_1 - \bar{x}_2) \pm t_{\alpha/2} \, s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}$$.

### Q: Sample 1 has $$n_1 = 6$$ and $$s_1^2 = 9$$. Sample 2 has $$n_2 = 11$$ and $$s_2^2 = 4$$. Find the pooled variance, and say which sample's variance it sits closer to and why.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** apply  **Id:** 048b6043
**A:** Key:
1. $$s_p^2 = \frac{5 \times 9 + 10 \times 4}{15} = \frac{85}{15} = 5.67$$.
2. It is closer to sample 2's variance, 4, because each variance is weighted by its degrees of freedom and sample 2 has 10 against 5.

The pooled variance always lies between the two sample variances. It is their plain average only when the sample sizes are equal.

### Q: Two glues are compared on bond strength, assumed Normal with equal variances. Glue A: 8 joints, mean 30.6. Glue B: 10 joints, mean 28.6. The pooled standard deviation is $$s_p = 2.4$$. Test $$H_0: \mu_A = \mu_B$$ against $$H_a: \mu_A \ne \mu_B$$ at $$\alpha = 0.05$$, using $$t_{0.025, 16} = 2.120$$.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** apply  **Id:** b8b6aa88
**A:** Key:
1. $$t = \frac{30.6 - 28.6}{2.4 \sqrt{\frac{1}{8} + \frac{1}{10}}} = \frac{2.0}{1.138} = 1.76$$ with $$df = 16$$.
2. $$|1.76| < 2.120$$, so do not reject $$H_0$$: there is no evidence that the mean bond strengths differ.

The degrees of freedom are $$8 + 10 - 2 = 16$$, and the two-tailed test puts 0.025 in each tail.

### Q: A pooled two-sample analysis gives a 95% confidence interval for $$\mu_A - \mu_B$$ of $$(0.8, 3.6)$$. (a) What does a two-tailed test of $$H_0: \mu_A = \mu_B$$ at $$\alpha = 0.05$$ decide, and why? (b) Which population has the larger mean?
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** apply  **Id:** 862cdfc0
**A:** Parts:
1. (a) Reject $$H_0$$, because the hypothesised difference 0 is outside the interval.
2. (b) Population A, because every value in the interval for $$\mu_A - \mu_B$$ is positive.

The interval rule from one-sample tests carries over: reject when the interval does not contain $$\Delta_0$$.

### Q: A new coating is claimed to raise mean hardness by more than 5 units over the old coating. With $$\mu_1$$ for the new coating and $$\mu_2$$ for the old, write $$H_0$$ and $$H_a$$, name the tail of the test, and give $$\Delta_0$$.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** apply  **Id:** 72bdc194
**A:** Key:
1. $$H_0: \mu_1 - \mu_2 \le 5$$ against $$H_a: \mu_1 - \mu_2 > 5$$.
2. It is a right-tailed test.
3. $$\Delta_0 = 5$$.

The claim to establish goes in $$H_a$$. $$\Delta_0$$ is the hypothesised difference, and it is subtracted in the numerator of the t statistic.

### Q: A student computes a 95% confidence interval for $$\mu_A - \mu_B$$ as $$(\bar{x}_A - \bar{x}_B) \pm s_p \sqrt{\frac{1}{n_A} + \frac{1}{n_B}}$$. What is missing, and is the student's interval too wide or too narrow?
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** critique  **Id:** 8989dc0e
**A:** Key:
1. The table value $$t_{\alpha/2, \, n_A + n_B - 2}$$ that multiplies the standard error.
2. Too narrow, because the t value for 95% is about 2 or more.

The margin of error is the table value times the standard error. The lecture's own brick example printed the interval this way, as $$1.2 \pm 0.33$$; the correct margin is $$2.12 \times 0.3295 = 0.70$$.

### Q: A cable's design strength is 1200. A sample of $$n = 12$$ cables from a Normal population has $$\bar{x} = 1164$$ and $$s = 60$$. At $$\alpha = 0.01$$, is there evidence that the true mean is below the design value? State the hypotheses and use $$t_{0.01, 11} = 2.718$$.
**Topic:** 5g–i Hypothesis tests about μ  **Lec:** 29  **Type:** apply  **Id:** 6e900efb
**A:** Key:
1. $$t = \frac{1164 - 1200}{60 / \sqrt{12}} = \frac{-36}{17.32} = -2.078$$ with $$df = 11$$.
2. $$H_0: \mu \ge 1200$$ against $$H_a: \mu < 1200$$.
3. $$-2.078$$ is not below $$-2.718$$, so do not reject $$H_0$$: the evidence is not strong enough at this level.

A lower-tail test rejects only when $$t \le -t_{\alpha, \, n-1}$$. The sample mean is below 1200, but with $$\alpha$$ this small the statistic is not extreme enough.

### Q: A test of $$H_0: \mu \le 10$$ against $$H_a: \mu > 10$$ at $$\alpha = 0.05$$ uses $$n = 49$$ and known $$\sigma = 2.1$$. (a) Find the rejection region for $$\bar{x}$$. (b) Find the power when $$\mu = 10.4$$. The table gives $$P(Z \le 0.31) = 0.6217$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 29  **Type:** apply  **Id:** a7d310b8
**A:** Key:
1. (a) The standard error is $$\frac{2.1}{7} = 0.3$$, so reject when $$\bar{x} \ge 10 + 1.645 \times 0.3 = 10.4935$$.
2. (b) The power is $$P(\bar{x} \ge 10.4935 \mid \mu = 10.4) = P\left(Z \ge \frac{10.4935 - 10.4}{0.3}\right) = P(Z \ge 0.31)$$.
3. (b) $$1 - 0.6217 = 0.3783$$.

Build the cut-off with the value in $$H_0$$, then find the chance of landing in the rejection region with the true mean. The power is low here because the true mean, 10.4, is below the cut-off.

### Q: A test of $$H_0: \mu \le 10$$ against $$H_a: \mu > 10$$ at $$\alpha = 0.05$$ with known $$\sigma = 2.1$$ has power 0.3783 at $$\mu = 10.4$$ when $$n = 49$$. Find the rejection region and the power at $$\mu = 10.4$$ when $$n = 196$$, and say what the larger sample does to $$\beta$$. The table gives $$P(Z \le 1.02) = 0.8461$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 29  **Type:** apply  **Id:** 629de4db
**A:** Key:
1. The standard error is $$\frac{2.1}{14} = 0.15$$, so reject when $$\bar{x} \ge 10 + 1.645 \times 0.15 = 10.2468$$.
2. The power is $$P\left(Z \ge \frac{10.2468 - 10.4}{0.15}\right) = P(Z \ge -1.02) = 0.8461$$.
3. The larger sample raises the power, so $$\beta$$ falls, from 0.6217 to 0.1539.

Four times the sample size halves the standard error. The cut-off moves closer to 10 and now sits below the true mean, with $$\alpha$$ unchanged at 0.05.

## Lec 30 — Ch 10: one-way ANOVA, from the hypotheses to the F test and the ANOVA table (prepared 2026-11-28 from the deck; Canvas calls it Lecture 31; numbers changed)

### Q: For each study, say whether one-way ANOVA is the method to use, and if not, why not: (a) mean fuel efficiency compared across five brands of gasoline; (b) mean sales compared between two websites; (c) whether exam score rises with hours studied, both measured as numbers; (d) mean bacterial growth compared across three sugar solutions.
**Topic:** 7a When one-way ANOVA fits and its hypotheses  **Lec:** 30  **Type:** apply  **Id:** f9c5b38d
**A:** Parts:
1. (a) Yes.
2. (b) No: with two groups the pooled two-sample t test is the method.
3. (c) No: the explanatory variable is quantitative, so this is regression.
4. (d) Yes.

One-way ANOVA compares the means of three or more groups. It needs a quantitative response and one categorical factor that defines the groups.

### Q: State $$H_0$$ and $$H_a$$ for a one-way ANOVA with $$k$$ groups, and say what rejecting $$H_0$$ does and does not tell you.
**Topic:** 7a When one-way ANOVA fits and its hypotheses  **Lec:** 30  **Type:** recall  **Id:** b475ef46
**A:** Key:
1. $$H_0: \mu_1 = \mu_2 = \cdots = \mu_k$$ against $$H_a$$: at least one of the means is different from the others.
2. Rejecting says at least two of the population means differ.
3. It does not say which means differ, or that all of them do.

The hypotheses are about the population means, never the sample means.

### Q: A lab measures the drying time of 6 panels painted with each of 3 brands of paint. Name the response, the factor, the number of levels $$k$$ and the total sample size $$n$$.
**Topic:** 7a When one-way ANOVA fits and its hypotheses  **Lec:** 30  **Type:** apply  **Id:** a0e778a4
**A:** Parts:
1. The response is drying time.
2. The factor is the brand of paint.
3. $$k = 3$$.
4. $$n = 18$$.

The response is the quantitative variable that is measured. The factor is the categorical variable that defines the groups, and its values are the levels or treatments.

### Q: Write the one-way ANOVA model equation, say what each of its two terms is, and say what is assumed about the random term.
**Topic:** 7b ANOVA modelling assumptions  **Lec:** 30  **Type:** recall  **Id:** ba70f1dc
**A:** Key:
1. $$Y_{ij} = \mu_i + \epsilon_{ij}$$.
2. $$\mu_i$$ is the unknown true mean of group $$i$$.
3. $$\epsilon_{ij}$$ is the random deviation of observation $$j$$ in group $$i$$ from that mean.
4. The $$\epsilon_{ij}$$ are independent $$N(0, \sigma^2)$$ with the same $$\sigma^2$$ in every group.

That one line carries all three assumptions: Normal responses, a common variance and independence.

### Q: ANOVA tests whether means are equal by comparing variation. Say what the between-group variation looks like, relative to the within-group variation, when $$H_0$$ is true and when $$H_0$$ is false.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** derive  **Id:** 9687bb21
**A:** Parts:
1. $$H_0$$ true: the sample means come from one sampling distribution, so they are close together and the between-group variation is small relative to the within-group variation.
2. $$H_0$$ false: the sample means come from different sampling distributions, so they are spread out and the between-group variation is large relative to the within-group variation.

The F ratio $$\frac{\text{MSTr}}{\text{MSE}}$$ puts this into one number. It is near 1 when $$H_0$$ is true and large when it is false, which is why the rejection region is the upper tail.

### Q: An ANOVA compares 5 groups with 8 observations in each. Give the degrees of freedom for treatments, for error and for the total.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** apply  **Id:** 17df1953
**A:** Parts:
1. Treatments: $$k - 1 = 4$$.
2. Error: $$n - k = 40 - 5 = 35$$.
3. Total: $$n - 1 = 39$$.

The degrees of freedom add up the same way the sums of squares do: $$4 + 35 = 39$$.

### Q: Four groups of 6 observations have sample standard deviations 1, 2, 2 and 3. Find SSE and MSE.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** apply  **Id:** 61d58417
**A:** Key:
1. $$\text{SSE} = \sum (n_i - 1) s_i^2 = 5(1 + 4 + 4 + 9) = 90$$.
2. $$\text{MSE} = \frac{90}{24 - 4} = 4.5$$.

Square the standard deviations first. MSE is the pooled variance from the two-sample test extended to four groups, and it estimates the common variance $$\sigma^2$$.

### Q: Define MSTr and MSE, and say what MSE estimates.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** recall  **Id:** 3ef5d775
**A:** Parts:
1. $$\text{MSTr} = \frac{\text{SSTr}}{k - 1}$$.
2. $$\text{MSE} = \frac{\text{SSE}}{n - k}$$.
3. MSE estimates the common within-group variance $$\sigma^2$$.

The test uses mean squares instead of sums of squares because SSE grows with the sample size and SSTr grows with the number of groups. Dividing by the degrees of freedom gives a statistic that works for any sample size and any number of groups.

### Q: A one-way ANOVA has $$k = 4$$ groups and $$n = 24$$ observations. Give the distribution of the test statistic under $$H_0$$, the rejection rule at $$\alpha = 0.05$$ using $$F_{3, 20, 0.05} = 3.10$$, and the tail the rejection region is in.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** apply  **Id:** c5d182e6
**A:** Key:
1. $$F = \frac{\text{MSTr}}{\text{MSE}}$$ follows the F distribution with $$(3, 20)$$ degrees of freedom.
2. Reject $$H_0$$ when $$F_{\text{obs}} \ge 3.10$$.
3. The upper tail only.

The numerator degrees of freedom are $$k - 1$$ and the denominator degrees of freedom are $$n - k$$. The F distribution is not symmetric and takes only positive values.

### Q: True or false, and say why: in a one-way ANOVA, SSE can be larger than SST.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** critique  **Id:** 80faa9c6
**A:** Key:
1. False.
2. $$\text{SST} = \text{SSTr} + \text{SSE}$$, and SSTr is a sum of squares, so it is never negative.

An SSE above SST in a table means an arithmetic slip, usually a wrong correction term.

## Lec 31 — Ch 10: ANOVA examples, ANOVA in R, and multiple comparisons (prepared 2026-11-28 from the after-class deck, before the Nov 30 class; Canvas calls it Lecture 32; numbers changed)

### Q: An ANOVA on four groups rejects $$H_0$$ at $$\alpha = 0.05$$. (a) What does the ANOVA not tell you? (b) What method comes next? (c) With the Bonferroni correction, at what significance level is each pairwise test run?
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** apply  **Id:** 58020589
**A:** Parts:
1. (a) Which groups differ.
2. (b) Multiple comparisons: a set of pairwise t tests done after the ANOVA.
3. (c) Four groups make 6 pairs, so each test runs at $$\frac{0.05}{6} = 0.0083$$.

With $$k$$ groups there are $$\frac{k(k - 1)}{2}$$ pairs. The instructor's suggested-problems list says to skip multiple comparisons of treatment means, so the slides' idea is what to know.

### Q: After an ANOVA, pairwise t tests compare the groups two at a time. (a) Which variance estimate do those t tests use? (b) Why is a correction needed when several tests are run? (c) What does the Bonferroni correction guarantee?
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** recall  **Id:** 81225547
**A:** Parts:
1. (a) The within-group mean square, MSE, as the pooled variance.
2. (b) Every test can make a Type I error, so the chance of at least one across several tests grows above $$\alpha$$.
3. (c) Running each of $$h$$ tests at $$\frac{\alpha}{h}$$ keeps the chance of at least one Type I error at no more than $$\alpha$$.

### Q: An ANOVA with $$(3, 20)$$ degrees of freedom gives $$F_{\text{obs}} = 9.7$$. The F table gives $$F_{3, 20, 0.05} = 3.10$$, $$F_{3, 20, 0.01} = 4.94$$ and $$F_{3, 20, 0.001} = 8.10$$. What can you say about the p-value, and what is the decision at $$\alpha = 0.01$$?
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** apply  **Id:** 91689296
**A:** Key:
1. The p-value is below 0.001, because 9.7 is beyond 8.10.
2. Reject $$H_0$$ at $$\alpha = 0.01$$.

The F table gives critical values for a few tail areas only, so a p-value is bracketed, not computed. An $$F_{\text{obs}}$$ of 4.0 would give a p-value between 0.01 and 0.05.

### Q: R's summary of a one-way ANOVA prints a row `machine` with Df 3 and Sum Sq 84.0, and a row `Residuals` with Df 16 and Sum Sq 64.0. (a) How many machines and how many observations were there? (b) Find both Mean Sq values and the F value. (c) Give the decision at $$\alpha = 0.05$$, using $$F_{3, 16, 0.05} = 3.24$$.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** apply  **Id:** 5d0295bc
**A:** Parts:
1. (a) $$k = 3 + 1 = 4$$ machines and $$n = 16 + 4 = 20$$ observations.
2. (b) Mean Sq is $$\frac{84.0}{3} = 28.0$$ for machine and $$\frac{64.0}{16} = 4.0$$ for Residuals, so $$F = \frac{28.0}{4.0} = 7.0$$.
3. (c) $$7.0 > 3.24$$, so reject $$H_0$$: at least one machine's mean differs.

R names the treatment row after the factor and calls the error row Residuals. The final has no R coding, but it can ask about output like this. R also prints the p-value, in a column headed `Pr(>F)`.

### Q: Which formulas give SSTr and SSE when a question gives (a) the group means, the grand mean and the group standard deviations, and (b) the group totals, the grand total and the sum of all the squared observations?
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** recall  **Id:** 7d1e83fd
**A:** Parts:
1. (a) $$\text{SSTr} = \sum n_i (\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2$$ and $$\text{SSE} = \sum (n_i - 1) s_i^2$$.
2. (b) $$\text{SSTr} = \sum \frac{y_{i\cdot}^2}{n_i} - \frac{y_{\cdot\cdot}^2}{n}$$, $$\text{SST} = \sum \sum y_{ij}^2 - \frac{y_{\cdot\cdot}^2}{n}$$ and $$\text{SSE} = \text{SST} - \text{SSTr}$$.

Both forms in (b) subtract the same correction term, the grand total squared over $$n$$. The two worked examples in the lecture use one route each.

## Lec 32 — Ch 11 and 2: scatter plots, covariance and correlation (prepared 2026-12-02 from the deck, before the recording was posted; Canvas calls it Lecture 33; numbers changed)

### Q: For each pair, name the explanatory variable and the response variable: (a) the amount of fertilizer put on a field and the crop yield, (b) a driver's blood alcohol level and the number of drinks they had, (c) the hours a phone's screen is on and the battery used.
**Topic:** 8a Scatter plots, explanatory and response variables, and correlation versus causation  **Lec:** 32  **Type:** apply  **Id:** 330b7691
**A:** Parts:
1. (a) Fertilizer is explanatory and crop yield is the response.
2. (b) The number of drinks is explanatory and blood alcohol level is the response.
3. (c) Screen-on hours is explanatory and battery used is the response.

The explanatory variable $$x$$ is the one fixed or chosen, and the response $$Y$$ is the one that is random for a given $$x$$. Ask which one could explain the other. The explanatory variable goes on the horizontal axis of the scatter plot.

### Q: Would you expect a positive association, a negative association or none between: (a) the age of a laptop and its resale price, (b) the age of a bicycle and the total distance it has been ridden, (c) a student's shoe size and their exam score?
**Topic:** 8a Scatter plots, explanatory and response variables, and correlation versus causation  **Lec:** 32  **Type:** apply  **Id:** 828b369e
**A:** Parts:
1. (a) Negative: older laptops sell for less.
2. (b) Positive: older bikes have usually been ridden further.
3. (c) None: shoe size has nothing to do with exam scores.

The deck's version used a car's age against its odometer mileage (positive) and against its resale value (negative). Positive means high values go with high values; negative means high values of one go with low values of the other.

### Q: Name the four features you describe when you read a scatter plot.
**Topic:** 8a Scatter plots, explanatory and response variables, and correlation versus causation  **Lec:** 32  **Type:** recall  **Id:** af685b38
**A:** Parts:
1. Direction: positive, negative or none.
2. Form: linear, curved or no clear form.
3. Strength: strong, weak or none.
4. Outliers: points far from the pattern.

A strong curved pattern can have a correlation near 0, which is why form is read from the plot and not from $$r$$.

### Q: A sample of $$n = 5$$ pairs has $$\bar{x} = 4$$, $$\bar{y} = 10$$, $$\sum x_i y_i = 216$$, $$s_x = 2$$ and $$s_y = 3$$. Find the sample covariance and the correlation coefficient.
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** apply  **Id:** 4490ae32
**A:** Key:
1. Covariance by the shortcut: $$\frac{216 - 5 \times 4 \times 10}{5 - 1} = \frac{16}{4} = 4$$.
2. Correlation: $$r = \frac{4}{2 \times 3} = 0.667$$.

$$
\begin{aligned}
\operatorname{cov}(x, y) &= \frac{\sum x_i y_i - n\bar{x}\bar{y}}{n - 1} \\
r &= \frac{\operatorname{cov}(x, y)}{s_x s_y}
\end{aligned}
$$

A correlation of 0.667 is a moderately strong positive linear association. Forgetting to subtract $$n\bar{x}\bar{y}$$ gives a covariance of 54 and an impossible $$r$$ of 9, which is a sign of the slip.

### Q: Heights are recorded in centimetres and weights in kilograms, and $$\operatorname{cov}(x, y) = 120$$ with $$r = 0.62$$. The heights are converted to metres. What happens to (a) the covariance and (b) the correlation, and why?
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** apply  **Id:** 5b52f41c
**A:** Parts:
1. (a) The covariance is divided by 100, to 1.2, because it carries the units of $$x$$ times $$y$$.
2. (b) The correlation stays 0.62, because $$r$$ has no units.

Dividing every $$x$$ by 100 divides each $$x_i - \bar{x}$$ by 100, so the covariance shrinks by 100. It also divides $$s_x$$ by 100, so in $$r = \frac{\operatorname{cov}}{s_x s_y}$$ the two cancel. This is why the size of a covariance says little about strength.

### Q: True or false, and justify each: (a) swapping which variable is the response changes $$r$$; (b) one outlying point can change $$r$$ a lot; (c) $$r = 1.3$$ means a very strong positive relationship.
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** apply  **Id:** fe604c0d
**A:** Parts:
1. (a) False: $$r$$ is the same whichever variable is the response.
2. (b) True: $$r$$ is not resistant to outliers.
3. (c) False: $$r$$ always lies between $$-1$$ and $$1$$, so 1.3 is an arithmetic error.

The formula is symmetric in $$x$$ and $$y$$, which is why swapping them changes nothing. An outlier far from the pattern can pull $$r$$ toward 0 or create a correlation that the other points do not have.

### Q: A scatter plot of crop yield against temperature forms a clear upside-down U: yield rises up to 25°C and falls after. The correlation is $$r = 0.03$$. A student concludes that temperature and yield are unrelated. Is the student right? Explain.
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** critique  **Id:** 65915434
**A:** Key:
1. No: there is a strong relationship, but it is curved, not linear.
2. $$r$$ measures only linear association, so it is near 0 for a U shape.

The rising half gives positive products and the falling half negative ones, so they cancel in the covariance. Always look at the plot: correlation does not describe curved relationships, however strong they are.

### Q: Over one summer, the daily number of ice creams sold at a beach and the daily number of swimmers rescued have a strong positive correlation. (a) Does selling ice cream cause more rescues? (b) Name a lurking variable that could explain the pattern. (c) What kind of study could show causation?
**Topic:** 8a Scatter plots, explanatory and response variables, and correlation versus causation  **Lec:** 32  **Type:** apply  **Id:** 97ed4b0c
**A:** Parts:
1. (a) No: correlation does not show causation.
2. (b) The temperature, or how busy the beach is: hot days bring more ice cream sales and more swimmers.
3. (c) An appropriately designed experiment, not an observational study.

A lurking variable is a usually unobserved variable that influences the association between the variables of interest. The deck's version: the number of firefighters at a fire and the damage cost are positively correlated because the intensity of the fire drives both.

### Q: Two variables have a sample covariance of $$-85$$. (a) What does the sign tell you? (b) Can you conclude from the 85 alone that the association is strong? Why or why not?
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** apply  **Id:** 8b864a41
**A:** Parts:
1. (a) A negative association: high values of one tend to go with low values of the other.
2. (b) No: the size of a covariance depends on the units, so strength is judged by $$r = \frac{\operatorname{cov}}{s_x s_y}$$.

Large positive covariance goes with a positive association, large negative with a negative one, and small with neither, but "large" only means something relative to $$s_x s_y$$.

## Lec 33 — Ch 11 and 2: simple linear regression, least squares and r squared (prepared 2026-12-04 from the deck, before the recording was read; Canvas calls it Lecture 34; numbers changed)

### Q: In the simple linear regression model $$Y = \beta_0 + \beta_1 X + \varepsilon$$, say (a) which symbols are parameters, (b) which are random, and (c) what distribution the error term is assumed to have.
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** recall  **Id:** 08a08580
**A:** Parts:
1. (a) $$\beta_0$$, $$\beta_1$$ and $$\sigma^2$$ are parameters.
2. (b) $$Y$$ and $$\varepsilon$$ are random.
3. (c) $$\varepsilon \sim N(0, \sigma^2)$$, Normal with mean zero.

The error term is there because real data almost never fall exactly on a line. The line $$E(Y) = \beta_0 + \beta_1 X$$ is the true, or population, regression line; the fitted line $$\hat{y} = b_0 + b_1 x$$ estimates it.

### Q: A fitted line is $$\hat{y} = 6 + 1.5x$$. For the data point $$(8, 15)$$, find the residual and say whether the point lies above or below the line.
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** apply  **Id:** e9df3ae4
**A:** Key:
1. $$e = y - \hat{y} = 15 - 18 = -3$$.
2. $$\hat{y} = 6 + 1.5 \times 8 = 18$$.
3. The residual is negative, so the point is below the line.

$$
\begin{aligned}
\hat{y} &= 6 + 1.5 \times 8 = 18 \\
e &= 15 - 18 = -3
\end{aligned}
$$

A residual is always observed minus predicted. Positive means above the line, zero means on it.

### Q: What exactly does the least squares regression line minimize?
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** recall  **Id:** 71115419
**A:** Key:
1. The residual sum of squares, $$\sum (y_i - \hat{y}_i)^2$$.

It is the sum of the squared vertical distances from the points to the line. Setting the partial derivatives with respect to $$b_0$$ and $$b_1$$ to zero gives the two normal equations, and solving them gives the estimates.

### Q: For $$n = 6$$ pairs, $$\bar{x} = 4$$, $$\bar{y} = 20$$, $$\sum (x_i - \bar{x})(y_i - \bar{y}) = 30$$ and $$\sum (x_i - \bar{x})^2 = 12$$. Find the least squares line.
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** apply  **Id:** ef8d8bb9
**A:** Key:
1. $$b_1 = \frac{30}{12} = 2.5$$ and $$b_0 = \bar{y} - b_1 \bar{x}$$.
2. $$b_0 = 20 - 2.5 \times 4 = 10$$.
3. $$\hat{y} = 10 + 2.5x$$.

$$
\begin{aligned}
b_1 &= \frac{30}{12} = 2.5 \\
b_0 &= 20 - 2.5 \times 4 \\
&= 10
\end{aligned}
$$

The slope is the sum of cross-products over the sum of squares of $$x$$. The intercept comes from the fact that the line passes through $$(\bar{x}, \bar{y})$$.

### Q: For a data set, $$r = 0.5$$, $$s_x = 3$$, $$s_y = 12$$, $$\bar{x} = 10$$ and $$\bar{y} = 70$$. Find the least squares line without the raw data.
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** apply  **Id:** 2f14e017
**A:** Key:
1. $$b_1 = r \frac{s_y}{s_x} = 0.5 \times \frac{12}{3} = 2$$.
2. $$b_0 = 70 - 2 \times 10 = 50$$.
3. $$\hat{y} = 50 + 2x$$.

$$
\begin{aligned}
b_1 &= 0.5 \times \frac{12}{3} = 2 \\
b_0 &= 70 - 2 \times 10 = 50
\end{aligned}
$$

The slope always has the same sign as $$r$$, since $$s_x$$ and $$s_y$$ are positive.

### Q: A least squares line has $$\bar{x} = 5$$ and $$\bar{y} = 32$$. Without knowing the slope, what does the line predict at $$x = 5$$, and why?
**Topic:** 8e Least squares regression line  **Lec:** 33  **Type:** apply  **Id:** addd0422
**A:** Key:
1. $$\hat{y} = 32$$.
2. The least squares line always passes through $$(\bar{x}, \bar{y})$$.

This follows from $$b_0 = \bar{y} - b_1 \bar{x}$$: at $$x = \bar{x}$$ the prediction is $$b_0 + b_1 \bar{x} = \bar{y}$$.

### Q: A study of students fits $$\hat{y} = 42 + 3.5x$$, where $$x$$ is hours studied (the data run from 2 to 15 hours) and $$y$$ is the exam score. (a) Interpret the slope. (b) Interpret the intercept, and say whether it is meaningful here.
**Topic:** 8g–h Reading the fitted line, r squared and the sums of squares  **Lec:** 33  **Type:** apply  **Id:** 99d7f48f
**A:** Parts:
1. (a) Each extra hour of study raises the predicted exam score by 3.5 points.
2. (b) The predicted score at 0 hours is 42, but no student studied near 0 hours, so it has little meaning here.

The intercept is the prediction at $$x = 0$$. It helps to draw the line, but it is only interpretable when the data include $$x$$ values near 0. The line gives the estimated mean of $$y$$ at each $$x$$; individual students with the same hours still vary.

### Q: The correlation between $$x$$ and $$y$$ is $$r = -0.7$$. Find the coefficient of determination and say what it means.
**Topic:** 8g–h Reading the fitted line, r squared and the sums of squares  **Lec:** 33  **Type:** apply  **Id:** 0b225c67
**A:** Key:
1. $$r^2 = (-0.7)^2 = 0.49$$.
2. 49% of the variation in $$y$$ is explained by the linear relationship with $$x$$.

The sign of $$r$$ disappears when it is squared, so $$r^2$$ says how much is explained, not the direction.

### Q: A regression on $$n = 12$$ pairs has $$SST = 400$$ and $$SSE = 100$$. Find (a) $$SSR$$, (b) $$r^2$$ and (c) the estimate $$s^2$$ of the error variance.
**Topic:** 8g–h Reading the fitted line, r squared and the sums of squares  **Lec:** 33  **Type:** apply  **Id:** ed648846
**A:** Parts:
1. (a) $$SSR = SST - SSE = 300$$.
2. (b) $$r^2 = \frac{SSR}{SST} = 0.75$$.
3. (c) $$s^2 = \frac{SSE}{n - 2} = \frac{100}{10} = 10$$.

$$
\begin{aligned}
SSR &= 400 - 100 = 300 \\
r^2 &= \frac{300}{400} = 0.75 \\
s^2 &= \frac{100}{12 - 2} = 10
\end{aligned}
$$

$$SST = SSR + SSE$$: the total variation splits into the part the line explains and the part left over. The error variance divides by $$n - 2$$ because two parameters, $$\beta_0$$ and $$\beta_1$$, were estimated.

## Lec 34 — Ch 11 and 2: r squared, the sums of squares, and inference for the slope (prepared 2026-12-07 from the after-class decks; Canvas calls them Lectures 35 and 36; numbers changed)

### Q: A regression of house price on floor area gives a sample correlation of $$r = -0.8$$. Find $$r^2$$ and say what it means in this setting.
**Topic:** 8g–h Reading the fitted line, r squared and the sums of squares  **Lec:** 34  **Type:** apply  **Id:** a85521cc
**A:** Key:
1. $$r^2 = (-0.8)^2 = 0.64$$.
2. 64% of the variation in house price is explained by the linear relationship with floor area.

Squaring removes the sign, so $$r^2$$ says how much is explained, not the direction. The other 36% is left in $$SSE$$, the unexplained part.

### Q: A regression on $$n = 18$$ pairs has $$SST = 900$$ and $$SSR = 740$$. Find $$SSE$$, the estimate $$s$$ of $$\sigma$$, and $$r^2$$.
**Topic:** 8g–h Reading the fitted line, r squared and the sums of squares  **Lec:** 34  **Type:** apply  **Id:** 9488ccd5
**A:** Key:
1. $$SSE = SST - SSR = 160$$, then $$s^2 = \frac{SSE}{n - 2} = \frac{160}{16} = 10$$.
2. $$s = \sqrt{10} = 3.16$$.
3. $$r^2 = \frac{740}{900} = 0.822$$.

$$
\begin{aligned}
SSE &= 900 - 740 = 160 \\
s^2 &= \frac{160}{18 - 2} = 10 \\
s &= 3.16 \\
r^2 &= \frac{740}{900} = 0.822
\end{aligned}
$$

The divisor is $$n - 2$$ because the slope and the intercept were both estimated.

### Q: To decide whether there is a useful linear relationship between $$x$$ and $$y$$, state the hypotheses about the slope, and say why that null hypothesis is the right one.
**Topic:** 8i Inference for the slope  **Lec:** 34  **Type:** recall  **Id:** f151a21e
**A:** Key:
1. $$H_0: \beta_1 = 0$$ against $$H_1: \beta_1 \neq 0$$.
2. With no linear relationship the true line is flat, so its slope is zero.

The test is two-sided because a useful relationship can be positive or negative. Rejecting $$H_0$$ is evidence that the slope is something other than zero.

### Q: In the test of $$H_0: \beta_1 = 0$$ on $$n$$ pairs, give the test statistic, its distribution under $$H_0$$, and the formula for the standard error of the slope.
**Topic:** 8i Inference for the slope  **Lec:** 34  **Type:** recall  **Id:** c50cd31d
**A:** Parts:
1. $$t_{obs} = \frac{b_1}{s_{b_1}}$$.
2. A t distribution with $$n - 2$$ degrees of freedom.
3. $$s_{b_1} = \frac{s}{s_x \sqrt{n - 1}}$$, with $$s = \sqrt{\frac{SSE}{n - 2}}$$.

In general the statistic is $$\frac{b_1 - \beta_1}{s_{b_1}}$$; under $$H_0$$ the $$\beta_1$$ is 0. Two degrees of freedom are lost because $$b_0$$ and $$b_1$$ were both estimated.

### Q: A regression on $$n = 12$$ pairs gives $$b_1 = 0.45$$ with standard error $$s_{b_1} = 0.25$$. Test $$H_0: \beta_1 = 0$$ against $$H_1: \beta_1 \neq 0$$ at $$\alpha = 0.05$$, and state the conclusion.
**Topic:** 8i Inference for the slope  **Lec:** 34  **Type:** apply  **Id:** 98bfb7f1
**A:** Key:
1. $$t_{obs} = \frac{0.45}{0.25} = 1.8$$, compared with $$t_{0.025,\, 10} = 2.228$$.
2. $$|1.8| < 2.228$$, so do not reject $$H_0$$.
3. There is not enough evidence of a useful linear relationship between $$x$$ and $$y$$.

The degrees of freedom are $$n - 2 = 10$$. Not rejecting does not prove the slope is zero; the data just cannot rule it out.

### Q: A regression on $$n = 22$$ pairs gives $$b_1 = 1.2$$ and $$s_{b_1} = 0.25$$. Find a 95% confidence interval for the true slope, and say whether a test of $$H_0: \beta_1 = 0$$ at $$\alpha = 0.05$$ would reject.
**Topic:** 8i Inference for the slope  **Lec:** 34  **Type:** apply  **Id:** 59eb3ea1
**A:** Key:
1. $$1.2 \pm t_{0.025,\, 20} \times 0.25 = 1.2 \pm 2.086 \times 0.25$$.
2. The interval is $$1.2 \pm 0.52$$, which is $$(0.68, 1.72)$$.
3. Yes, it rejects, because 0 is outside the interval.

$$
\begin{aligned}
\text{margin} &= 2.086 \times 0.25 \\
&= 0.52 \\
\text{CI} &= (0.68,\ 1.72)
\end{aligned}
$$

The interval estimates the true average change in $$y$$ for a one-unit increase in $$x$$. A two-sided test at $$\alpha$$ and a $$(1 - \alpha)100\%$$ interval always agree.

## Long problems — need paper: steps only in a normal quiz, worked in full in the Friday set

### Q: Build the stem-and-leaf plot for the deck's example 80 85 75 90 62 50 55 65 75 82 70 25 92 57 63 72 81 95 41 69. Why does the procedure say to include empty stems, and what is the median?
**Topic:** 1b–c Displays  **Lec:** 1–2  **Type:** derive  **Id:** a824b9c2
**A:** Steps:
1. Use the tens digit as the stem and list every stem from 2 to 9, empty ones included.
2. Put each value's units digit on its stem's row, then sort each row.
3. Empty stems stay in so the plot keeps the shape of a histogram and shows gaps, like the empty 30s.
4. Count in from the smallest value. With 20 values the median is the average of the 10th and 11th, 70 and 72, so 71.

Stems 2 to 9, with the leaves sorted:

| Stem | Leaves |
|---|---|
| 2 | 5 |
| 3 | |
| 4 | 1 |
| 5 | 0 5 7 |
| 6 | 2 3 5 9 |
| 7 | 0 2 5 5 |
| 8 | 0 1 2 5 |
| 9 | 0 2 5 |

- Empty stems stay in, so the plot keeps the shape of a histogram and the gap in the 30s is visible.
- With $$n = 20$$ the median is the average of the 10th and 11th ordered values, 70 and 72, so it is 71.

### Q: Fifteen students' commute times in minutes were 31, 18, 26, 44, 22, 29, 35, 27, 90, 24, 33, 20, 28, 38, 25. (a) Sort the data and find the mean and the median. (b) Find $$Q_1$$, $$Q_3$$ and the IQR by the course's $$np + 0.5$$ rule. (c) Find the $$1.5 \times \text{IQR}$$ fences, any outliers and where each whisker ends, and say what the box plot shows about the shape. (d) Drop the 90 and recompute the mean and the median. Which one moved, and why?
**Topic:** 1b–c Box plots (five-number summary · whiskers end inside the fences · median line shows skew · side-by-side comparisons)  **Lec:** 4  **Type:** apply  **Id:** afbe2c1b
**A:** Steps:
1. Sort the values and add them for the mean. The median is at position $$np + 0.5 = 8$$.
2. Find the quartile positions with $$np + 0.5$$ for $$p = 0.25$$ and $$p = 0.75$$. A position that is not a whole number means the plain average of the two values on either side of it.
3. The fences sit $$1.5 \times \text{IQR}$$ beyond each quartile. A value outside a fence is an outlier, and each whisker stops at the most extreme value inside its fence.
4. Recompute without the 90 and compare.

(a) Sorted: 18, 20, 22, 24, 25, 26, 27, 28, 29, 31, 33, 35, 38, 44, 90.

$$
\begin{aligned}
\sum x &= 490 \\
\bar{x} &= \frac{490}{15} \approx 32.67 \text{ min} \\
\text{median} &= x_{(8)} = 28 \text{ min}
\end{aligned}
$$

(b) For $$Q_1$$ the position is $$15 \times 0.25 + 0.5 = 4.25$$, between the 4th and 5th values. For $$Q_3$$ it is $$15 \times 0.75 + 0.5 = 11.75$$, between the 11th and 12th.

$$
\begin{aligned}
Q_1 &= \frac{24 + 25}{2} = 24.5 \\
Q_3 &= \frac{33 + 35}{2} = 34 \\
\text{IQR} &= 34 - 24.5 = 9.5 \text{ min}
\end{aligned}
$$

(c) The fences are $$1.5 \times 9.5 = 14.25$$ beyond the quartiles.

$$
\begin{aligned}
\text{lower} &= 24.5 - 14.25 = 10.25 \\
\text{upper} &= 34 + 14.25 = 48.25
\end{aligned}
$$

- 90 is above 48.25, so it is the only outlier, and it is drawn as its own point.
- The lower whisker ends at 18, the smallest value. The upper whisker ends at 44, the largest value inside the upper fence.
- The median line sits closer to $$Q_1$$ than to $$Q_3$$, and with the outlier on the high side that means a right skew. The mean, 32.67, is above the median, 28, which agrees.

(d) Without the 90 there are 14 values, so the median is the average of the 7th and 8th, 27 and 28.

$$
\begin{aligned}
\bar{x} &= \frac{400}{14} \approx 28.57 \text{ min} \\
\text{median} &= \frac{27 + 28}{2} = 27.5 \text{ min}
\end{aligned}
$$

The mean fell by about 4 minutes and the median by half a minute. The mean uses every value, so one extreme value pulls it. The median depends only on the middle of the sorted list, which is why it is called resistant. Same method as the lecture 4 deck's 20-value example.

### Q: WeBWorK-style. Surface flaws on 50 new cars: 0 flaws on 4 cars, 1 flaw on 8, 2 on 15, 3 on 11, 4 on 7, 5 on 4, 6 on 1. From a blank page, find the mean and the sample variance of flaws per car, to two decimals.
**Topic:** 1b Variance and standard deviation (n - 1 formula · units · not resistant · effect of y = a + bx)  **Lec:** WW1  **Type:** derive  **Id:** 92907b07
**A:** Steps:
1. Treat each row as $$f$$ copies of the value $$x$$, so $$n = \sum f$$.
2. The mean is $$\frac{\sum fx}{n}$$.
3. Get $$\sum fx^2$$, then the sample variance with the shortcut, dividing by $$n - 1$$.

Each row is $$f$$ copies of $$x$$, so:

$$
\begin{aligned}
n &= \sum f = 50 \\
\sum fx &= 0 + 8 + 30 + 33 + 28 \\
&\quad + 20 + 6 = 125 \\
\bar{x} &= \frac{125}{50} = 2.50 \\
\sum fx^2 &= 0 + 8 + 60 + 99 + 112 \\
&\quad + 100 + 36 = 415 \\
s^2 &= \frac{\sum fx^2 - n\bar{x}^2}{n - 1} \\
&= \frac{415 - 50 \times 6.25}{49} = \frac{102.5}{49} = 2.09
\end{aligned}
$$

Divide by $$n - 1$$: dividing by 50 gives 2.05, the population variance, which is not the sample variance this course uses.

### Q: WeBWorK-style. The times in seconds between twelve consecutive eruptions of a geyser were 913, 887, 902, 869, 931, 878, 895, 908, 862, 890, 921, 874. From a blank page find (a) the sample mean, (b) the sample variance, (c) the sample median and (d) the sample IQR, each to two decimals. Then say why R may hand back a different IQR from the one this course's rule gives.
**Topic:** 1b Percentiles, quartiles and the IQR (np + 0.5 quantile rule · Q1, Q2, Q3 · 1.5 × IQR outlier fences)  **Lec:** WW2  **Type:** derive  **Id:** 5634c27b
**A:** Steps:
1. Add the twelve values and divide by 12 for the mean.
2. Add the squared deviations and divide by $$n - 1 = 11$$ for the variance.
3. Sort the values. With $$n$$ even, the median is the average of the 6th and 7th.
4. The quartile positions by $$np + 0.5$$ are 3.5 and 9.5, so each quartile averages two neighbouring values. The IQR is $$Q_3 - Q_1$$.

(a) $$\sum x = 10730$$ and $$n = 12$$, so $$\bar{x} = \frac{10730}{12} = 894.17$$ s. (b) $$\sum (x - \bar{x})^2 = 5089.64$$, so $$s^2 = \frac{5089.64}{11} = 462.69 \text{ s}^2$$. Divide by $$n - 1$$, not $$n$$. (c) Sorted: 862, 869, 874, 878, 887, 890, 895, 902, 908, 913, 921, 931. $$n$$ is even, so the median is the mean of the 6th and 7th values, $$\frac{890 + 895}{2} = 892.50$$ s. (d) By the course's $$np + 0.5$$ rule:

$$
\begin{aligned}
Q_1 \text{ position} &= 0.25 \times 12 + 0.5 = 3.5 \\
Q_1 &= \frac{874 + 878}{2} = 876 \\[4pt]
Q_3 \text{ position} &= 0.75 \times 12 + 0.5 = 9.5 \\
Q_3 &= \frac{908 + 913}{2} = 910.5 \\[4pt]
\text{IQR} &= 910.5 - 876 = 34.50 \text{ s}
\end{aligned}
$$

Position 3.5 means the mean of the 3rd and 4th values; position 9.5 means the mean of the 9th and 10th. R's default `quantile` uses type 7, which interpolates at position $$(n - 1)p + 1$$ instead: $$Q_1 = 877$$, $$Q_3 = 909.25$$, $$\text{IQR} = 32.25$$. The WeBWorK problem says so itself — it wants R's answer, the exam wants the $$np + 0.5$$ rule, and the gap between them is only interpolation, never a different definition of a quartile.

### Q: In a first-year cohort, 60% take MATH, 45% take STAT and 30% take CHEM. 25% take MATH and STAT, 15% take MATH and CHEM, 10% take STAT and CHEM, and 5% take all three. A student is picked at random. Find (a) the probability they take at least one of the three, (b) the probability they take none, (c) the probability they take exactly one, and (d) $$P(\text{STAT} \mid \text{MATH})$$, and say whether taking MATH and taking STAT are independent.
**Topic:** 2f Probability rules and the addition rule (outcome probabilities sum to 1 · complement rule · general addition rule · countable additivity · three-event rule)  **Lec:** 5  **Type:** apply  **Id:** d6356c4b
**A:** Steps:
1. Name the events $$M$$, $$S$$ and $$C$$, and write every percentage as a probability statement.
2. (a) is the three-event addition rule, and (b) is its complement.
3. (c) needs the Venn diagram's regions. Fill the triple overlap first, then each pairwise overlap without it, then each "only" region.
4. For (d), divide $$P(M \cap S)$$ by $$P(M)$$ and compare the result with $$P(S)$$.

(a) The three-event rule:

$$
\begin{aligned}
P(M \cup S \cup C) &= 0.60 + 0.45 + 0.30 \\
&\quad - 0.25 - 0.15 - 0.10 \\
&\quad + 0.05 \\
&= 0.90
\end{aligned}
$$

(b) $$1 - 0.90 = 0.10$$.

(c) Each "only" region is the circle minus its two overlaps, plus the triple overlap, which those two subtractions removed twice.

$$
\begin{aligned}
\text{MATH only} &= 0.60 - 0.25 - 0.15 + 0.05 \\
&= 0.25 \\
\text{STAT only} &= 0.45 - 0.25 - 0.10 + 0.05 \\
&= 0.15 \\
\text{CHEM only} &= 0.30 - 0.15 - 0.10 + 0.05 \\
&= 0.10
\end{aligned}
$$

So $$P(\text{exactly one}) = 0.25 + 0.15 + 0.10 = 0.50$$. Check: exactly two is $$0.20 + 0.10 + 0.05 = 0.35$$, and $$0.50 + 0.35 + 0.05 = 0.90$$, which matches (a).

(d) The given event is the denominator.

$$
\begin{aligned}
P(S \mid M) &= \frac{P(M \cap S)}{P(M)} \\
&= \frac{0.25}{0.60} \approx 0.417
\end{aligned}
$$

That is not $$P(S) = 0.45$$, so taking MATH and taking STAT are not independent. The product test agrees: $$0.60 \times 0.45 = 0.27$$, not 0.25. Same method as the lecture 5 deck's baseball and hockey example, with a third event.

### Q: A survey of 400 students asks where they live and whether they drive to campus. 240 live on campus, and 90 of those drive. Of the 160 who live off campus, 100 drive. A surveyed student is picked at random. (a) Put the counts in a two-way table with row and column totals. (b) Find $$P(\text{drives})$$. (c) Find $$P(\text{drives} \mid \text{on campus})$$ and $$P(\text{on campus} \mid \text{drives})$$. (d) Are living on campus and driving independent? Show it two ways.
**Topic:** 2h Conditional probability and the multiplication rule (definition as a ratio · proportion of A inside B · the given event is the denominator · two forms of the multiplication rule)  **Lec:** 6  **Type:** apply  **Id:** 02a45a64
**A:** Steps:
1. Name the events, $$O$$ = lives on campus and $$D$$ = drives, and fill the table so that every count has a row and a column.
2. A probability is a count over 400. A conditional probability is a count over the total of the given row or column.
3. Test independence by comparing $$P(D \mid O)$$ with $$P(D)$$, and again with the product test.

(a)

| | Drives | Does not drive | Total |
|---|---|---|---|
| On campus | 90 | 150 | 240 |
| Off campus | 100 | 60 | 160 |
| Total | 190 | 210 | 400 |

(b) $$P(D) = \frac{190}{400} = 0.475$$.

(c) The given event fixes the denominator.

$$
\begin{aligned}
P(D \mid O) &= \frac{90}{240} = 0.375 \\
P(O \mid D) &= \frac{90}{190} \approx 0.474
\end{aligned}
$$

(d) They are not independent.

- $$P(D \mid O) = 0.375$$ is not $$P(D) = 0.475$$. Living on campus lowers the chance of driving.
- Product test: $$P(O)\,P(D) = 0.6 \times 0.475 = 0.285$$, but $$P(O \cap D) = \frac{90}{400} = 0.225$$.

The definitions are lecture 6's. The table layout is the one the lecture 7 Bayes activity uses.

### Q: A warehouse has three smoke alarms that work independently. In a fire, alarm 1 sounds with probability 0.9, alarm 2 with probability 0.8 and alarm 3 with probability 0.7. (a) Find the probability that at least one alarm sounds. (b) Find the probability that exactly one sounds. (c) Given that exactly one sounded, find the probability that it was alarm 1. (d) Find the probability that all three sound.
**Topic:** 2d–e Independence (three equivalent tests · disjoint events are never independent · never assume independence unless stated · complements of independent events · at least one via the complement)  **Lec:** 6  **Type:** apply  **Id:** c1c74baa
**A:** Steps:
1. Name the events $$A_i$$ = alarm $$i$$ sounds. Independence is given, so intersections multiply, and the complements are independent too.
2. Do (a) through the complement: at least one sounds unless all three stay silent.
3. For (b), add the three separate ways for exactly one alarm to sound.
4. (c) is a conditional probability: alarm 1's way divided by the answer to (b).

(a)

$$
\begin{aligned}
P(\text{none}) &= 0.1 \times 0.2 \times 0.3 = 0.006 \\
P(\text{at least one}) &= 1 - 0.006 = 0.994
\end{aligned}
$$

(b) Each way has one alarm sounding and the other two silent.

$$
\begin{aligned}
\text{only 1} &= 0.9 \times 0.2 \times 0.3 = 0.054 \\
\text{only 2} &= 0.1 \times 0.8 \times 0.3 = 0.024 \\
\text{only 3} &= 0.1 \times 0.2 \times 0.7 = 0.014 \\
P(\text{exactly one}) &= 0.092
\end{aligned}
$$

(c) "Only alarm 1" lies inside "exactly one", so their intersection is just "only alarm 1".

$$
P(A_1 \mid \text{exactly one}) = \frac{0.054}{0.092} \approx 0.587
$$

(d) $$0.9 \times 0.8 \times 0.7 = 0.504$$. Same method as the lecture 6 deck's switches example, with unequal probabilities and a conditional at the end.

### Q: A clinic uses a new test for a condition. 5% of the patients tested have the condition. The test is positive for 96% of patients who have it and for 2% of patients who do not. (a) Define events, and write each given number and the two complements you need as probability statements. (b) Build the two-way table of joint probabilities with row and column totals. (c) Find the probability that a patient tests positive. (d) Find the probability that a patient who tests positive has the condition, and the probability that a patient who tests negative does not. (e) Explain why the first answer in (d) is so far below 96%.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** apply  **Id:** f3906211
**A:** Steps:
1. Name the events, $$C$$ = has the condition and $$T$$ = tests positive. The 5% is $$P(C)$$. The 96% and the 2% are conditionals, given $$C$$ and given $$C^c$$.
2. Each cell of the table is a prior times a conditional, such as $$P(C \cap T) = P(C)\,P(T \mid C)$$.
3. Add across and down for the totals. The four cells sum to 1.
4. A conditional given a test result is one cell divided by that result's column total.

(a) $$P(C) = 0.05$$ and $$P(C^c) = 0.95$$. $$P(T \mid C) = 0.96$$, so $$P(T^c \mid C) = 0.04$$. $$P(T \mid C^c) = 0.02$$, so $$P(T^c \mid C^c) = 0.98$$.

(b) Multiply each row's prior by the conditional for the column:

| | Positive | Negative | Total |
|---|---|---|---|
| Has it | 0.048 | 0.002 | 0.05 |
| Does not | 0.019 | 0.931 | 0.95 |
| Total | 0.067 | 0.933 | 1 |

(c) $$P(T) = 0.048 + 0.019 = 0.067$$. This is the law of total probability.

(d)

$$
\begin{aligned}
P(C \mid T) &= \frac{0.048}{0.067} \approx 0.716 \\
P(C^c \mid T^c) &= \frac{0.931}{0.933} \approx 0.998
\end{aligned}
$$

(e) Patients without the condition outnumber those with it 19 to 1. Their 2% false positives, 0.019 of all patients, are more than a quarter of all positives, 0.067. A positive result raises the chance of having the condition from 5% to about 72%, not to 96%. The 96% is $$P(T \mid C)$$, the reverse conditional. This is the method of the lecture 7 in-class Bayes activity, with new numbers.

### Q: Three suppliers provide 50%, 30% and 20% of a store's batteries, with defect rates 2%, 4% and 5%. A battery is found defective. Find the probability it came from each supplier, and check that the three posteriors add to 1.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** 7  **Type:** apply  **Id:** 7bf46112
**A:** Steps:
1. Name the events, $$S_1$$, $$S_2$$ and $$S_3$$ for the supplier and $$D$$ for defective.
2. Multiply each supplier's share by its defect rate.
3. Add the three products for $$P(D)$$.
4. Divide each product by $$P(D)$$. The three posteriors must add to 1.

Define $$S_1, S_2, S_3$$ = supplier and $$D$$ = defective.

$$
\begin{aligned}
P(D) &= 0.5(0.02) + 0.3(0.04) \\
&\quad + 0.2(0.05) \\
&= 0.010 + 0.012 + 0.010 = 0.032 \\[4pt]
P(S_1 \mid D) &= \frac{0.010}{0.032} = 0.3125 \\
P(S_2 \mid D) &= \frac{0.012}{0.032} = 0.375 \\
P(S_3 \mid D) &= \frac{0.010}{0.032} = 0.3125
\end{aligned}
$$

They add to 1 because the suppliers partition the defective batteries. Supplier 2 is the most likely source even though supplier 3 has the worst rate, because supplier 2 ships more.

### Q: Your inventory comes from three plants: 40% from $$A_1$$, 35% from $$A_2$$ and 25% from $$A_3$$. Their defect rates are 6%, 4% and 9%. You pull an item at random and it is defective. Which plant did it most likely come from? Give the posterior probability for each plant, and say why neither "the biggest supplier" nor "the worst quality" is the right answer on its own.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** WW2  **Type:** derive  **Id:** ec5f04fa
**A:** Steps:
1. Name the events, $$A_1$$, $$A_2$$ and $$A_3$$ for the plant and $$D$$ for defective. The shares are the priors and the defect rates are $$P(D \mid A_i)$$.
2. Multiply each prior by its rate for the joint probabilities.
3. Add the joint probabilities for $$P(D)$$, which is the law of total probability.
4. Divide each joint probability by $$P(D)$$ for the posteriors, then compare them.

Write $$D$$ for "defective". The joint probabilities, then the law of total probability:

$$
\begin{aligned}
P(A_1 \cap D) &= 0.40 \times 0.06 = 0.0240 \\
P(A_2 \cap D) &= 0.35 \times 0.04 = 0.0140 \\
P(A_3 \cap D) &= 0.25 \times 0.09 = 0.0225 \\
P(D) &= 0.0240 + 0.0140 + 0.0225 = 0.0605
\end{aligned}
$$

Dividing each joint by $$P(D)$$ gives $$P(A_1 \mid D) = 0.397$$, $$P(A_2 \mid D) = 0.231$$ and $$P(A_3 \mid D) = 0.372$$. $$A_1$$ wins. The point is how close $$A_1$$ and $$A_3$$ are: $$A_1$$ has the largest share but a middling defect rate, $$A_3$$ the worst rate but the smallest share, and the posterior is what settles it — each prior weighted by its own conditional, then renormalised. Answering "$$A_3$$, it has the worst rate" ignores the prior; answering "$$A_1$$, it makes the most" ignores the rate.

### Q: A student leaves her iClicker behind with probability $$\frac{1}{3}$$ each time she attends a class, independently, and she sets out with it to attend four classes in four different rooms. (a) She gets home without it — what is the probability she left it in the 4th class? (b) What is the probability, before she sets out, that she will leave it in the 4th class? (c) She gets home without it and is certain she still had it after the first class — now what is the probability it is in the 4th? (d) She has time to check exactly one room. Which class should she try? Give (a) to (c) to three significant figures.
**Topic:** 2i Bayes' theorem and the law of total probability (partition · weighted average of the branch rates · reversing the conditional · posterior vs prior)  **Lec:** WW2  **Type:** derive  **Id:** 90dd473c
**A:** Steps:
1. Losing it in class $$k$$ means keeping it through the first $$k - 1$$ classes and then leaving it, so the probability is $$\left(\frac{2}{3}\right)^{k-1} \cdot \frac{1}{3}$$.
2. (b) is that formula at $$k = 4$$, with no conditioning.
3. (a) divides it by the probability of losing it at all, $$1 - \left(\frac{2}{3}\right)^4$$.
4. (c) drops class 1 from that denominator.
5. (d) compares the four classes' conditional probabilities.

She loses it in class $$k$$ only if she kept it through the first $$k - 1$$ classes and then left it:

$$
P(\text{lost in class } k) = \left(\frac{2}{3}\right)^{k-1} \cdot \frac{1}{3}
$$

That gives $$\frac{1}{3}, \frac{2}{9}, \frac{4}{27}, \frac{8}{81}$$ for classes 1 to 4. (b) is the unconditional one asked for directly: $$\frac{8}{81} = 0.0988$$. (a) She arrives home without it whenever any of those happened:

$$
\begin{aligned}
P(\text{lost}) &= \frac{1}{3} + \frac{2}{9} + \frac{4}{27} + \frac{8}{81} = \frac{65}{81} \\
&= 1 - \left(\frac{2}{3}\right)^4 = 1 - \frac{16}{81} \\[4pt]
P(4\text{th} \mid \text{lost}) &= \frac{8/81}{65/81} = \frac{8}{65} = 0.123
\end{aligned}
$$

The second line is the quicker route. (c) Conditioning on having it after class 1 throws away the first branch, so the denominator becomes $$\frac{2}{9} + \frac{4}{27} + \frac{8}{81} = \frac{38}{81}$$ and the answer is $$\frac{8}{38} = \frac{4}{19} = 0.211$$. (d) The first class, with posterior $$\frac{1/3}{65/81} = \frac{27}{65} = 0.415$$ — she is most likely to have lost it at the first opportunity, because every later loss requires surviving all the earlier ones. Note how parts (a) and (b) differ only by the conditioning event, and that the conditioning is what puts $$\frac{65}{81}$$ in the denominator.

### Q: A system has two blocks in series, followed in series by component $$E$$. Block 1 is components $$A$$ and $$B$$ in parallel, and block 2 is components $$C$$ and $$D$$ in parallel. The components work independently, with reliabilities $$A$$ 0.8, $$B$$ 0.7, $$C$$ 0.9, $$D$$ 0.6 and $$E$$ 0.95. (a) Find the reliability of each block and of the system. (b) Find the probability that the system fails. (c) Given that the system works, find the probability that $$A$$ works.
**Topic:** 2k Reliability of series and parallel systems (series multiplies reliabilities · parallel is one minus the product of failure probabilities · combine blocks · independence must be given)  **Lec:** 7  **Type:** apply  **Id:** 42716e9a
**A:** Steps:
1. A parallel block fails only if both of its components fail, so its reliability is one minus the product of their failure probabilities.
2. Everything in series must work, so multiply the two block reliabilities and $$E$$'s.
3. (b) is the complement of (a).
4. (c) is a conditional probability. If $$A$$ works, block 1 works, so the numerator needs only block 2 and $$E$$ as well.

(a)

$$
\begin{aligned}
P(\text{block 1}) &= 1 - 0.2 \times 0.3 = 0.94 \\
P(\text{block 2}) &= 1 - 0.1 \times 0.4 = 0.96 \\
P(\text{system}) &= 0.94 \times 0.96 \times 0.95 \\
&= 0.8573
\end{aligned}
$$

(b) $$1 - 0.8573 = 0.1427$$.

(c) "$$A$$ works and the system works" means $$A$$, block 2 and $$E$$ all work, because $$A$$ alone keeps block 1 working.

$$
\begin{aligned}
P(A \cap \text{works}) &= 0.8 \times 0.96 \times 0.95 \\
&= 0.7296 \\
P(A \mid \text{works}) &= \frac{0.7296}{0.8573} \approx 0.851
\end{aligned}
$$

Knowing the system works raises the chance that $$A$$ works from 0.8 to about 0.85. Same method as the lecture 7 reliability question, with lecture 6's conditional probability on top.

### Q: $$X$$ takes the values $$-1, 0, 2, 5$$ with probabilities $$k, 3k, 4k, 2k$$. (a) Find $$k$$. (b) Write the cdf $$F$$ as a piecewise function defined for every real $$x$$. (c) Use $$F$$ to find $$F(1.5)$$, $$P(X \ge 2)$$ and $$P(X > 2)$$. (d) Find $$E(X)$$, $$\operatorname{Var}(X)$$ and $$\operatorname{SD}(X)$$. (e) Find $$E[(X - 1)^2]$$ from the pmf.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** 8  **Type:** apply  **Id:** b55c17b0
**A:** Steps:
1. The probabilities sum to 1, which gives $$k$$.
2. The cdf is a running sum of the pmf. It is flat between the possible values and jumps at each one.
3. $$P(X \ge 2) = 1 - F(1)$$ and $$P(X > 2) = 1 - F(2)$$. The equal sign moves the answer by $$P(X = 2)$$.
4. Get the mean and $$E(X^2)$$ from the pmf, then the variance by the shortcut.
5. For $$E[g(X)]$$, keep the probabilities and apply $$g$$ to each value.

(a) $$k + 3k + 4k + 2k = 10k = 1$$, so $$k = 0.1$$, and the probabilities are 0.1, 0.3, 0.4 and 0.2.

(b)

$$
F(x) = \begin{cases}
0 & x < -1 \\
0.1 & -1 \le x < 0 \\
0.4 & 0 \le x < 2 \\
0.8 & 2 \le x < 5 \\
1 & x \ge 5
\end{cases}
$$

(c) $$F(1.5) = 0.4$$. $$P(X \ge 2) = 1 - F(1) = 1 - 0.4 = 0.6$$. $$P(X > 2) = 1 - F(2) = 1 - 0.8 = 0.2$$.

(d)

$$
\begin{aligned}
E(X) &= -0.1 + 0 + 0.8 + 1.0 = 1.7 \\
E(X^2) &= 0.1 + 0 + 1.6 + 5.0 = 6.7 \\
\operatorname{Var}(X) &= 6.7 - 1.7^2 = 3.81 \\
\operatorname{SD}(X) &= \sqrt{3.81} \approx 1.95
\end{aligned}
$$

(e) The values of $$(x - 1)^2$$ are 4, 1, 1 and 16.

$$
\begin{aligned}
E[(X - 1)^2] &= 4(0.1) + 1(0.3) \\
&\quad + 1(0.4) + 16(0.2) \\
&= 0.4 + 0.3 + 0.4 + 3.2 = 4.3
\end{aligned}
$$

Check: expanding the square gives $$E(X^2) - 2E(X) + 1 = 6.7 - 3.4 + 1 = 4.3$$. Same method as the lecture 8 deck's Examples 3 to 5.

### Q: WeBWorK-style. A robot fires three shots at a moving target. The first shot hits with probability $$\frac{1}{4}$$. After a hit, the next shot hits with probability $$\frac{1}{2}$$; after a miss, the next shot hits with probability $$\frac{1}{3}$$. Let $$N$$ be the number of hits. From a blank page find the pmf of $$N$$, then $$E(N)$$ rounded to a whole number and $$\operatorname{Var}(N)$$ to two decimals.
**Topic:** 3d Mean and variance of a discrete random variable (long-run average · E of a function of X · variance by definition and by the shortcut · not the sample mean)  **Lec:** WW3  **Type:** derive  **Id:** 454baa28
**A:** Steps:
1. The shots are dependent, so draw the three-stage tree with the given conditional probabilities.
2. Multiply along each of the eight paths.
3. Group the paths by the number of hits for the pmf, and check that it sums to 1.
4. Get $$E(N)$$ and $$E(N^2)$$ from the pmf, then the variance by the shortcut.

The shots are not independent, so draw the tree and multiply along each of the eight paths:

$$
\begin{aligned}
\text{HHH} &= \frac{1}{4} \cdot \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{16} \\
\text{HHM} &= \frac{1}{16} \\
\text{HMH} &= \frac{1}{4} \cdot \frac{1}{2} \cdot \frac{1}{3} = \frac{1}{24} \\
\text{HMM} &= \frac{1}{4} \cdot \frac{1}{2} \cdot \frac{2}{3} = \frac{1}{12} \\
\text{MHH} &= \frac{3}{4} \cdot \frac{1}{3} \cdot \frac{1}{2} = \frac{1}{8} \\
\text{MHM} &= \frac{1}{8} \\
\text{MMH} &= \frac{3}{4} \cdot \frac{2}{3} \cdot \frac{1}{3} = \frac{1}{6} \\
\text{MMM} &= \frac{3}{4} \cdot \frac{2}{3} \cdot \frac{2}{3} = \frac{1}{3}
\end{aligned}
$$

Group by hit count. The four sum to 1, which is the check.

$$
\begin{aligned}
P(N = 0) &= \frac{1}{3} \\
P(N = 1) &= \frac{1}{12} + \frac{1}{8} + \frac{1}{6} = \frac{9}{24} = 0.375 \\
P(N = 2) &= \frac{1}{16} + \frac{1}{24} + \frac{1}{8} = \frac{11}{48} \approx 0.2292 \\
P(N = 3) &= \frac{1}{16} = 0.0625
\end{aligned}
$$

Then the moments:

$$
\begin{aligned}
E(N) &= 0.375 + 2(0.2292) + 3(0.0625) = 1.0208 \\
E(N^2) &= 0.375 + 4(0.2292) + 9(0.0625) = 1.8542 \\
\operatorname{Var}(N) &= 1.8542 - 1.0208^2 = 0.81
\end{aligned}
$$

So $$E(N)$$ is 1 to the nearest whole number. A shortcut for the mean only: $$E(N)$$ is the sum of the three per-shot hit probabilities, $$\frac{1}{4} + \frac{3}{8} + \frac{19}{48} = \frac{49}{48}$$, which matches, but the variance needs the full pmf because the shots are dependent.

### Q: $$f(x) = cx$$ for $$1 \le x \le 3$$ and 0 otherwise. (a) Find $$c$$ and check that $$f$$ is a pdf. (b) Find the cdf for every real $$x$$. (c) Find $$P(X > 2)$$ and $$P(1.5 < X < 2.5)$$ from the cdf. (d) Find the median and the IQR. (e) Find $$E(X)$$, $$\operatorname{Var}(X)$$ and $$\operatorname{SD}(X)$$.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** 9  **Type:** apply  **Id:** 03f07b6f
**A:** Steps:
1. (a) Set the total area to 1: $$\int_1^3 cx\,dx = 1$$, which gives $$c = \frac{1}{4}$$.
2. (b) Integrate from the left end of the support: $$F(x) = \int_1^x \frac{t}{4}\,dt = \frac{x^2 - 1}{8}$$ on $$[1, 3]$$, with 0 below 1 and 1 above 3.
3. (c) Use differences of $$F$$: $$P(X > 2) = 1 - F(2)$$ and $$P(1.5 < X < 2.5) = F(2.5) - F(1.5)$$.
4. (d) Solve $$F(x) = p$$ for $$x$$, which gives $$x = \sqrt{8p + 1}$$, then put in $$p = 0.5$$, $$0.25$$ and $$0.75$$. The IQR is $$Q_3 - Q_1$$.
5. (e) $$E(X) = \int_1^3 x \cdot \frac{x}{4}\,dx$$ and $$E(X^2) = \int_1^3 x^2 \cdot \frac{x}{4}\,dx$$, then $$\operatorname{Var}(X) = E(X^2) - E(X)^2$$.

(a)

$$
\begin{aligned}
\int_1^3 cx\,dx &= c \cdot \frac{9 - 1}{2} = 4c = 1 \\
c &= \frac{1}{4}
\end{aligned}
$$

$$f(x) = \frac{x}{4} \ge 0$$ on $$[1, 3]$$ and its area is 1, so $$f$$ is a pdf.

(b) Integrate the pdf from 1 up to $$x$$:

$$
\begin{aligned}
F(x) &= \int_1^x \frac{t}{4}\,dt \\
&= \frac{t^2}{8}\Big|_1^x \\
&= \frac{x^2 - 1}{8}
\end{aligned}
$$

$$
F(x) = \begin{cases}
0 & x < 1 \\
\dfrac{x^2 - 1}{8} & 1 \le x \le 3 \\
1 & x > 3
\end{cases}
$$

(c)

$$
\begin{aligned}
P(X > 2) &= 1 - F(2) = 1 - \frac{3}{8} = \frac{5}{8} \\
P(1.5 < X < 2.5) &= F(2.5) - F(1.5) \\
&= \frac{5.25 - 1.25}{8} = 0.5
\end{aligned}
$$

(d) A quantile is the $$x$$ where the cdf reaches $$p$$, so set $$F(x) = p$$ and solve:

$$
\begin{aligned}
\frac{x^2 - 1}{8} &= p \\
x^2 &= 8p + 1 \\
x &= \sqrt{8p + 1}
\end{aligned}
$$

The median, $$Q_1$$ and $$Q_3$$ are $$p = 0.5$$, $$0.25$$ and $$0.75$$. That is where the 5, 3 and 7 come from: $$8p + 1$$ is $$8(0.5) + 1 = 5$$, $$8(0.25) + 1 = 3$$ and $$8(0.75) + 1 = 7$$.

$$
\begin{aligned}
m &= \sqrt{5} \approx 2.236 \\
Q_1 &= \sqrt{3} \approx 1.732 \\
Q_3 &= \sqrt{7} \approx 2.646 \\
\text{IQR} &= 2.646 - 1.732 \\
&= 0.914
\end{aligned}
$$

Each root is inside $$[1, 3]$$, as a quantile must be. The negative roots are outside the support, so they are dropped.

(e)

$$
\begin{aligned}
E(X) &= \int_1^3 \frac{x^2}{4}\,dx = \frac{27 - 1}{12} = \frac{13}{6} \\
E(X^2) &= \int_1^3 \frac{x^3}{4}\,dx = \frac{81 - 1}{16} = 5 \\
\operatorname{Var}(X) &= 5 - \frac{169}{36} = \frac{11}{36} \\
\operatorname{SD}(X) &\approx 0.553
\end{aligned}
$$

$$E(X) \approx 2.167$$ is below the median, 2.236. The density rises to the right, so the longer tail is on the left, and a left tail pulls the mean below the median. Same method as the lecture 9 deck's Examples 6 and 7.

### Q: $$f(x) = \frac{3}{8}x^2$$ on $$[0, 2]$$, the deck's Example 7. Find $$E(X)$$, $$E(X^2)$$, $$\operatorname{Var}(X)$$ and $$\operatorname{SD}(X)$$, then $$E\left(\frac{1}{X}\right)$$.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** apply  **Id:** a503caff
**A:** Steps:
1. Each expectation is an integral of $$g(x)$$ times $$\frac{3}{8}x^2$$ over $$[0, 2]$$.
2. $$E(X)$$ uses $$g(x) = x$$, $$E(X^2)$$ uses $$x^2$$, and $$E\left(\frac{1}{X}\right)$$ uses $$\frac{1}{x}$$.
3. Get the variance by the shortcut and the SD as its square root.

Each one is an integral against the same pdf:

$$
\begin{aligned}
E(X) &= \frac{3}{8}\int_0^2 x^3\,dx = \frac{3}{8}(4) = \frac{3}{2} \\
E(X^2) &= \frac{3}{8}\int_0^2 x^4\,dx = \frac{3}{8} \cdot \frac{32}{5} = \frac{12}{5} \\
\operatorname{Var}(X) &= \frac{12}{5} - \frac{9}{4} = \frac{3}{20} = 0.15 \\
\operatorname{SD}(X) &\approx 0.387 \\
E\left(\frac{1}{X}\right) &= \int_0^2 \frac{1}{x} \cdot \frac{3}{8}x^2\,dx \\
&= \frac{3}{8}\int_0^2 x\,dx = \frac{3}{8}(2) = \frac{3}{4}
\end{aligned}
$$

The pdf stays; only the function inside the integral changes.

### Q: For $$X \sim U(a, b)$$, derive $$E(X)$$ and $$\operatorname{Var}(X)$$ from the definitions.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** derive  **Id:** 134459c8
**A:** Steps:
1. Write $$f(x) = \frac{1}{b - a}$$ on $$[a, b]$$.
2. Integrate $$x\,f(x)$$ over $$[a, b]$$, and factor $$b^2 - a^2 = (b - a)(b + a)$$.
3. Integrate $$x^2 f(x)$$ the same way, factoring $$b^3 - a^3 = (b - a)(a^2 + ab + b^2)$$.
4. Use the shortcut and put everything over 12.

Integrate against $$f(x) = \frac{1}{b - a}$$, then use the shortcut:

$$
\begin{aligned}
E(X) &= \int_a^b \frac{x}{b - a}\,dx = \frac{b^2 - a^2}{2(b - a)} = \frac{a + b}{2} \\[4pt]
E(X^2) &= \int_a^b \frac{x^2}{b - a}\,dx = \frac{b^3 - a^3}{3(b - a)} \\
&= \frac{a^2 + ab + b^2}{3} \\[4pt]
\operatorname{Var}(X) &= \frac{a^2 + ab + b^2}{3} - \frac{(a + b)^2}{4} \\
&= \frac{4a^2 + 4ab + 4b^2 - 3a^2 - 6ab - 3b^2}{12} \\
&= \frac{(b - a)^2}{12}
\end{aligned}
$$

### Q: For $$X \sim \text{Exp}(\lambda)$$, find the cdf and $$P(X > t)$$, then derive $$E(X) = \frac{1}{\lambda}$$ by integration by parts.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 9  **Type:** derive  **Id:** eaf83b63
**A:** Steps:
1. Integrate the pdf from 0 to $$x$$ for the cdf, and take one minus it for $$P(X > t)$$.
2. For $$E(X)$$, integrate $$x\,\lambda e^{-\lambda x}$$ from 0 to $$\infty$$ by parts, with $$u = x$$ and $$dv = \lambda e^{-\lambda x}\,dx$$.
3. The boundary term is 0, and the integral left over is $$\frac{1}{\lambda}$$.

The cdf, for $$x \ge 0$$:

$$
\begin{aligned}
F(x) &= \int_0^x \lambda e^{-\lambda t}\,dt = 1 - e^{-\lambda x} \\
P(X > t) &= e^{-\lambda t}
\end{aligned}
$$

For the mean, take $$u = x$$ and $$dv = \lambda e^{-\lambda x}\,dx$$, so $$v = -e^{-\lambda x}$$:

$$
\begin{aligned}
E(X) &= \int_0^\infty x\,\lambda e^{-\lambda x}\,dx \\
&= \Big[-x e^{-\lambda x}\Big]_0^\infty + \int_0^\infty e^{-\lambda x}\,dx \\
&= 0 + \frac{1}{\lambda}
\end{aligned}
$$

Parts twice on $$E(X^2)$$ gives $$\frac{2}{\lambda^2}$$, so $$\operatorname{Var}(X) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$$.

### Q: WeBWorK-style. A random variable $$X$$ lives on $$[2, 7]$$ and is described by $$g(x) = 2x - 2$$ there. (a) Show whether $$g$$ is a pdf, and if not find the constant $$c$$ that makes $$c \cdot g(x)$$ one. (b) Find $$P(4 < X < 6)$$. (c) Find $$P(X < 5)$$.
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** WW3  **Type:** derive  **Id:** 71fce2b5
**A:** Steps:
1. Check that $$g \ge 0$$ on $$[2, 7]$$, then integrate it over $$[2, 7]$$. The area is not 1, so $$c$$ is one over the area.
2. Each probability is the integral of $$c \cdot g(x)$$ between its limits. For $$P(X < 5)$$ the lower limit is 2, where the density starts.

(a) $$g \ge 0$$ on $$[2, 7]$$, but its area is not 1, so $$g$$ is not a pdf:

$$
\begin{aligned}
\int_2^7 (2x - 2)\,dx &= \Big[x^2 - 2x\Big]_2^7 \\
&= (49 - 14) - (4 - 4) = 35
\end{aligned}
$$

The normalising constant is $$c = \frac{1}{35}$$, giving $$f(x) = \frac{2x - 2}{35}$$ on $$[2, 7]$$ and 0 elsewhere. Do this step first; every probability below is wrong by a factor of 35 without it.

$$
\begin{aligned}
\text{(b)}\ P(4 < X < 6) &= \frac{1}{35}\Big[x^2 - 2x\Big]_4^6 \\
&= \frac{1}{35}\big[(36 - 12) - (16 - 8)\big] \\
&= \frac{16}{35} \approx 0.457 \\[4pt]
\text{(c)}\ P(X < 5) &= \frac{1}{35}\Big[x^2 - 2x\Big]_2^5 \\
&= \frac{1}{35}(15 - 0) = \frac{15}{35} \approx 0.429
\end{aligned}
$$

The lower limit is 2, where the density starts, not 0; and strict or non-strict inequalities give the same area because $$P$$ at a single point is 0.

### Q: WeBWorK-style. The days $$T$$ a butterfly survives after emerging satisfy $$P(T > t) = \frac{25}{(5 + t)^2}$$ for $$t \ge 0$$. (a) Find the probability it dies within 7 days. (b) After how many days would you expect only 10% of a large brood to be alive? (c) Find the mean lifetime. Three-decimal accuracy.
**Topic:** 3f Continuous cdf in both directions (F as an integral with a dummy variable · differentiate F to get f · one minus F for the upper tail · median and quartiles by solving F)  **Lec:** WW3  **Type:** derive  **Id:** 0bf14222
**A:** Parts:
1. (a) One minus the survival probability at 7 days: $$P(T \le 7) = 1 - \frac{25}{144} = 0.826$$.
2. (b) Solve $$P(T > t) = 0.10$$: $$(5 + t)^2 = 250$$, so $$t = 10.811$$ days.
3. (c) Integrate the survival function from 0 to $$\infty$$: $$E(T) = \int_0^\infty \frac{25}{(5 + t)^2}\,dt = 5.000$$ days.

You are handed the survival function, which is $$1 - F(t)$$, so read everything off it; the longer route to (c) differentiates for the pdf and integrates $$t\,f(t)$$. (a) $$P(T \le 7) = 1 - P(T > 7) = 1 - \frac{25}{144} = 0.826$$. (b) "10% still alive" means $$P(T > t) = 0.10$$, so $$(5 + t)^2 = 250$$, $$5 + t = 15.811$$, $$t = 10.811$$ days. Solve the tail, do not differentiate. (c) Either differentiate to get the pdf $$f(t) = \frac{50}{(5 + t)^3}$$ and integrate $$t \cdot f(t)$$, or use the shortcut for non-negative variables:

$$
\begin{aligned}
E(T) &= \int_0^\infty P(T > t)\,dt = \int_0^\infty \frac{25}{(5 + t)^2}\,dt \\
&= \Big[-\frac{25}{5 + t}\Big]_0^\infty = \frac{25}{5} = 5.000 \text{ days}
\end{aligned}
$$

Both routes give 5; the tail integral is faster. Note the mean (5) is below the 10% survival time (10.8), as it must be for a right-skewed lifetime.

### Q: WeBWorK-style. $$X$$ has pdf $$f(x) = \frac{2}{9}(3 - x)$$ for $$0 \le x \le 3$$ and 0 otherwise. (a) Find $$c$$ to one decimal given $$E(X + c) = 4 \cdot E(X - c)$$. (b) Find $$E(X)$$. (c) Find $$P(X > 1)$$. (d) Find $$\operatorname{Var}(X)$$. (e) Find $$q$$ with $$P(X < q) = \frac{1}{4}$$, to three decimals. (f) Two independent observations are taken; find the probability one is below 1 and the other above 1, order mattering.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** WW3  **Type:** derive  **Id:** 06ee754c
**A:** Steps:
1. Find $$E(X)$$ first by integrating $$x\,f(x)$$, since (a) needs it. (a) then follows from linearity.
2. (c) integrates $$f$$ from 1 to 3.
3. (d) needs $$E(X^2)$$, then the shortcut.
4. (e) sets the cdf equal to $$\frac{1}{4}$$ and keeps the root inside $$[0, 3]$$.
5. (f) multiplies $$P(X < 1)$$ by $$P(X > 1)$$ and doubles it for the two orders.

Get $$E(X)$$ first, since (a) needs it.

$$
\begin{aligned}
\text{(b)}\ E(X) &= \int_0^3 x \cdot \frac{2}{9}(3 - x)\,dx \\
&= \frac{2}{9}\Big[\frac{3x^2}{2} - \frac{x^3}{3}\Big]_0^3 \\
&= \frac{2}{9}(13.5 - 9) = 1.00
\end{aligned}
$$

(a) $$E(X + c) = E(X) + c$$ and $$E(X - c) = E(X) - c$$ by linearity, so $$1 + c = 4(1 - c)$$, $$5c = 3$$, $$c = 0.6$$.

$$
\begin{aligned}
\text{(c)}\ P(X > 1) &= \int_1^3 \frac{2}{9}(3 - x)\,dx \\
&= \frac{2}{9}\Big[3x - \frac{x^2}{2}\Big]_1^3 \\
&= \frac{2}{9}(4.5 - 2.5) = \frac{4}{9} \approx 0.44 \\[4pt]
\text{(d)}\ E(X^2) &= \int_0^3 x^2 \cdot \frac{2}{9}(3 - x)\,dx \\
&= \frac{2}{9}\Big[x^3 - \frac{x^4}{4}\Big]_0^3 \\
&= \frac{2}{9}(27 - 20.25) = 1.5 \\
\operatorname{Var}(X) &= 1.5 - 1^2 = 0.50
\end{aligned}
$$

(e) Solve the cdf for $$\frac{1}{4}$$; the other root, 5.6, is outside $$[0, 3]$$.

$$
\begin{aligned}
F(q) = \int_0^q \frac{2}{9}(3 - x)\,dx &= \frac{6q - q^2}{9} = \frac{1}{4} \\
q^2 - 6q + 2.25 &= 0 \\
q &= \frac{6 - \sqrt{27}}{2} = 0.402
\end{aligned}
$$

(f) $$P(X < 1) = 1 - \frac{4}{9} = \frac{5}{9}$$. With order mattering there are two ways, low-then-high and high-then-low, each with probability $$\frac{5}{9} \cdot \frac{4}{9}$$ by independence, so $$2 \times \frac{20}{81} = \frac{40}{81} \approx 0.49$$. The trap in (f) is reporting only one ordering.

### Q: $$X$$ and $$Y$$ have $$E(X) = 10$$, $$\operatorname{Var}(X) = 16$$, $$E(Y) = 6$$, $$\operatorname{Var}(Y) = 9$$ and $$\operatorname{Cov}(X, Y) = -3$$. (a) Find the mean and variance of $$X + Y$$ and of $$X - Y$$. (b) Find the mean, variance and SD of $$W = 2X - 3Y + 5$$. (c) Which answers in (a) and (b) would change if $$X$$ and $$Y$$ were independent, and to what? (d) $$X_1, \dots, X_{25}$$ is a random sample from the distribution of $$X$$. Find the mean and SD of their total and of their average $$\bar{X}$$.
**Topic:** 3j–k Covariance, sums and the sample mean (Cov as E of XY minus E X times E Y · sign of Cov · the 2ab Cov term · minus signs still add variances · mean μ and variance σ²/n of X̄)  **Lec:** 10  **Type:** apply  **Id:** 3b96e3b7
**A:** Steps:
1. Means follow $$E(aX + bY + c) = aE(X) + bE(Y) + c$$, with no conditions.
2. Variances follow $$a^2\operatorname{Var}(X) + b^2\operatorname{Var}(Y) + 2ab\operatorname{Cov}(X, Y)$$. The constant drops out, and the sign of $$ab$$ affects only the covariance term.
3. Independence makes the covariance 0. That changes variances and never means.
4. A random sample is iid, so the total has variance $$n\sigma^2$$ and the average has variance $$\frac{\sigma^2}{n}$$.

(a)

$$
\begin{aligned}
E(X + Y) &= 16 \\
\operatorname{Var}(X + Y) &= 16 + 9 + 2(-3) = 19 \\
E(X - Y) &= 4 \\
\operatorname{Var}(X - Y) &= 16 + 9 - 2(-3) = 31
\end{aligned}
$$

(b)

$$
\begin{aligned}
E(W) &= 2(10) - 3(6) + 5 = 7 \\
\operatorname{Var}(W) &= 4(16) + 9(9) \\
&\quad + 2(2)(-3)(-3) \\
&= 64 + 81 + 36 = 181 \\
\operatorname{SD}(W) &= \sqrt{181} \approx 13.45
\end{aligned}
$$

(c) Only the variances change, because the covariance term becomes 0. $$\operatorname{Var}(X + Y)$$ and $$\operatorname{Var}(X - Y)$$ both become 25, and $$\operatorname{Var}(W)$$ becomes 145. The means stay 16, 4 and 7.

(d) Write $$T = X_1 + \dots + X_{25}$$ for the total.

$$
\begin{aligned}
E(T) &= 25(10) = 250 \\
\operatorname{Var}(T) &= 25(16) = 400 \\
\operatorname{SD}(T) &= 20 \\
E(\bar{X}) &= 10 \\
\operatorname{Var}(\bar{X}) &= \frac{16}{25} = 0.64 \\
\operatorname{SD}(\bar{X}) &= 0.8
\end{aligned}
$$

Same method as the lecture 10 deck's Examples 8 and 9 and its slides on sums and averages.

### Q: Each year's highest flood level $$X$$ on a river is uniform on $$[0, 10]$$ metres, independently across years. Let $$V$$ be the highest level over the next 5 years. Find the cdf of $$V$$, $$P(V > 8)$$, the pdf of $$V$$ and $$E(V)$$.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 10  **Type:** apply  **Id:** a044dd39
**A:** Steps:
1. One year's cdf is $$\frac{v}{10}$$ on $$[0, 10]$$.
2. The 5-year maximum is at most $$v$$ only if every year's level is, so independence gives $$F_V(v) = \left(\frac{v}{10}\right)^5$$.
3. $$P(V > 8) = 1 - F_V(8)$$.
4. Differentiate for the pdf, then integrate $$v\,f_V(v)$$ for $$E(V)$$.

$$F_X(v) = \frac{v}{10}$$ on $$[0, 10]$$, so on $$[0, 10]$$, with $$F_V = 0$$ below 0 and 1 above 10:

$$
\begin{aligned}
F_V(v) &= \left(\frac{v}{10}\right)^5 \\
P(V > 8) &= 1 - 0.8^5 = 1 - 0.328 = 0.672 \\
f_V(v) &= 5\left(\frac{v}{10}\right)^4 \frac{1}{10} = \frac{5v^4}{10^5} \\
E(V) &= \int_0^{10} v \cdot \frac{5v^4}{10^5}\,dv \\
&= \frac{5}{10^5} \cdot \frac{10^6}{6} \approx 8.33 \text{ metres}
\end{aligned}
$$

That is well above one year's mean of 5.

### Q: Each of three components has a lifetime $$X$$, in years, with pdf $$f(x) = \frac{x}{2}$$ for $$0 \le x \le 2$$, and the three lifetimes are independent. (a) Find the cdf $$F$$ of one lifetime. (b) The three are connected in parallel, with system lifetime $$V$$. Find the cdf of $$V$$ and $$P(V > 1.5)$$. (c) Find the pdf of $$V$$ and $$E(V)$$, and compare $$E(V)$$ with $$E(X)$$. (d) If the three were connected in series instead, with system lifetime $$U$$, find $$P(U > 1)$$.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 10  **Type:** apply  **Id:** 81923c90
**A:** Steps:
1. Integrate the pdf for one component's cdf.
2. A parallel system runs until its last component fails, so $$V$$ is the maximum. $$V \le v$$ exactly when all three lifetimes are at most $$v$$, and independence gives $$F_V(v) = [F(v)]^3$$.
3. Differentiate with the chain rule for $$f_V$$, then integrate $$v\,f_V(v)$$.
4. A series system stops at the first failure, so $$U$$ is the minimum. $$U > u$$ exactly when all three last past $$u$$.

(a) $$F(x) = \int_0^x \frac{t}{2}\,dt = \frac{x^2}{4}$$ on $$[0, 2]$$, with 0 below and 1 above.

(b) On $$[0, 2]$$:

$$
\begin{aligned}
F_V(v) &= \left(\frac{v^2}{4}\right)^3 = \frac{v^6}{64} \\
P(V > 1.5) &= 1 - 0.5625^3 \\
&= 1 - 0.178 = 0.822
\end{aligned}
$$

(c)

$$
\begin{aligned}
f_V(v) &= 3\left(\frac{v^2}{4}\right)^2 \frac{v}{2} = \frac{3v^5}{32} \\
E(V) &= \int_0^2 \frac{3v^6}{32}\,dv = \frac{3}{32} \cdot \frac{128}{7} \\
&= \frac{12}{7} \approx 1.71 \text{ years} \\
E(X) &= \int_0^2 \frac{x^2}{2}\,dx = \frac{4}{3} \approx 1.33 \text{ years}
\end{aligned}
$$

The parallel system outlasts a single component on average, because it keeps running while any one of the three survives.

(d)

$$
\begin{aligned}
P(U > 1) &= \big[1 - F(1)\big]^3 \\
&= \left(\frac{3}{4}\right)^3 = \frac{27}{64} \approx 0.422
\end{aligned}
$$

Same method as the lecture 10 deck's maximum slides and the minimum on the lecture 10 page.

### Q: WeBWorK 4-style. A project is due in 36 hours. You and your partner each write part of it, working independently. Your time is uniform on 20 to 40 hours and your partner's is uniform on 25 to 45 hours. (a) Find the mean and SD of your partner's time. (b) Find the probability the project is late, meaning the later of the two finishes after 36 hours. (c) At hour 36 the project is not done and you get a 4-hour extension. Find the probability you now finish on time.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** WW4  **Type:** apply  **Id:** d761fc6d
**A:** Steps:
1. Use the uniform mean $$\frac{a + b}{2}$$ and SD $$\frac{b - a}{\sqrt{12}}$$.
2. The team's time is the maximum of the two, so $$P(\max \le t)$$ is the product of the two uniform cdfs at $$t$$.
3. Late means $$1 - P(\max \le 36)$$.
4. The extension is a conditional probability: $$P(\max \le 40 \mid \max > 36)$$.

(a) For the partner, $$a = 25$$ and $$b = 45$$:

$$
\begin{aligned}
\mu &= \frac{25 + 45}{2} = 35 \text{ h} \\
\sigma &= \frac{20}{\sqrt{12}} \approx 5.77 \text{ h}
\end{aligned}
$$

(b) Each uniform cdf is the fraction of its interval below $$t$$:

$$
\begin{aligned}
P(\max \le 36) &= \frac{16}{20} \times \frac{11}{20} \\
&= 0.8 \times 0.55 = 0.44 \\
P(\text{late}) &= 1 - 0.44 = 0.56
\end{aligned}
$$

(c) By hour 40 you are certainly done, so only the partner matters:

$$
\begin{aligned}
P(\max \le 40) &= 1 \times \frac{15}{20} = 0.75 \\
P(\text{on time}) &= \frac{0.75 - 0.44}{1 - 0.44} \\
&= \frac{0.31}{0.56} \approx 0.554
\end{aligned}
$$

The common mistake in (c) is to answer 0.75, which forgets that you already know the project was not done by hour 36.

### Q: WeBWorK 4-style. Daily electricity use $$X$$ (kWh) has pdf $$f(x) = \frac{25}{x^2}$$ for $$20 \le x \le 100$$ and 0 otherwise. (a) Check that this is a valid pdf. (b) Find $$P(X > 80)$$ to two decimals. (c) Find the median.
**Topic:** 3c Continuous random variables and the pdf (probability as area · f ≥ 0 and total area 1 · find the constant · endpoints do not matter · P at a point is 0)  **Lec:** WW4  **Type:** apply  **Id:** af2cee3d
**A:** Parts:
1. (a) $$f \ge 0$$ and its integral over the whole support is $$25\left(\frac{1}{20} - \frac{1}{100}\right) = 1$$, so it is a valid pdf.
2. (b) Integrate from 80 to the top of the support: $$P(X > 80) = 25\left(\frac{1}{80} - \frac{1}{100}\right) \approx 0.06$$.
3. (c) Write the cdf and solve $$F(m) = 25\left(\frac{1}{20} - \frac{1}{m}\right) = 0.5$$, so $$m \approx 33.3$$ kWh.

The antiderivative of $$\frac{25}{x^2}$$ is $$-\frac{25}{x}$$.

$$
\begin{aligned}
\int_{20}^{100} \frac{25}{x^2}\,dx &= 25\left(\frac{1}{20} - \frac{1}{100}\right) \\
&= 25(0.04) = 1 \\
P(X > 80) &= 25\left(\frac{1}{80} - \frac{1}{100}\right) \\
&= 25(0.0025) \approx 0.06
\end{aligned}
$$

For the median, $$F(m) = 25\left(\frac{1}{20} - \frac{1}{m}\right)$$:

$$
\begin{aligned}
25\left(\frac{1}{20} - \frac{1}{m}\right) &= 0.5 \\
\frac{1}{m} &= 0.05 - 0.02 = 0.03 \\
m &\approx 33.3 \text{ kWh}
\end{aligned}
$$

The upper limit is 100, not infinity; integrating to infinity gives 0.31 instead of 0.06.

### Q: $$X$$ has pdf $$f(x) = \frac{3x^2}{16}$$ for $$-2 \le x \le 2$$ and 0 otherwise, and $$Y = X^2$$. (a) Find the cdf and pdf of $$Y$$ with their support. (b) Find $$P(Y > 1)$$. (c) Check (b) directly from the distribution of $$X$$.
**Topic:** 3l Functions of one random variable (cdf method: F_Y from F_X · differentiate for the pdf · the new support · Y = X² needs both roots)  **Lec:** 12  **Type:** derive  **Id:** 494809c1
**A:** Steps:
1. The support of $$Y$$ is the image of $$[-2, 2]$$ under squaring, $$[0, 4]$$.
2. Write $$F_Y(y) = P(-\sqrt{y} \le X \le \sqrt{y})$$ and integrate $$f$$ between the two roots.
3. Differentiate $$F_Y$$ for the pdf and check its area is 1.
4. $$P(Y > 1) = 1 - F_Y(1)$$, then check it as $$P(|X| > 1)$$ from $$f$$.

(a) The cdf, for $$0 \le y \le 4$$:

$$
\begin{aligned}
F_Y(y) &= \int_{-\sqrt{y}}^{\sqrt{y}} \frac{3t^2}{16}\,dt \\
&= \left[\frac{t^3}{16}\right]_{-\sqrt{y}}^{\sqrt{y}} \\
&= \frac{2y^{3/2}}{16} = \frac{y^{3/2}}{8}
\end{aligned}
$$

The pdf is the derivative, $$f_Y(y) = \frac{3}{16}\sqrt{y}$$ for $$0 \le y \le 4$$ and 0 otherwise. Check: $$\int_0^4 \frac{3}{16}\sqrt{y}\,dy = \frac{3}{16} \cdot \frac{2}{3} \cdot 8 = 1$$.

(b) and (c):

$$
\begin{aligned}
P(Y > 1) &= 1 - F_Y(1) = 1 - \frac{1}{8} = \frac{7}{8} \\[4pt]
P(|X| > 1) &= 2\int_1^2 \frac{3x^2}{16}\,dx \\
&= 2 \cdot \frac{8 - 1}{16} = \frac{7}{8}
\end{aligned}
$$

The two agree. The common error is $$F_Y(y) = F_X(\sqrt{y})$$, which gives $$\frac{y^{3/2} + 8}{16}$$, a cdf that is already $$\frac{1}{2}$$ at $$y = 0$$.

### Q: $$X_1 \sim U(10, 30)$$ and $$X_2 \sim U(25, 40)$$ are independent, and $$Y = \max\{X_1, X_2\}$$. (a) Write the cdf of $$Y$$ on every piece. (b) Differentiate for the pdf and check that its area is 1. (c) Find $$P(Y \le 28)$$.
**Topic:** 3m–n Maximum and minimum of independent random variables (cdf of the max is the product of the cdfs · pdf by the chain rule · parallel lifetime is the max · series lifetime is the min · flood levels)  **Lec:** 12  **Type:** apply  **Id:** 89e4a754
**A:** Steps:
1. Write each uniform's cdf with the regions where it is 0 and where it is 1.
2. The support of $$Y$$ is $$[25, 40]$$, because $$Y \ge X_2 \ge 25$$ and both variables are at most 40.
3. Multiply the cdfs. On $$[25, 30]$$ both are linear; on $$(30, 40]$$ $$F_{X_1} = 1$$.
4. Differentiate each piece, the middle one by the product rule, and add the two areas.
5. $$P(Y \le 28) = F_Y(28)$$ from the middle piece.

(a) $$F_{X_1}(y) = \frac{y - 10}{20}$$ on $$[10, 30]$$ and $$F_{X_2}(y) = \frac{y - 25}{15}$$ on $$[25, 40]$$, each 0 below its interval and 1 above it.

$$
F_Y(y) =
\begin{cases}
0 & y < 25 \\[2pt]
\dfrac{(y - 10)(y - 25)}{300} & 25 \le y \le 30 \\[6pt]
\dfrac{y - 25}{15} & 30 < y \le 40 \\[6pt]
1 & y > 40
\end{cases}
$$

(b) The product rule on the middle piece, then the constant piece:

$$
\begin{aligned}
f_Y(y) &= \frac{(y - 25) + (y - 10)}{300} \\
&= \frac{2y - 35}{300} \quad (25 \le y \le 30) \\[4pt]
f_Y(y) &= \frac{1}{15} \quad (30 < y \le 40)
\end{aligned}
$$

Area check:

$$
\begin{aligned}
\int_{25}^{30} \frac{2y - 35}{300}\,dy &= \left[\frac{y^2 - 35y}{300}\right]_{25}^{30} \\
&= \frac{-150 + 250}{300} = \frac{1}{3} \\[4pt]
\int_{30}^{40} \frac{1}{15}\,dy &= \frac{10}{15} = \frac{2}{3}
\end{aligned}
$$

(c) 28 is in the middle piece:

$$
\begin{aligned}
P(Y \le 28) &= \frac{(28 - 10)(28 - 25)}{300} \\
&= \frac{18 \times 3}{300} = 0.18
\end{aligned}
$$

### Q: $$X \sim U(1, 3)$$ and $$Y = X^3$$. (a) Find the cdf and pdf of $$Y$$ with their support by the cdf method. (b) Find $$P(Y > 8)$$ and the median of $$Y$$. (c) Explain why the pdf of $$Y$$ is not constant even though the pdf of $$X$$ is.
**Topic:** 3l Functions of one random variable (cdf method: F_Y from F_X · differentiate for the pdf · the new support · Y = X² needs both roots)  **Lec:** 12  **Type:** derive  **Id:** 5146f9f1
**A:** Steps:
1. The support of $$Y$$ is the image of $$[1, 3]$$ under cubing, $$[1, 27]$$.
2. Cubing is increasing, so $$X^3 \le y$$ exactly when $$X \le y^{1/3}$$, and $$F_Y(y) = F_X(y^{1/3})$$.
3. Differentiate for the pdf and check its area.
4. $$P(Y > 8) = 1 - F_Y(8)$$; the median solves $$F_Y(m) = 0.5$$.

(a) $$F_X(x) = \frac{x - 1}{2}$$ on $$[1, 3]$$.

$$
\begin{aligned}
F_Y(y) &= P(X \le y^{1/3}) \\
&= \frac{y^{1/3} - 1}{2} \quad (1 \le y \le 27) \\[4pt]
f_Y(y) &= \frac{1}{2} \cdot \frac{1}{3}y^{-2/3} \\
&= \frac{1}{6}y^{-2/3}
\end{aligned}
$$

So $$f_Y(y) = \frac{1}{6}y^{-2/3}$$ for $$1 \le y \le 27$$ and 0 otherwise. Check: $$\int_1^{27} \frac{1}{6}y^{-2/3}\,dy = \frac{1}{6} \cdot 3\big[y^{1/3}\big]_1^{27} = \frac{1}{2}(3 - 1) = 1$$.

(b)

$$
\begin{aligned}
P(Y > 8) &= 1 - \frac{8^{1/3} - 1}{2} \\
&= 1 - \frac{2 - 1}{2} = \frac{1}{2} \\[4pt]
\frac{m^{1/3} - 1}{2} &= 0.5 \\
m^{1/3} &= 2, \quad m = 8
\end{aligned}
$$

The median of $$Y$$ is the cube of the median of $$X$$, which is 2, because an increasing function carries the median across.

(c) Cubing stretches the axis unevenly. An interval of $$y$$ values near 27 comes from a much shorter interval of $$x$$ values than an interval of the same length near 1, so the probability per unit of $$y$$ falls as $$y$$ grows: $$f_Y(1) = \frac{1}{6}$$ and $$f_Y(27) = \frac{1}{54}$$. The factor $$\frac{1}{3}y^{-2/3}$$ from the chain rule is that stretch.

### Q: Battery lifetimes are $$N(1200, 150^2)$$ hours. Find the proportion that fail before 1000 hours, the proportion that last between 1050 and 1400 hours, and the lifetime that only the longest-lasting 10% exceed. Use Table A.
**Topic:** 3p Z-scores and standard Normal calculations (z = (x - μ)/σ counts standard deviations from the mean · Table A gives the area to the left · between two values subtract · upper tail is one minus · backward: find z from the proportion then unstandardise · pnorm)  **Lec:** 13  **Type:** apply  **Id:** fefb8722
**A:** Steps:
1. Standardise each boundary with $$z = \frac{x - 1200}{150}$$ and draw the area wanted.
2. Read each left area off Table A; subtract for a between, use one minus for an upper tail.
3. For the 90th percentile find the $$z$$ with left area 0.90, then unstandardise with $$x = 1200 + 150z$$.

$$
\begin{aligned}
P(X < 1000) &= P(Z < -1.33) = 0.0918 \\[4pt]
P(1050 < X < 1400) &= P(-1.00 < Z < 1.33) \\
&= 0.9082 - 0.1587 = 0.7495 \\[4pt]
P(Z < z) = 0.90 &\Rightarrow z = 1.28 \\
x &= 1200 + 1.28 \times 150 = 1392
\end{aligned}
$$

About 9.2% fail before 1000 hours, about 75% last between 1050 and 1400 hours, and only the top 10% last beyond about 1392 hours.

### Q: A continuous random variable $$X$$ has pdf $$f(x) = e^{-(x - 3)}$$ for $$x \ge 3$$ and 0 elsewhere. (a) Verify that $$f$$ is a pdf. (b) Find the cdf $$F(x)$$ for every real $$x$$. (c) Find $$P(2 < X < 5)$$ from the cdf, then check it by integrating the pdf. (d) Find the median of $$X$$.
**Topic:** 3g–i Mean, variance, uniform and exponential (E and Var by integration · the shortcut · uniform mean and variance · exponential mean and variance by parts · median from F)  **Lec:** 13  **Type:** derive  **Id:** 15af5e1a
**A:** Steps:
1. Check $$f(x) \ge 0$$ everywhere and integrate the pdf over its support to get 1.
2. Integrate the pdf from the start of the support to $$x$$ for the cdf, and write the 0 case for $$x$$ below the support.
3. Read the probability as $$F(5) - F(2)$$, remembering that $$F(2) = 0$$, then integrate the pdf from 3 to 5 as the check.
4. Set $$F(m) = 0.5$$ and solve for $$m$$.

(a) $$e^{-(x-3)} > 0$$ for every $$x \ge 3$$, and the total area is 1.

$$
\begin{aligned}
\int_{3}^{\infty} e^{-(x-3)}\,dx &= \left[-e^{-(x-3)}\right]_{3}^{\infty} \\
&= 0 - (-1) = 1
\end{aligned}
$$

(b) The cdf has two cases, and the "0 below the support" case is part of the answer.

$$
F(x) =
\begin{cases}
0 & x < 3 \\
1 - e^{-(x-3)} & x \ge 3
\end{cases}
$$

(c) Since 2 is below the support, $$F(2) = 0$$.

$$
\begin{aligned}
P(2 < X < 5) &= F(5) - F(2) \\
&= 1 - e^{-2} \\
&\approx 0.865
\end{aligned}
$$

The check integrates the pdf from 3 to 5, because the pdf is 0 between 2 and 3, and gives the same $$1 - e^{-2}$$.

(d) Solve $$F(m) = 0.5$$.

$$
\begin{aligned}
1 - e^{-(m-3)} &= 0.5 \\
e^{-(m-3)} &= 0.5 \\
m &= 3 + \ln 2 \approx 3.693
\end{aligned}
$$

- Common slip: treating the lower limit as 0 instead of 3. The support starts at 3, so every integral starts there and $$F$$ is 0 before it.

### Q: Adult passenger weight on a regional airline is about $$N(78, 12^2)$$ kg. (a) Find the probability that one passenger weighs between 60 kg and 95 kg. (b) A 40-seat plane has a passenger weight limit of 3300 kg. Find the probability that a full flight exceeds it, once through the total and once through the sample mean, and show the two z-values agree. (c) Find the weight that only the heaviest 5% of passengers exceed.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** 14  **Type:** apply  **Id:** fd3b22e0
**A:** Parts:
1. (a) Standardise both ends and subtract the two Table A areas: $$\Phi(1.42) - \Phi(-1.50) = 0.8554$$.
2. (b) Total route: by Fact 2, $$T \sim N(40 \times 78,\; 40 \times 144) = N(3120, 5760)$$, so $$P(T > 3300) = P(Z > 2.37) = 0.0089$$.
3. (b) Mean route: $$\bar{X} \sim N(78, \frac{144}{40})$$ and the limit becomes $$\frac{3300}{40} = 82.5$$, giving the same $$z = 2.37$$.
4. (c) Find the $$z$$ with 0.95 to its left, 1.645, and unstandardise: $$78 + 1.645 \times 12 = 97.7$$ kg.

(a)

$$
\begin{aligned}
z_{60} &= \frac{60 - 78}{12} = -1.50 \\
z_{95} &= \frac{95 - 78}{12} = 1.42 \\
P(60 < X < 95) &= \Phi(1.42) - \Phi(-1.50) \\
&= 0.9222 - 0.0668 = 0.8554
\end{aligned}
$$

(b) Total route. $$T = X_1 + \cdots + X_{40} \sim N(40 \times 78,\; 40 \times 144) = N(3120, 5760)$$, so $$\operatorname{SD}(T) = \sqrt{5760} = 75.89$$.

$$
\begin{aligned}
P(T > 3300) &= P\!\left(Z > \frac{3300 - 3120}{75.89}\right) \\
&= P(Z > 2.37) \\
&= 1 - 0.9911 = 0.0089
\end{aligned}
$$

Mean route. The total exceeds 3300 exactly when the mean exceeds $$\frac{3300}{40} = 82.5$$. $$\bar{X} \sim N(78, \frac{144}{40}) = N(78, 3.6)$$, $$\operatorname{SD}(\bar{X}) = 1.897$$.

$$
z = \frac{82.5 - 78}{1.897} = 2.37
$$

The same $$z$$, so the same 0.0089. Dividing numerator and denominator of the total's z by 40 gives the mean's z, which is why the routes always agree.

(c) The area 0.95 to the left sits between 1.64 and 1.65 in Table A, so $$z = 1.645$$.

$$
x = 78 + 1.645 \times 12 = 97.7 \text{ kg}
$$

Common slips: using $$40 \times 12$$ or $$40^2 \times 144$$ for the total's spread (the right variance is $$40 \times 144$$ because independent variances add once each), and standardising the mean with $$\sigma$$ instead of $$\frac{\sigma}{\sqrt{n}}$$.

### Q: WeBWorK-style. Two battery types for a chainsaw have independent Normal lifetimes before recharge: Duxcell with mean 12 and standard deviation 2.5 minutes, Infinitycell with mean 20 and standard deviation 4 minutes. (a) Find the probability a Duxcell lasts longer than an Infinitycell. (b) Find the probability an Infinitycell lasts more than twice as long as a Duxcell. (c) Two Duxcells are used one after the other. How long a job finishes on them with probability 0.75?
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** WW5  **Type:** apply  **Id:** 3a773fcd
**A:** Parts:
1. (a) $$D - I \sim N(-8,\; 6.25 + 16) = N(-8, 22.25)$$, so $$P(D > I) = P(D - I > 0) = P(Z > 1.70) = 0.0446$$.
2. (b) $$I - 2D \sim N(-4,\; 16 + 4 \times 6.25) = N(-4, 41)$$, so $$P(I > 2D) = P(Z > 0.62) = 0.2676$$.
3. (c) $$T = D_1 + D_2 \sim N(24, 12.5)$$, and $$P(T \ge t) = 0.75$$ makes $$t$$ the 25th percentile: $$t = 24 - 0.6745 \times 3.536 = 21.6$$ minutes.

Turn each comparison into one linear combination of the two variables, which is Normal because the parts are independent Normals. Its mean follows the coefficients; its variance follows the squared coefficients, and the variances add even when the combination subtracts. Then standardise and read $$\Phi$$, or go backward from the probability to $$z$$ for part (c).

Let $$D \sim N(12, 2.5^2)$$ and $$I \sim N(20, 4^2)$$.

(a) $$P(D > I) = P(D - I > 0)$$, and $$D - I \sim N(-8,\; 6.25 + 16) = N(-8, 22.25)$$ with standard deviation 4.717.

$$
\begin{aligned}
P(D - I > 0) &= P\!\left(Z > \frac{0 + 8}{4.717}\right) \\
&= P(Z > 1.70) \\
&= 1 - 0.9554 = 0.0446
\end{aligned}
$$

(b) $$P(I > 2D) = P(I - 2D > 0)$$, and $$I - 2D \sim N(20 - 24,\; 16 + 4 \times 6.25) = N(-4, 41)$$ with standard deviation 6.403.

$$
\begin{aligned}
P(I - 2D > 0) &= P\!\left(Z > \frac{4}{6.403}\right) \\
&= P(Z > 0.62) \\
&= 1 - 0.7324 = 0.2676
\end{aligned}
$$

(c) The job time is $$T = D_1 + D_2 \sim N(24,\; 2 \times 6.25) = N(24, 12.5)$$ with standard deviation 3.536. Finishing with probability 0.75 means $$P(T \ge t) = 0.75$$, so $$t$$ is the 25th percentile, $$z = -0.6745$$.

$$
\begin{aligned}
t &= 24 - 0.6745 \times 3.536 \\
&= 21.6 \text{ minutes}
\end{aligned}
$$

The variance in (c) is $$2\sigma^2$$, not $$(2\sigma)^2$$: two different batteries, not one battery doubled. In (b) the coefficient 2 is squared in the variance, so $$2D$$ contributes $$4 \times 6.25$$.

### Q: WeBWorK-style. Alice's walk to the bus stop is $$N(10, 3)$$ in minutes with variance 3, the wait is Normal with mean 5 and standard deviation 2, the bus ride is Normal with mean 22 and standard deviation 4, and the walk from the loop to the lecture is $$N(15, 5)$$ with variance 5. The four legs are independent. (a) Find the mean of her total travel time. (b) Find its standard deviation. (c) Class starts at 8:00 sharp and she leaves at 7:00. Find the probability she is not late.
**Topic:** 3o Linear combinations of Normals and the sample mean (aX + b stays Normal · independent sums: means add with the coefficients, variances with squared coefficients · identically distributed collapse · X̄ ~ N(μ, σ²/n) · total and mean routes give the same z · φ and Φ)  **Lec:** WW5  **Type:** apply  **Id:** 54d68496
**A:** Steps:
1. The total is a sum of independent Normals, so it is Normal; add the means.
2. Add the variances, converting each standard deviation to a variance first, then take the square root once at the end.
3. "Not late" is $$T \le 60$$: standardise and read $$\Phi$$.

(a) $$E(T) = 10 + 5 + 22 + 15 = 52$$ minutes.

(b) The variances are 3, $$2^2 = 4$$, $$4^2 = 16$$ and 5.

$$
\begin{aligned}
\operatorname{Var}(T) &= 3 + 4 + 16 + 5 = 28 \\
\operatorname{SD}(T) &= \sqrt{28} = 5.29
\end{aligned}
$$

(c)

$$
\begin{aligned}
P(T \le 60) &= P\!\left(Z \le \frac{60 - 52}{5.29}\right) \\
&= P(Z \le 1.51) \\
&= 0.93
\end{aligned}
$$

The miss to watch for is mixing the two kinds of given numbers: two legs give a variance and two give a standard deviation, and adding standard deviations (3 + 2 + 4 + 5) is wrong either way.

### Q: A quiz has 8 multiple-choice questions with 4 options each, and a student guesses every answer at random. Let $$X$$ be the number of correct answers. (a) Name the distribution of $$X$$ and check the assumptions. (b) Find $$P(X = 2)$$. (c) Find $$P(X \ge 1)$$. (d) Find $$E(X)$$ and $$\operatorname{SD}(X)$$. (e) The pass mark is 50%. Is a guesser expected to pass?
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 15  **Type:** apply  **Id:** ca4deec7
**A:** Steps:
1. Check the three Binomial assumptions and write down $$n$$ and $$p$$.
2. Use the pmf for one value; use the complement of $$X = 0$$ for "at least one".
3. Mean $$np$$, variance $$np(1 - p)$$, then the square root once.
4. Compare the expected score with the pass mark.

(a) Each question is one trial with two outcomes, right or wrong; the guesses are independent; each has the same chance $$p = \frac{1}{4}$$. So $$X \sim \text{Bin}(8, 0.25)$$.

(b)

$$
\begin{aligned}
P(X = 2) &= \binom{8}{2} 0.25^{2} \times 0.75^{6} \\
&= 28 \times 0.0625 \times 0.1780 \\
&= 0.3115
\end{aligned}
$$

(c)

$$
\begin{aligned}
P(X \ge 1) &= 1 - P(X = 0) \\
&= 1 - 0.75^{8} \\
&= 1 - 0.1001 = 0.8999
\end{aligned}
$$

(d)

$$
\begin{aligned}
E(X) &= 8 \times 0.25 = 2 \\
\operatorname{Var}(X) &= 8 \times 0.25 \times 0.75 = 1.5 \\
\operatorname{SD}(X) &= \sqrt{1.5} = 1.22
\end{aligned}
$$

(e) No. The expected score is 2 of 8, which is 25%, half the pass mark. The miss to watch for in (c) is adding $$P(X = 1)$$ through $$P(X = 8)$$ one by one instead of using the complement.

### Q: 25% of drivers come to a complete stop at a flashing red light, and 12 drivers are chosen at random. Find the probability that (a) exactly 2 stop, (b) fewer than 2 stop, (c) at most 3 stop, (d) at least 2 stop. Then give (e) the expected number who stop and (f) its standard deviation.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 16  **Type:** apply  **Id:** 113dac01
**A:** Steps:
1. Name the model, $$X \sim \text{Bin}(12, 0.25)$$, and check the assumptions.
2. Compute $$P(X = 0)$$ to $$P(X = 3)$$ once; every part reuses them.
3. "Fewer than 2" is two terms, "at most 3" is four, "at least 2" is the complement of "fewer than 2".
4. Mean $$np$$, then $$\sqrt{np(1 - p)}$$.

The four pmf values:

$$
\begin{aligned}
P(X = 0) &= 0.75^{12} = 0.0317 \\
P(X = 1) &= 12(0.25)(0.75)^{11} = 0.1267 \\
P(X = 2) &= 66(0.25)^2(0.75)^{10} = 0.2323 \\
P(X = 3) &= 220(0.25)^3(0.75)^9 = 0.2581
\end{aligned}
$$

- (a) $$P(X = 2) = 0.2323$$.
- (b) $$P(X < 2) = 0.0317 + 0.1267 = 0.1584$$.
- (c) $$P(X \le 3) = 0.1584 + 0.2323 + 0.2581 = 0.6488$$.
- (d) $$P(X \ge 2) = 1 - 0.1584 = 0.8416$$.
- (e) $$E(X) = 12 \times 0.25 = 3$$.
- (f) $$\operatorname{SD}(X) = \sqrt{12 \times 0.25 \times 0.75} = 1.5$$.

### Q: Activity 7 with new numbers. Each quiz question has 5 options and a student guesses every answer independently; passing needs at least half right. (a) Write the full pmf of the score on a 4-question quiz and the expected score. (b) Find the probability of passing the 4-question quiz. (c) Find the probability of passing a 10-question quiz, and compare.
**Topic:** 3q–s Bernoulli and Binomial distributions (Bernoulli: 1 on success, pmf p^x(1 − p)^(1 − x), mean p, variance p(1 − p) · Binomial counts successes in n independent trials with one p · pmf C(n, x) p^x (1 − p)^(n − x), one order times the number of orders · mean np, variance np(1 − p) · three assumptions · the 10% condition for sampling without replacement)  **Lec:** 17  **Type:** apply  **Id:** b37ac21b
**A:** Steps:
1. One question is Bernoulli with $$p = 0.2$$; the score is $$\text{Bin}(n, 0.2)$$.
2. Compute each pmf value for $$n = 4$$ and check they add to 1.
3. Passing 4 questions is $$X \ge 2$$; passing 10 is $$X \ge 5$$, one minus the terms for 0 to 4.
4. Compare the two answers and say why.

(a) For $$X \sim \text{Bin}(4, 0.2)$$:

| Score | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Probability | 0.4096 | 0.4096 | 0.1536 | 0.0256 | 0.0016 |

The expected score is $$4 \times 0.2 = 0.8$$.

(b) $$P(X \ge 2) = 0.1536 + 0.0256 + 0.0016 = 0.1808$$.

(c) For $$\text{Bin}(10, 0.2)$$, $$P(X \ge 5) = 1 - P(X \le 4) = 0.0328$$. Guessing passes the short quiz about five times as often, because a longer quiz pulls the score toward its expected 20%.

### Q: 2% of items from a line are defective, and a sample of 150 is taken. (a) Find the exact probability that more than 2 are defective. (b) Check the conditions and find the Poisson approximation to the same probability. (c) How close is the approximation?
**Topic:** 3bb Poisson approximation to the Binomial (n ≥ 20 and np < 5 · λ = np · check both conditions first · exact Binomial against the approximation)  **Lec:** 18  **Type:** apply  **Id:** 2c359f3c
**A:** Steps:
1. Exact: $$X \sim \text{Bin}(150, 0.02)$$; one minus the terms for 0, 1 and 2.
2. Check $$n \ge 20$$ and $$np < 5$$, then set $$\lambda = np$$.
3. Approximate: one minus the Poisson terms for 0, 1 and 2.
4. Compare.

(a)

$$
\begin{aligned}
P(X \le 2) &= 0.98^{150} + 150(0.02)(0.98)^{149} \\
&\quad + \binom{150}{2}(0.02)^2(0.98)^{148} \\
&= 0.4209 \\
P(X > 2) &= 0.5791
\end{aligned}
$$

(b) $$n = 150 \ge 20$$ and $$np = 3 < 5$$, so use $$\text{Poisson}(3)$$:

$$
\begin{aligned}
P(X > 2) &\approx 1 - e^{-3}\left(1 + 3 + \frac{9}{2}\right) \\
&= 0.5768
\end{aligned}
$$

(c) The two differ by about 0.002.

### Q: The time to be served at a coffee counter is exponential with mean 4 minutes. Find the probability that a customer is served in under 2 minutes on at least four of the next five days.
**Topic:** 3w–aa Poisson process and Poisson distribution (counts in a fixed interval at a constant rate · pmf λ^x e^(−λ)/x! · mean and variance both λ · the rate scales with the interval, λt · four process properties · the time between events is exponential with mean 1/λ)  **Lec:** 18  **Type:** apply  **Id:** 3711b308
**A:** Steps:
1. Turn the mean into a rate: $$\lambda = \frac{1}{4}$$.
2. One day: $$p = P(X < 2) = F(2)$$ from the exponential cdf.
3. The number of quick days $$Y$$ out of 5 is $$\text{Bin}(5, p)$$.
4. At least four is $$P(Y = 4) + P(Y = 5)$$.

$$
\begin{aligned}
p &= 1 - e^{-2/4} = 0.3935 \\[4pt]
P(Y \ge 4) &= \binom{5}{4}p^4(1 - p) + p^5 \\
&= 0.0727 + 0.0094 \\
&= 0.0821
\end{aligned}
$$

The usual miss is using the mean 4 as the rate, which gives $$1 - e^{-8}$$.

### Q: Activity 6 with new numbers. A region's 80 recorded recurrence intervals between earthquakes give an estimated rate of 0.32 per year, and the intervals are modelled as exponential. (a) Find the probability that the next interval is shorter than 9 months. (b) The histogram's bars past 4 years are: 4 to 6 years, density 0.07; 6 to 8, density 0.035; 8 to 12, density 0.0125; 12 to 16, density 0.005. Find the observed proportion of intervals longer than 4 years and the model's value. (c) Using a Poisson count, find the probability of no earthquakes in 4 years. (d) Explain why (b) and (c) give the same model value. (e) An earthquake has just occurred. Find the probability of waiting more than 25 years for the 8th earthquake after it.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** 19  **Type:** apply  **Id:** b5ddb066
**A:** Steps:
1. Convert months to years, then use the exponential cdf.
2. Observed proportion is the sum of density times width; model value is $$e^{-\lambda t}$$.
3. The count in $$t$$ years is $$\text{Poisson}(\lambda t)$$; take its zero term.
4. Say the two events are the same event.
5. Translate "the 8th event after 25 years" into "at most 7 events in 25 years" and sum eight Poisson terms.

(a) $$t = \frac{9}{12} = 0.75$$ years.

$$
\begin{aligned}
P(T < 0.75) &= 1 - e^{-0.32 \times 0.75} \\
&= 1 - e^{-0.24} = 0.2134
\end{aligned}
$$

(b) Observed:

$$
\begin{aligned}
0.07 \times 2 &= 0.14 \\
0.035 \times 2 &= 0.07 \\
0.0125 \times 4 &= 0.05 \\
0.005 \times 4 &= 0.02 \\
\text{total} &= 0.28
\end{aligned}
$$

Model: $$P(T > 4) = e^{-0.32 \times 4} = e^{-1.28} = 0.2780$$. The sample proportion is close to the model.

(c) $$X \sim \text{Poisson}(0.32 \times 4 = 1.28)$$, so $$P(X = 0) = e^{-1.28} = 0.2780$$.

(d) Waiting more than 4 years for the next earthquake is the event of no earthquakes in 4 years, so $$P(T > 4) = P(X = 0)$$ and both are $$e^{-1.28}$$.

(e) The 8th earthquake is more than 25 years away exactly when at most 7 fall in the next 25 years. $$Y \sim \text{Poisson}(0.32 \times 25 = 8)$$:

$$
\begin{aligned}
P(Y \le 7) &= \sum_{y = 0}^{7} \frac{e^{-8} \times 8^y}{y!} \\
&= e^{-8}(1 + 8 + 32 + 85.33 + 170.67 \\
&\quad + 273.07 + 364.09 + 416.10) \\
&= 0.4530
\end{aligned}
$$

### Q: Calls reach a call centre as a Poisson process at 4 per minute. (a) Find the probability of more than 6 calls in a given minute. (b) Find the probability of no calls in a 30-second stretch, once through the Poisson count and once through the waiting time. (c) Call a 30-second stretch quiet when it has no calls. In 10 non-overlapping 30-second stretches, name the distribution of the number of quiet ones and find the probability of at least 2. (d) Name the distribution of the number of 30-second stretches until the first quiet one and give its mean.
**Topic:** 3cc Which distribution fits (a fixed n and a count of successes is Binomial · trials until the first success is Geometric · events at a rate in an interval or region is Poisson · the wait for the next event is exponential · a per-trial probability from one model feeds a Binomial count · the 10% condition and the n ≥ 20, np < 5 check decide the shortcuts)  **Lec:** 19  **Type:** apply  **Id:** 92cbf270
**A:** Steps:
1. One minute's count is $$\text{Poisson}(4)$$; "more than 6" is one minus the terms for 0 to 6.
2. Scale the rate to 30 seconds, $$\lambda t = 2$$, and take the zero term; match it with $$P(T > 0.5)$$ for $$T \sim \text{Exp}(4)$$.
3. Quiet stretches out of 10 are $$\text{Bin}(10, e^{-2})$$, because the stretches do not overlap; "at least 2" is the complement of 0 and 1.
4. Stretches until the first quiet one are $$\text{Geo}(e^{-2})$$ with mean $$e^{2}$$.

(a) $$X \sim \text{Poisson}(4)$$:

$$
\begin{aligned}
P(X \le 6) &= e^{-4}\left(1 + 4 + 8 + \frac{32}{3} + \frac{32}{3} + \frac{128}{15} + \frac{256}{45}\right) \\
&= 0.8893 \\
P(X > 6) &= 0.1107
\end{aligned}
$$

(b) Count: $$X_{0.5} \sim \text{Poisson}(4 \times 0.5 = 2)$$, so $$P(X_{0.5} = 0) = e^{-2} = 0.1353$$. Wait: $$T \sim \text{Exp}(4)$$ per minute, so $$P(T > 0.5) = e^{-4 \times 0.5} = e^{-2} = 0.1353$$.

(c) Each stretch is quiet with probability $$p = 0.1353$$ and the stretches are independent, so $$Y \sim \text{Bin}(10, 0.1353)$$.

$$
\begin{aligned}
P(Y = 0) &= 0.8647^{10} = 0.2336 \\
P(Y = 1) &= 10(0.1353)(0.8647)^9 = 0.3656 \\
P(Y \ge 2) &= 1 - 0.2336 - 0.3656 \\
&= 0.4008
\end{aligned}
$$

(d) $$N \sim \text{Geo}(0.1353)$$ with mean $$\frac{1}{0.1353} = 7.39$$ stretches, about 3.7 minutes.

### Q: WeBWorK-style. Potholes on a highway follow a Poisson process with mean 1.6 per km; $$X$$ is the distance between two successive potholes. Find (a) the probability of at least one pothole in the next 1.5 km, (b) the distribution of $$X$$, (c) the mean and standard deviation of $$X$$, (d) the median of $$X$$, (e) the probability of travelling more than 2.5 km before meeting the next three potholes, and (f) by the Central Limit Theorem on a sum of exponentials, the probability of travelling more than 20 km before meeting the next 30 potholes.
**Topic:** 3y Waiting times in a Poisson process (P(T > t) is P(no events in t), both e^(−λt) · the kth event after time t means at most k − 1 events in t · convert t into the rate's time unit first · exponential cdf 1 − e^(−λt), mean 1/λ · histogram proportion is density times bar width)  **Lec:** WW6  **Type:** apply  **Id:** 1f0cb04e
**A:** Steps:
1. Scale the rate to the stretch and take one minus the Poisson zero term.
2. The gap between events of a rate-$$\lambda$$ process is $$\text{Exp}$$ with mean $$\frac{1}{\lambda}$$, and its standard deviation equals its mean.
3. Solve $$F(m) = 0.5$$ for the median.
4. "More than 2.5 km before the 3rd pothole" is "at most 2 potholes in 2.5 km", a Poisson cdf.
5. The distance to the 30th pothole is a sum of 30 independent exponentials; give the sum its mean and variance, then a Normal tail.

(a) $$\lambda t = 1.6 \times 1.5 = 2.4$$, so $$P = 1 - e^{-2.4} = 0.909$$.

(b) $$X \sim \text{Exp}$$ with mean $$\frac{1}{1.6}$$. The traps put the mean at 1.6 or call $$X$$ Poisson.

(c) Mean and standard deviation are both $$\frac{1}{1.6} = 0.625$$ km.

(d) The median.

$$
\begin{aligned}
1 - e^{-1.6 m} &= 0.5 \\
m &= \frac{\ln 2}{1.6} = 0.43 \text{ km}
\end{aligned}
$$

(e) $$N_{2.5} \sim \text{Poisson}(4)$$.

$$
\begin{aligned}
P(N_{2.5} \le 2) &= e^{-4}(1 + 4 + 8) \\
&= 13e^{-4} = 0.238
\end{aligned}
$$

(f) $$S = X_1 + \dots + X_{30}$$.

$$
\begin{aligned}
E(S) &= 30 \times 0.625 = 18.75 \\
\operatorname{SD}(S) &= \sqrt{30} \times 0.625 \\
&= 3.4233 \\
z &= \frac{20 - 18.75}{3.4233} = 0.3651 \\
P(S > 20) &= 0.358
\end{aligned}
$$

### Q: A basketball player makes each free throw with probability 0.5, independently, and takes 12 shots; $$X$$ is the number made. Find $$P(X \ge 9)$$ (a) exactly, (b) by the Normal approximation without the continuity correction, and (c) by the Normal approximation with it. Which approximation is closer, and why?
**Topic:** 4d Continuity correction  **Lec:** 22  **Type:** apply  **Id:** d5ffc43d
**A:** Steps:
1. Exact: $$X \sim \text{Bin}(12, 0.5)$$, so add the pmf terms for 9, 10, 11 and 12, each with the factor $$0.5^{12}$$.
2. Check $$np = 6 \ge 5$$ and $$n(1 - p) = 6 \ge 5$$, then $$Y \sim N(6, 3)$$.
3. Without the correction: $$P(Y \ge 9)$$, standardised with $$\sigma = \sqrt{3}$$.
4. With it: "at least 9" starts at the bottom of the bar for 9, so $$P(Y \ge 8.5)$$.
5. The corrected one is closer, because without the correction the cut at 9 drops the lower half of the bar for 9.

This is the deck's Example 3 with new numbers and the upper tail, so the correction subtracts 0.5 instead of adding it.

(a) With $$p = 0.5$$ every term has the factor $$0.5^{12} = \frac{1}{4096}$$.

$$
\begin{aligned}
P(X \ge 9) &= \frac{220 + 66 + 12 + 1}{4096} \\
&= \frac{299}{4096} \\
&= 0.0730
\end{aligned}
$$

(b) The mean is $$np = 12 \times 0.5 = 6$$ and the variance is $$np(1 - p) = 12 \times 0.5 \times 0.5 = 3$$.

$$
\begin{aligned}
P(X \ge 9) &\approx P(Y \ge 9) \\
&= P\left(Z \ge \frac{9 - 6}{\sqrt{3}}\right) \\
&= P(Z \ge 1.73) \\
&= 1 - 0.9582 \\
&= 0.0418
\end{aligned}
$$

(c) The bar for 9 runs from 8.5 to 9.5, and "at least 9" includes all of it.

$$
\begin{aligned}
P(X \ge 9) &\approx P(Y \ge 8.5) \\
&= P\left(Z \ge \frac{8.5 - 6}{\sqrt{3}}\right) \\
&= P(Z \ge 1.44) \\
&= 1 - 0.9251 \\
&= 0.0749
\end{aligned}
$$

The corrected 0.0749 is much closer to the exact 0.0730. Without the correction the answer is little more than half the exact one. With $$n = 12$$ the standard deviation is only 1.732, so half a unit is 0.29 standard deviations, which is why the correction matters so much for a small $$n$$.

### Q: A cafeteria's time to serve one customer is exponential with mean 0.8 minutes. Over 100 independent days, one customer is timed each day. Find the approximate probability that the customer is served in under 1 minute on at least 75 of the 100 days.
**Topic:** 4b Normal approximation to the Binomial  **Lec:** 23  **Type:** apply  **Id:** 089a7b75
**A:** Steps:
1. One day: $$T \sim \text{Exp}(\lambda = 1.25)$$, so $$p = P(T < 1) = 1 - e^{-1.25} = 0.7135$$.
2. Days: $$X \sim \text{Bin}(100, 0.7135)$$, the number of days served in under 1 minute.
3. Check $$np = 71.35 \ge 5$$ and $$n(1 - p) = 28.65 \ge 5$$, so $$X \approx N(71.35, 20.44)$$ with standard deviation 4.521.
4. Continuity correction: $$P(X \ge 75) \approx P(Y \ge 74.5)$$, so $$z = \frac{74.5 - 71.35}{4.521} = 0.70$$.
5. $$P \approx 1 - \Phi(0.70) = 0.2420$$.

This is the cafeteria example the instructor recalled from Chapter 6 in class, where an exponential probability feeds a Binomial count; with 100 days the Binomial needs 26 terms, and the Normal approximation replaces them with one table lookup. The exact Binomial answer is 0.2456.

$$
\begin{aligned}
p &= 1 - e^{-1.25} \\
&= 1 - 0.2865 \\
&= 0.7135 \\
\mu &= 100 \times 0.7135 \\
&= 71.35 \\
\sigma^2 &= 71.35 \times 0.2865 \\
&= 20.44 \\
\sigma &= 4.521
\end{aligned}
$$

$$
\begin{aligned}
P(X \ge 75) &\approx P(Y \ge 74.5) \\
&= P\left(Z \ge \frac{74.5 - 71.35}{4.521}\right) \\
&= P(Z \ge 0.70) \\
&= 1 - 0.7580 \\
&= 0.2420
\end{aligned}
$$

### Q: WeBWorK-style. Repair times are Normal with standard deviation 40 hours. Ten repairs took 150, 210, 190, 230, 175, 205, 260, 185, 220 and 195 hours. (a) Find the 95% confidence interval for the mean repair time, to 3 decimals. (b) What is the smallest sample size that makes the interval narrower than 20 hours?
**Topic:** 5e–f Confidence interval for μ with σ known  **Lec:** WW8  **Type:** apply  **Id:** 733134af
**A:** Steps:
1. $$\sigma$$ is known, so use $$\bar{x} \pm 1.96 \frac{\sigma}{\sqrt{n}}$$.
2. $$\bar{x} = \frac{2020}{10} = 202.0$$.
3. $$ME = 1.96 \times \frac{40}{\sqrt{10}} = 24.792$$, so the interval is $$(177.208, 226.792)$$.
4. Width $$2 \times 1.96 \times \frac{40}{\sqrt{n}} < 20$$ gives $$\sqrt{n} > 7.84$$, so $$n > 61.47$$.
5. Round up: $$n = 62$$.

$$
\begin{aligned}
\frac{156.8}{\sqrt{n}} &< 20 \\
\sqrt{n} &> 7.84 \\
n &> 61.47
\end{aligned}
$$

The trap is rounding 61.47 down; a sample size always rounds up. With $$n = 61$$ the width is 20.08, which is not below 20.

### Q: WeBWorK-style. Daily tea sales (in hundreds of dollars) by shelf height: low 5.9, 7.1, 6.4, 7.3; middle 8.2, 8.9, 7.4, 7.6, 7.0; top 8.5, 7.9, 6.6, 6.4, 7.6. The middle shelf has mean 7.820 and standard deviation 0.743, the top shelf mean 7.400 and standard deviation 0.886. (a) Find the low shelf's mean and standard deviation. (b) Estimate the common variance. (c) Complete the ANOVA table (df, SS, MS, F). (d) At the 5% level, with $$F_{2,11,0.05} = 3.98$$, do the three heights give the same mean daily sales?
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** WW9  **Type:** apply  **Id:** a2b704a9
**A:** Steps:
1. (a) Low shelf: $$\bar{x} = \frac{26.7}{4} = 6.675$$ and $$s = 0.645$$.
2. (b) $$s_p^2 = MSE = \frac{SSE}{N - k} = \frac{6.596}{11} = 0.600$$.
3. (c) $$SST = 9.534$$ on 13 df, $$SSF = SST - SSE = 2.939$$ on 2 df, and $$MSF = 1.469$$.
4. (c) $$F = \frac{MSF}{MSE} = \frac{1.469}{0.600} = 2.5$$.
5. (d) $$2.5 < 3.98$$, so do not reject $$H_0$$: no evidence that the mean sales differ.

The error sum of squares pools each group's own spread, $$(n_i - 1)s_i^2$$:

$$
\begin{aligned}
SSE &= 3(0.4158) + 4(0.552) \\
&\quad + 4(0.785) \\
&= 6.596
\end{aligned}
$$

The grand mean is $$\frac{102.8}{14} = 7.343$$, and SST is the sum of every value's squared distance from it. The degrees of freedom split as $$k - 1 = 2$$, $$N - k = 11$$ and $$N - 1 = 13$$. Keep at least six decimals in MSF and MSE before dividing, or F can round to the wrong first decimal.

### Q: A supplier claims its rope has a mean breaking strength of at least 80 kg. A buyer tests a random sample of 36 ropes and finds a mean of 75 kg; strengths are Normal with known $$\sigma = 15$$ kg. Use $$\alpha = 0.05$$. (a) Test whether the mean is below 80. (b) Describe a Type I and a Type II error in this context. (c) Find the rejection region for $$\bar{x}$$. (d) Find the probability of a Type II error when the true mean is 74. (e) Find the power at 74. The table gives $$P(Z \le -2.00) = 0.0228$$ and $$P(Z \le 0.76) = 0.7764$$.
**Topic:** 5n–o Power and the probability of a Type II error  **Lec:** 27  **Type:** apply  **Id:** d0d14052
**A:** Steps:
1. (a) $$H_0: \mu \ge 80$$ against $$H_a: \mu < 80$$, and $$Z = \frac{75 - 80}{15 / \sqrt{36}} = -2.00 < -1.645$$, so reject $$H_0$$ (p-value 0.0228).
2. (b) Type I: concluding the mean is below 80 when it is at least 80. Type II: not concluding it is below 80 when it really is.
3. (c) Reject when $$\bar{x} < 80 - 1.645 \times 2.5 = 75.89$$.
4. (d) $$\beta = P(\bar{x} > 75.89 \mid \mu = 74) = P\left(Z > \frac{75.89 - 74}{2.5}\right) = P(Z > 0.76) = 0.2236$$.
5. (e) The power is $$1 - 0.2236 = 0.7764$$.

This is the lecture's billing example turned into a lower-tail test, so every inequality flips. The standard error is $$\frac{15}{6} = 2.5$$ throughout.

$$
\begin{aligned}
\bar{x} &< \mu_0 - Z_{0.05} \times SE \\
&= 80 - 1.645 \times 2.5 \\
&= 75.89
\end{aligned}
$$

For a lower-tail test, not rejecting means landing above the cut-off, so $$\beta$$ is an upper-tail area. The cut-off uses 80, the value in $$H_0$$, and $$\beta$$ uses 74, the true mean.

### Q: Two alloys are compared on strength, assumed Normal with equal variances. Alloy A: 10 specimens, mean 52.4, standard deviation 2.0. Alloy B: 12 specimens, mean 50.1, standard deviation 2.5. (a) Find the pooled standard deviation. (b) Test whether the mean strengths are equal at $$\alpha = 0.05$$, using $$t_{0.025, 20} = 2.086$$. (c) Find the 95% confidence interval for $$\mu_A - \mu_B$$ and say whether it agrees with the test.
**Topic:** 6c Difference of two means with a pooled variance  **Lec:** 29  **Type:** apply  **Id:** ca894064
**A:** Steps:
1. (a) $$s_p^2 = \frac{9 \times 2.0^2 + 11 \times 2.5^2}{20} = \frac{104.75}{20} = 5.2375$$, so $$s_p = 2.289$$.
2. (b) $$H_0: \mu_A - \mu_B = 0$$ against $$H_a: \mu_A - \mu_B \ne 0$$, with $$df = 10 + 12 - 2 = 20$$.
3. (b) $$SE = 2.289 \sqrt{\frac{1}{10} + \frac{1}{12}} = 0.980$$, so $$t = \frac{52.4 - 50.1}{0.980} = 2.35$$.
4. (b) $$|2.35| > 2.086$$, so reject $$H_0$$: the mean strengths differ.
5. (c) $$2.3 \pm 2.086 \times 0.980 = 2.3 \pm 2.04 = (0.26, 4.34)$$, which excludes 0 and agrees with the test.

Square the standard deviations before pooling, and weight each by its degrees of freedom, 9 and 11.

$$
\begin{aligned}
SE &= s_p \sqrt{\frac{1}{n_A} + \frac{1}{n_B}} \\
&= 2.289 \times \sqrt{0.1833} \\
&= 0.980
\end{aligned}
$$

The margin of error is the table value times the standard error. Leaving the table value out gives an interval that is too narrow.

### Q: Three teaching methods are compared with 5 students each. The treatment sum of squares is $$\text{SSTr} = 24.6$$ and the total sum of squares is $$\text{SST} = 40.2$$. (a) Complete the ANOVA table (df, SS, MS, F). (b) Test whether the mean scores are equal at $$\alpha = 0.05$$, using $$F_{2, 12, 0.05} = 3.89$$. (c) Estimate the common variance.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** apply  **Id:** d0e0b5db
**A:** Steps:
1. (a) $$\text{SSE} = 40.2 - 24.6 = 15.6$$.
2. (a) The degrees of freedom are $$k - 1 = 2$$, $$n - k = 12$$ and $$n - 1 = 14$$.
3. (a) $$\text{MSTr} = \frac{24.6}{2} = 12.3$$ and $$\text{MSE} = \frac{15.6}{12} = 1.3$$, so $$F = \frac{12.3}{1.3} = 9.46$$.
4. (b) $$9.46 > 3.89$$, so reject $$H_0$$: at least one method's mean score differs.
5. (c) The estimate of the common variance is $$\text{MSE} = 1.3$$.

| Source | df | SS | MS | F |
|---|---|---|---|---|
| Treatment | 2 | 24.6 | 12.3 | 9.46 |
| Error | 12 | 15.6 | 1.3 | |
| Total | 14 | 40.2 | | |

Two of the three sums of squares are enough, because the column adds up. Final practice set 1 has a question of this shape.

### Q: Three groups of 5 observations have sample means 10, 12 and 17 and sample standard deviations 2, 3 and 2.5. (a) Find the grand mean. (b) Find SSTr and SSE. (c) Compute the F statistic. (d) Give the decision at $$\alpha = 0.05$$, using $$F_{2, 12, 0.05} = 3.89$$.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 30  **Type:** apply  **Id:** ad40690a
**A:** Steps:
1. (a) The grand mean is $$\frac{10 + 12 + 17}{3} = 13$$, because the groups are the same size.
2. (b) $$\text{SSTr} = 5\left[(10 - 13)^2 + (12 - 13)^2 + (17 - 13)^2\right] = 5 \times 26 = 130$$.
3. (b) $$\text{SSE} = 4(2^2 + 3^2 + 2.5^2) = 4 \times 19.25 = 77$$.
4. (c) $$\text{MSTr} = \frac{130}{2} = 65$$ and $$\text{MSE} = \frac{77}{12} = 6.417$$, so $$F = \frac{65}{6.417} = 10.13$$.
5. (d) $$10.13 > 3.89$$, so reject $$H_0$$: at least one population mean differs.

With means and standard deviations given, SSTr comes from the means and SSE from the standard deviations.

$$
\begin{aligned}
\text{SSTr} &= \sum n_i (\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2 \\
\text{SSE} &= \sum (n_i - 1) s_i^2
\end{aligned}
$$

When the groups are different sizes, the grand mean is the grand total over $$n$$, not the plain average of the group means.

### Q: Parts from three suppliers are tested, with sample sizes 6, 6 and 4. The sample totals are 150, 168 and 92, and the sum of all the squared observations is 10600. (a) Find SST, SSTr and SSE. (b) Complete the ANOVA table. (c) Test whether the mean measurements are equal at $$\alpha = 0.01$$, using $$F_{2, 13, 0.01} = 6.70$$.
**Topic:** 7d–h One-way ANOVA table and the F test  **Lec:** 31  **Type:** apply  **Id:** 28dc8655
**A:** Steps:
1. (a) The grand total is 410 and $$n = 16$$, so the correction term is $$\frac{410^2}{16} = 10506.25$$.
2. (a) $$\text{SST} = 10600 - 10506.25 = 93.75$$.
3. (a) $$\text{SSTr} = \frac{150^2}{6} + \frac{168^2}{6} + \frac{92^2}{4} - 10506.25 = 63.75$$, so $$\text{SSE} = 93.75 - 63.75 = 30$$.
4. (b) The degrees of freedom are 2, 13 and 15; $$\text{MSTr} = 31.875$$, $$\text{MSE} = 2.308$$ and $$F = 13.81$$.
5. (c) $$13.81 > 6.70$$, so reject $$H_0$$: at least one supplier's mean differs.

With totals given, both SST and SSTr subtract the same correction term.

$$
\begin{aligned}
\sum \frac{y_{i\cdot}^2}{n_i} &= 3750 + 4704 + 2116 \\
&= 10570 \\
\text{SSTr} &= 10570 - 10506.25 \\
&= 63.75
\end{aligned}
$$

Each total is squared and divided by its own sample size, which matters here because the third group is smaller.

### Q: Five students report hours of sleep before an exam, $$x$$ = 2, 4, 6, 8, 10, and their scores out of 10, $$y$$ = 3, 5, 4, 9, 9. (a) Find the sample covariance. (b) Find $$s_x$$, $$s_y$$ and the correlation coefficient. (c) Describe the association.
**Topic:** 8b–c Sample covariance and correlation  **Lec:** 32  **Type:** apply  **Id:** 736034fc
**A:** Steps:
1. (a) The means are $$\bar{x} = 6$$ and $$\bar{y} = 6$$.
2. (a) The products $$(x_i - \bar{x})(y_i - \bar{y})$$ are 12, 2, 0, 6 and 12, which add to 32, so $$\operatorname{cov}(x, y) = \frac{32}{4} = 8$$.
3. (b) $$s_x = \sqrt{\frac{40}{4}} = 3.162$$ and $$s_y = \sqrt{\frac{32}{4}} = 2.828$$.
4. (b) $$r = \frac{8}{3.162 \times 2.828} = 0.894$$.
5. (c) A strong positive linear association: more sleep goes with higher scores.

| $$x$$ | $$y$$ | $$x - \bar{x}$$ | $$y - \bar{y}$$ | Product |
|---|---|---|---|---|
| 2 | 3 | $$-4$$ | $$-3$$ | 12 |
| 4 | 5 | $$-2$$ | $$-1$$ | 2 |
| 6 | 4 | 0 | $$-2$$ | 0 |
| 8 | 9 | 2 | 3 | 6 |
| 10 | 9 | 4 | 3 | 12 |

The squared deviations add to 40 for $$x$$ and 32 for $$y$$. The shortcut checks the covariance: $$\sum x_i y_i = 212$$ and $$n\bar{x}\bar{y} = 180$$, so the covariance is $$\frac{212 - 180}{4} = 8$$.

$$
\begin{aligned}
r &= \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{40 \times 32}} \\
&= \frac{32}{35.78} \\
&= 0.894
\end{aligned}
$$

An observational study like this cannot show that sleep causes higher scores; a lurking variable such as how organised a student is could drive both.

### Q: For 12 delivery routes, $$x$$ is the distance in km and $$y$$ the delivery time in minutes. The summaries are $$\sum x = 600$$, $$\sum y = 420$$, $$\sum x^2 = 32000$$, $$\sum y^2 = 16100$$ and $$\sum xy = 22600$$. (a) Find the correlation $$r$$. (b) Find the least squares line. (c) Interpret the slope. (d) Predict the mean time for a 60 km route. (e) Find the residual for the route with $$x = 70$$ and $$y = 53$$. (f) What share of the variation in time does the line explain?
**Topic:** 8e Least squares regression line  **Lec:** 34  **Type:** apply  **Id:** 81b36c93
**A:** Steps:
1. (a) $$\bar{x} = 50$$, $$\bar{y} = 35$$; $$S_{xx} = 32000 - 12(50^2) = 2000$$, $$S_{yy} = 16100 - 12(35^2) = 1400$$, $$S_{xy} = 22600 - 12(50)(35) = 1600$$, so $$r = \frac{1600}{\sqrt{2000 \times 1400}} = 0.956$$.
2. (b) $$b_1 = \frac{1600}{2000} = 0.8$$ and $$b_0 = 35 - 0.8 \times 50 = -5$$, so $$\hat{y} = -5 + 0.8x$$.
3. (c) Each extra km adds 0.8 minutes to the predicted delivery time.
4. (d) and (e) $$\hat{y}(60) = 43$$ minutes; $$\hat{y}(70) = 51$$, so the residual is $$53 - 51 = 2$$.
5. (f) $$r^2 = 0.956^2 = 0.914$$, so about 91.4% of the variation is explained.

$$
\begin{aligned}
s_x &= \sqrt{\frac{2000}{11}} = 13.48 \\
s_y &= \sqrt{\frac{1400}{11}} = 11.28 \\
\operatorname{cov} &= \frac{1600}{11} = 145.45 \\
r &= \frac{145.45}{13.48 \times 11.28} \\
&= 0.956
\end{aligned}
$$

The deck's route goes through $$s_x$$, $$s_y$$ and the covariance, then $$b_1 = r \frac{s_y}{s_x}$$; using $$S_{xy}$$ and $$S_{xx}$$ directly gives the same 0.8 with less rounding. The intercept, $$-5$$ minutes at 0 km, has no meaning because no route is near 0 km.

### Q: Continuing the 12 delivery routes with $$\hat{y} = -5 + 0.8x$$, $$SST = 1400$$, $$SSR = 1280$$ and $$s_x = 13.48$$: (a) estimate $$\sigma$$. (b) Test at $$\alpha = 0.05$$ whether there is a useful linear relationship between distance and time. (c) Find a 95% confidence interval for the true average change in time per extra km.
**Topic:** 8i Inference for the slope  **Lec:** 34  **Type:** apply  **Id:** a8333826
**A:** Steps:
1. (a) $$SSE = 1400 - 1280 = 120$$, $$s^2 = \frac{120}{10} = 12$$, so $$s = 3.464$$.
2. (b) $$H_0: \beta_1 = 0$$ against $$H_1: \beta_1 \neq 0$$; $$s_{b_1} = \frac{3.464}{13.48 \sqrt{11}} = 0.0775$$.
3. (b) $$t_{obs} = \frac{0.8}{0.0775} = 10.3$$ against $$t_{0.025,\, 10} = 2.228$$, so reject $$H_0$$: strong evidence of a useful linear relationship.
4. (c) $$0.8 \pm 2.228 \times 0.0775 = 0.8 \pm 0.173$$, which is $$(0.627, 0.973)$$ minutes per km.

$$
\begin{aligned}
s_{b_1} &= \frac{3.464}{13.48 \times 3.317} \\
&= 0.0775 \\
t_{obs} &= \frac{0.8}{0.0775} \\
&= 10.3
\end{aligned}
$$

The degrees of freedom are $$n - 2 = 10$$ for both the test and the interval. The interval leaves out 0, which matches the rejection in (b).
