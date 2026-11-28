# STAT 251 — Lec 30 (Fri Nov 27) — Ch 10: one-way ANOVA, from the hypotheses to the F test and the ANOVA table

This page is built from the deck `Lecture_31_Chapter_10_ANOVA_CanvasPost.pdf` (30 slides); the recording was not read for this page. Canvas numbers this class Lecture 31. Slides 8, 10 and 16 to 18 are pictures in the deck. This lecture has no worked numbers; the [lec 31 page](_31-ch10-anova-examples-multiple-comparisons.md) works two full examples. The [question bank](../02-questions.md) lists this lecture under "Lec 30".

## What ANOVA is for (slides 3 to 6)

### From two groups to three or more

- Last lecture compared the means of two groups, assuming equal population variances.
- **Analysis of variance (ANOVA)** tests whether three or more population means are equal. It does this by analysing the variation in the data.
- The simplest case is **one-way ANOVA**, also called single-factor ANOVA: the groups differ in one thing only.
- The deck's examples are five brands of gasoline compared on engine efficiency, three websites compared on sales, and three sugar solutions compared on bacterial growth.

### Response, factor and levels

- The **response** is the quantitative variable that is measured.
- The **factor** is the categorical variable that defines the groups. Its values are the **levels**, also called treatments.
- The deck's case study: a company tests 4 machines for making rubber axe handles and measures the tensile strength of 5 handles from each machine.
  - The response is tensile strength.
  - The factor is the machine used.
  - The factor has 4 levels.

### Notation for the groups

- $$k$$ is the number of populations or treatments being compared.
- $$\mu_i$$ is the mean of population $$i$$, or the true average response when treatment $$i$$ is applied.

## The hypotheses (slides 7, 9 and 10)

- The null hypothesis says all the means are the same: $$H_0: \mu_1 = \mu_2 = \cdots = \mu_k$$.
- The alternative says at least one of the means is different from the others.
- Rejecting $$H_0$$ means at least two of the population means have different values.
- Rejecting $$H_0$$ does not mean all the means differ, and it does not say which ones differ.

## Why variances can test means (slides 7, 8 and 16 to 18)

- The test compares means by comparing two kinds of variation, which is where the name comes from.
- The deck shows two pictures of three groups.
  - In the first, the groups overlap heavily. The differences between the sample means could easily be random chance, so equal population means are plausible.
  - In the second, the groups are far apart compared with the spread inside each one. Equal population means are very unlikely.
- When $$H_0$$ is true, all the sample means come from one sampling distribution, so they are close together.
- When $$H_0$$ is false, the sample means come from different sampling distributions, so they are not close together.
- So the test asks one question: is the variation between the group means large compared with the variation within the groups?

## Assumptions (slide 11)

- For each population, the response is Normally distributed.
- The variance $$\sigma^2$$ of the response is the same for all the populations.
- The data are independent.

## Notation for the data (slides 12 to 15)

### Observations, totals and means

- $$y_{ij}$$ is the $$j$$th observed value from the $$i$$th population or treatment.
- $$n_i$$ is the size of sample $$i$$, and $$n = n_1 + n_2 + \cdots + n_k$$ is the total sample size.
- $$y_{i\cdot}$$ is the total of sample $$i$$, and $$\bar{y}_{i\cdot} = \frac{y_{i\cdot}}{n_i}$$ is its mean.
- $$y_{\cdot\cdot}$$ is the grand total of all the observations, and $$\bar{y}_{\cdot\cdot} = \frac{y_{\cdot\cdot}}{n}$$ is the grand mean.
- A dot in a subscript means "summed over that index".

### What the sample means and variances estimate

- Each sample mean is an unbiased estimate of its own population mean: $$E(\bar{Y}_{i\cdot}) = \mu_i$$.
- Its variance is $$\operatorname{Var}(\bar{Y}_{i\cdot}) = \frac{\sigma^2}{n_i}$$.
- Each sample variance $$s_i^2$$ is an unbiased estimate of the common variance: $$E(s_i^2) = \sigma^2$$.
- The $$k$$ sample variances are combined into one unbiased estimate of $$\sigma^2$$, weighted by degrees of freedom.

$$
s^2 = \frac{\sum_{i=1}^{k} (n_i - 1) s_i^2}{n - k} = \text{MSE}
$$

- This is the pooled variance from the two-sample test, extended to $$k$$ groups.

## Splitting the variation (slides 19 to 23)

### Three sums of squares

- ANOVA measures variation with **sums of squares**.
- The total variation in the data comes from two sources.

$$
\text{SST} = \text{SSTr} + \text{SSE}
$$

- **SST**, the total sum of squares, measures how far every observation is from the grand mean.
- **SSTr**, the treatment sum of squares, measures the variation between groups: how far each group mean is from the grand mean.
- **SSE**, the error sum of squares, measures the variation within groups: how far each observation is from its own group mean.

