# STAT 251 — Lec 31 (Mon Nov 30) — Ch 10: two full ANOVA examples, ANOVA in R, and multiple comparisons

This page was prepared before class from the deck `Lecture_32_Chapter_10_ANOVA_CanvasPost_AL.pdf` (27 slides). Canvas numbers this class Lecture 32. Slides 13 to 15, 19, 20, 22 and 25 are pictures in the deck and were read from the images. The ANOVA activity sheet and its solution are locked on Canvas until Mon Nov 30 at 8:00, so they are not here. The [question bank](../02-questions.md) lists this lecture under "Lec 31".

## Recap (slides 3 to 9)

- Slides 3 to 9 repeat the sums of squares, degrees of freedom, mean squares, F test, ANOVA table and model equation from the [lec 30 page](_30-ch10-one-way-anova.md).
- The whole method in five lines:
  - $$\text{SST} = \text{SSTr} + \text{SSE}$$, with degrees of freedom $$n - 1 = (k - 1) + (n - k)$$.
  - $$\text{MSTr} = \frac{\text{SSTr}}{k - 1}$$ and $$\text{MSE} = \frac{\text{SSE}}{n - k}$$.
  - $$F_{\text{obs}} = \frac{\text{MSTr}}{\text{MSE}}$$.
  - Reject $$H_0$$ when $$F_{\text{obs}} \ge F_{\alpha}$$ with $$(k - 1, n - k)$$ degrees of freedom.
  - MSE is the estimate of the common variance $$\sigma^2$$.

## ANOVA in R (slide 10)

- R runs a one-way ANOVA with `aov()` or with `lm()`.
- `lm()` works because ANOVA is a type of linear model.
- The final has no R coding, but it can ask about R output. The output is the ANOVA table: the factor's row, the residuals (error) row, and the F value with its p-value.

## Multiple comparisons (slides 11 and 12)

### What ANOVA leaves open

- ANOVA only says whether one or more groups differ from the others.
- It cannot say which groups differ.
- **Multiple comparisons** is a post-hoc method, meaning it is done after the ANOVA rejects. It runs a set of pairwise comparisons to find which groups differ.

### How one pair is compared

- Each pair of group means is compared with a t test.
- That t test uses the within-group mean square, MSE, as the pooled sample variance.

### The Bonferroni correction

- Running several tests raises the chance of making at least one Type I error somewhere.
- The **Bonferroni correction** runs each pairwise test at significance level $$\frac{\alpha}{h}$$, where $$h$$ is the number of pairwise tests.
- That keeps the chance of at least one Type I error across all the tests at no more than $$\alpha$$.
- With $$k$$ groups there are $$h = \frac{k(k - 1)}{2}$$ pairs. For 4 groups that is 6 pairs, so each test at an overall 0.05 runs at $$\frac{0.05}{6} = 0.0083$$.
- There are many versions of multiple comparisons tests. Some are more likely to detect differences and some are less likely.

## Worked example 1: compression strength of four box types (slides 13 to 21)

### The setup

- Four types of box are compared on compression strength, with 6 boxes of each type, so $$k = 4$$ and $$n = 24$$.
- $$\mu_i$$ is the true average compression strength for boxes of type $$i$$.
- The assumptions are random samples, Normal populations and equal variances.
- The hypotheses are $$H_0: \mu_1 = \mu_2 = \mu_3 = \mu_4$$ against $$H_a$$: at least one of the means is different from the others.

| Type | Sample mean | Sample SD |
|---|---|---|
| 1 | 713.00 | 46.55 |
| 2 | 756.93 | 40.34 |
| 3 | 698.07 | 37.20 |
| 4 | 562.02 | 39.87 |

- The grand mean is $$\bar{y}_{\cdot\cdot} = 682.50$$.

### Treatment sum of squares, from the means

- SSTr adds up, for each group, its size times the squared distance of its mean from the grand mean.