$$
\begin{aligned}
\text{SST} &= \sum_{i=1}^{k} \sum_{j=1}^{n_i} (y_{ij} - \bar{y}_{\cdot\cdot})^2 \\
\text{SSTr} &= \sum_{i=1}^{k} n_i (\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2 \\
\text{SSE} &= \sum_{i=1}^{k} \sum_{j=1}^{n_i} (y_{ij} - \bar{y}_{i\cdot})^2
\end{aligned}
$$

### Shortcut forms for calculation

- When a question gives totals and the sum of the squared observations, use these forms. All three share the correction term $$\frac{y_{\cdot\cdot}^2}{n}$$.

$$
\begin{aligned}
\text{SST} &= \sum_{i} \sum_{j} y_{ij}^2 - \frac{y_{\cdot\cdot}^2}{n} \\
\text{SSTr} &= \sum_{i} \frac{y_{i\cdot}^2}{n_i} - \frac{y_{\cdot\cdot}^2}{n} \\
\text{SSE} &= \text{SST} - \text{SSTr}
\end{aligned}
$$

- When a question gives the sample standard deviations, SSE comes straight from them.

$$
\text{SSE} = \sum_{i=1}^{k} (n_i - 1) s_i^2
$$

## Degrees of freedom and mean squares (slides 24 and 25)

### Degrees of freedom

- SST has $$n - 1$$ degrees of freedom.
- SSTr has $$k - 1$$ degrees of freedom.
- SSE has $$n - k$$ degrees of freedom.
- The degrees of freedom add the same way the sums of squares do: $$n - 1 = (k - 1) + (n - k)$$.

### Mean squares

- A **mean square** is a sum of squares divided by its degrees of freedom.

$$
\begin{aligned}
\text{MSTr} &= \frac{\text{SSTr}}{k - 1} \\
\text{MSE} &= \frac{\text{SSE}}{n - k}
\end{aligned}
$$

- MSE measures the within-sample variability. It is the estimate of the common variance $$\sigma^2$$.
- Why divide: SSE grows when the samples get larger, and SSTr grows when there are more groups. Dividing by the degrees of freedom gives a statistic that works for any sample size and any number of groups.

## The F test (slides 26 and 27)

- The test statistic is the ratio of the two mean squares.

$$
F_{\text{obs}} = \frac{\text{MSTr}}{\text{MSE}}
$$

- Under $$H_0$$ it follows an F distribution with $$\nu_1 = k - 1$$ numerator degrees of freedom and $$\nu_2 = n - k$$ denominator degrees of freedom.
- If the population means are equal, the two mean squares estimate the same variance, and the ratio is near 1.
- If the means differ, MSTr is inflated and the ratio is large.
- Reject $$H_0$$ when $$F_{\text{obs}} \ge F_{\alpha}$$, the table value for $$(k - 1, n - k)$$ degrees of freedom, or when the p-value is at most $$\alpha$$.
- The F distribution is not symmetric. It takes only positive values, and the rejection region is always the upper tail.

## The ANOVA table (slide 28)

| Source of variation | df | Sum of squares | Mean square | F ratio |
|---|---|---|---|---|
| Treatment (between groups) | $$k - 1$$ | SSTr | $$\text{MSTr} = \frac{\text{SSTr}}{k - 1}$$ | $$\frac{\text{MSTr}}{\text{MSE}}$$ |
| Error (within groups) | $$n - k$$ | SSE | $$\text{MSE} = \frac{\text{SSE}}{n - k}$$ | |
| Total | $$n - 1$$ | SST | | |

- A question that gives part of the table can be finished with three facts.
  - The df column adds up, and the sum of squares column adds up.
  - Each mean square is its row's sum of squares divided by its row's df.
  - F is the treatment mean square divided by the error mean square.

## The model equation (slide 29)

- The assumptions of one-way ANOVA can be written as one equation.

$$
Y_{ij} = \mu_i + \epsilon_{ij}
$$

- Each measurement is the sum of an unknown constant, its group's true mean $$\mu_i$$, and a random deviation $$\epsilon_{ij}$$ from that mean.
- The deviations $$\epsilon_{ij}$$ are independent and identically distributed $$N(0, \sigma^2)$$ random variables.
- That one line holds all three assumptions: Normal responses, one common variance, and independence.

## Next class

- Chapter 10: ANOVA examples.

## Clarifications

- **Slides 20 to 22 label the sums of squares "variance".** A sum of squares is not a variance until it is divided by its degrees of freedom. The mean squares are the variance estimates.
- **Slide 9 adds "i.e. $$\mu_i \ne \mu_j$$ for $$i \ne j$$" to the alternative.** Read it as "for at least one pair". The alternative does not say every pair differs.
- **Slides 21 and 23 write SSTr as a double sum.** Summing $$(\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2$$ over the $$n_i$$ observations of group $$i$$ just multiplies it by $$n_i$$, which is the single-sum form on this page and the one the lec 31 example uses.
- **Notation differs between the deck and the WeBWorK 9 questions in the bank.** The deck writes SSTr and MSTr for the between-groups row and $$n$$ for the total sample size. The WeBWorK 9 questions write SSF and MSF for the same row and $$N$$ for the total sample size. Software may label the row "Factor", "Between" or "Group". The numbers mean the same thing.
- **ANOVA with two groups.** The pooled two-sample t test from lec 29 is the two-group case. ANOVA's MSE is the same pooled variance, extended to $$k$$ groups.