$$
\begin{aligned}
\text{SSTr} &= \sum n_i (\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2 \\
&= 6(713.00 - 682.50)^2 \\
&\quad + 6(756.93 - 682.50)^2 \\
&\quad + 6(698.07 - 682.50)^2 \\
&\quad + 6(562.02 - 682.50)^2 \\
&= 127367.58
\end{aligned}
$$

### Error sum of squares, from the standard deviations

$$
\begin{aligned}
\text{SSE} &= \sum (n_i - 1) s_i^2 \\
&= 5(46.55^2 + 40.34^2 \\
&\quad + 37.20^2 + 39.87^2) \\
&= 33854.5
\end{aligned}
$$

- Then $$\text{SST} = 127367.58 + 33854.5 = 161222.1$$.

### The ANOVA table

| Source | df | Sum of squares | Mean square | F |
|---|---|---|---|---|
| Treatment | 3 | 127367.58 | 42455.86 | 25.08 |
| Error | 20 | 33854.5 | 1692.7 | |
| Total | 23 | 161222.1 | | |

- The degrees of freedom are $$k - 1 = 3$$, $$n - k = 20$$ and $$n - 1 = 23$$.
- $$\text{MSTr} = \frac{127367.58}{3} = 42455.86$$ and $$\text{MSE} = \frac{33854.5}{20} = 1692.7$$.
- $$F_{\text{obs}} = \frac{42455.86}{1692.7} = 25.08$$.

### Decision

- Critical value approach at $$\alpha = 0.05$$: the F table gives $$F_{3, 20, 0.05} = 3.10$$. Since $$25.08 > 3.10$$, reject $$H_0$$.
- p-value approach: the F table gives $$F_{3, 20, 0.001} = 8.10$$, and 25.08 is beyond it, so the p-value is below 0.001.
- Conclusion in context: there is strong evidence that at least one mean compression strength is different among the four box types.

## Worked example 2: three casting processes (slides 22 to 26)

### The setup

- The elastic modulus of an alloy is measured for three casting processes: permanent molding, die casting and plaster molding.
- The sample sizes are $$n_1 = 8$$, $$n_2 = 8$$ and $$n_3 = 6$$, so $$n = 22$$ and $$k = 3$$.
- The parameters are the three true average elastic moduli $$\mu_1$$, $$\mu_2$$, $$\mu_3$$ and the common population variance $$\sigma^2$$.
- The hypotheses are $$H_0: \mu_1 = \mu_2 = \mu_3$$ against $$H_a$$: at least one of the means is different from the others.
- The assumptions as the deck words them:
  - The different samples are independent of one another.
  - The observations within any one sample are independent.
  - The treatment distributions are Normal with the same variance $$\sigma^2$$.
- The data are given as totals: the sample totals are 357.7, 352.5 and 273.5, the grand total is $$x_{\cdot\cdot} = 983.7$$, and the sum of all the squared observations is 43998.73.

### Sums of squares, from the totals

- With totals, use the shortcut forms. Both subtract the same correction term, $$\frac{x_{\cdot\cdot}^2}{n} = \frac{(983.7)^2}{22} = 43984.80$$.

$$
\begin{aligned}
\text{SST} &= \sum \sum x_{ij}^2 - \frac{x_{\cdot\cdot}^2}{n} \\
&= 43998.73 - 43984.80 \\
&= 13.93
\end{aligned}
$$

$$
\begin{aligned}
\text{SSTr} &= \sum \frac{x_{i\cdot}^2}{n_i} - \frac{x_{\cdot\cdot}^2}{n} \\
&= \frac{(357.7)^2}{8} + \frac{(352.5)^2}{8} \\
&\quad + \frac{(273.5)^2}{6} - 43984.80 \\
&= 7.93
\end{aligned}
$$

- SSE is what is left: $$\text{SSE} = 13.93 - 7.93 = 6.00$$.

### The ANOVA table

| Source | df | Sum of squares | Mean square | F |
|---|---|---|---|---|
| Treatment | 2 | 7.93 | 3.965 | 12.55 |
| Error | 19 | 6.00 | 0.3158 | |
| Total | 21 | 13.93 | | |

### Decision

- At $$\alpha = 0.01$$ the critical value is $$F_{2, 19, 0.01} = 5.93$$. The problem gives this value; otherwise it comes from the F table.
- Since $$12.55 > 5.93$$, the statistic is in the rejection region, so reject $$H_0$$ at $$\alpha = 0.01$$.
- Conclusion in context: at the 1% significance level there is evidence that the true average elastic modulus is different for at least one process, so it depends on which casting process is used.

## Which shortcut to use

| The question gives | SSTr from | SSE from |
|---|---|---|
| Group means and SDs (example 1) | $$\sum n_i (\bar{y}_{i\cdot} - \bar{y}_{\cdot\cdot})^2$$ | $$\sum (n_i - 1) s_i^2$$ |
| Group totals and the sum of squares of all values (example 2) | $$\sum \frac{y_{i\cdot}^2}{n_i} - \frac{y_{\cdot\cdot}^2}{n}$$ | $$\text{SST} - \text{SSTr}$$ |
| Two of SST, SSTr, SSE | the given value, or by subtraction | the given value, or by subtraction |

## Next class

- The ANOVA activity, then Chapters 11 and 2: correlation and simple linear regression.

## Clarifications

- **Example 1's SSE does not match its printed SDs exactly.** Using the four rounded standard deviations gives $$5 \times 6767.68 = 33838.4$$, not 33854.5. The deck's value comes from the unrounded data. Either value gives an F of about 25 and the same decision.
- **How much of multiple comparisons to expect.** The instructor's suggested-problems list for Chapter 10 says to skip multiple comparisons of treatment means. The slides give only the idea: ANOVA does not say which groups differ, pairwise t tests use MSE, and Bonferroni divides $$\alpha$$ by the number of tests.
- **Reading a p-value off the F table.** The table gives critical values for a few tail areas only. If $$F_{\text{obs}}$$ is beyond the value for 0.001, the p-value is below 0.001. If it falls between the values for two tail areas, the p-value is between those two areas.
