# STAT 251 — Lec 29 (Wed Nov 25) — Ch 8: comparing two population means with a pooled variance

This page is built from the after-class deck `Lecture_30_Chapter_8_CanvasPost_AL.pdf` (14 slides) and the posted handwritten "More Examples" file (Examples 6 and 7); the recording was not read for this page. Canvas numbers this class Lecture 30. The [question bank](../02-questions.md) lists this lecture under "Lec 29".

## The two-sample problem (slides 3 to 5)

### The situation

- There are two independent populations, with means $$\mu_1$$ and $$\mu_2$$ and standard deviations $$\sigma_1$$ and $$\sigma_2$$.
- A random sample is drawn from each one.
- The question is about the difference of the two means, $$\mu_1 - \mu_2$$.
- This course's method assumes the two population standard deviations are equal.

### The three forms of the hypotheses

- $$\Delta_0$$ is the hypothesised value of the difference $$\mu_1 - \mu_2$$.
  - Left-tailed test: $$H_0: \mu_1 - \mu_2 \ge \Delta_0$$ against $$H_a: \mu_1 - \mu_2 < \Delta_0$$.
  - Right-tailed test: $$H_0: \mu_1 - \mu_2 \le \Delta_0$$ against $$H_a: \mu_1 - \mu_2 > \Delta_0$$.
  - Two-tailed test: $$H_0: \mu_1 - \mu_2 = \Delta_0$$ against $$H_a: \mu_1 - \mu_2 \ne \Delta_0$$.
- Most questions compare the means directly, which makes $$\Delta_0 = 0$$.
- For example, $$H_0: \mu_1 \ge \mu_2$$ against $$H_a: \mu_1 < \mu_2$$ is the same as $$H_0: \mu_1 - \mu_2 \ge 0$$ against $$H_a: \mu_1 - \mu_2 < 0$$.

### Assumptions

- A random sample is drawn from each population.
- The sampled individuals are independent of each other.
- Both populations are Normal, or both samples are large enough for the Central Limit Theorem.
- The two populations have equal variances, $$\sigma_1^2 = \sigma_2^2$$.

## The pooled t test (slides 6 and 7)

### The pooled standard deviation

- Because the two variances are assumed equal, there is one common value $$\sigma$$ to estimate.
- Each sample gives its own estimate, $$s_1$$ and $$s_2$$. The **pooled standard deviation** $$s_p$$ combines them into one estimate of $$\sigma$$.
- Each sample variance is weighted by its degrees of freedom, so the larger sample counts for more.

$$
s_p = \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}}
$$

- $$s_p^2$$ always lies between $$s_1^2$$ and $$s_2^2$$, which is a quick check on the arithmetic.

### The test statistic

- $$\bar{x}_1$$ and $$\bar{x}_2$$ are the two sample means, from samples of sizes $$n_1$$ and $$n_2$$.
- The statistic has the usual shape: the estimate minus the hypothesised value, divided by the standard error.

$$
t = \frac{(\bar{x}_1 - \bar{x}_2) - \Delta_0}{s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}
$$

- Under $$H_0$$ it follows a t distribution with $$n_1 + n_2 - 2$$ degrees of freedom.
- The degrees of freedom are $$(n_1 - 1) + (n_2 - 1)$$: one is lost for each sample mean.

## The confidence interval for the difference (slide 8)

- The point estimate of $$\mu_1 - \mu_2$$ is $$\bar{x}_1 - \bar{x}_2$$.
- The interval is the point estimate plus or minus a margin of error, with the same standard error and degrees of freedom as the test.

$$
(\bar{x}_1 - \bar{x}_2) \pm t_{\alpha/2, \, n_1 + n_2 - 2} \; s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}
$$

## Worked example: two types of brick (slides 9 to 13)

### The setup

- The average densities of two types of brick, A and B, are compared.
- Both density distributions are assumed Normal with equal population variances.
- The task is to test the claim that the true mean densities are equal at $$\alpha = 0.05$$, and to find the 95% confidence interval for the difference.

| | Type A | Type B |
|---|---|---|
| Sample size | $$n_A = 8$$ | $$n_B = 10$$ |
| Sample mean | $$\bar{x}_A = 22.7$$ | $$\bar{x}_B = 21.5$$ |
| Sample SD | $$s_A = 0.8$$ | $$s_B = 0.6$$ |

### Hypotheses

- "Equal" is the claim, and it can fail in either direction, so the test is two-tailed.
- The hypotheses are $$H_0: \mu_A - \mu_B = 0$$ against $$H_a: \mu_A - \mu_B \ne 0$$, so $$\Delta_0 = 0$$.

### Pooled variance

$$
\begin{aligned}
s_p^2 &= \frac{(8 - 1)(0.8)^2 + (10 - 1)(0.6)^2}{8 + 10 - 2} \\
&= \frac{4.48 + 3.24}{16} \\
&= 0.4825 \\
s_p &= \sqrt{0.4825} = 0.695
\end{aligned}
$$

### Test statistic

- The degrees of freedom are $$8 + 10 - 2 = 16$$.

$$
\begin{aligned}
t_{\text{obs}} &= \frac{(22.7 - 21.5) - 0}{0.695 \sqrt{\frac{1}{8} + \frac{1}{10}}} \\
&= \frac{1.2}{0.3295} \\
&= 3.64
\end{aligned}
$$

### Decision

- The test is two-tailed, so each tail gets 0.025, and the table value is $$t_{0.025, 16} = 2.12$$.
- Since $$|3.64| > 2.12$$, the statistic is in the rejection region, so reject $$H_0$$ at $$\alpha = 0.05$$.
- Conclusion in context: at the 0.05 significance level, the true mean densities of the two types of brick are not equal.

### The 95% confidence interval

$$
\begin{aligned}
&(22.7 - 21.5) \pm 2.12 \times 0.3295 \\
&= 1.2 \pm 0.70 \\
&= (0.50, 1.90)
\end{aligned}
$$

- The interval does not contain the hypothesised value 0, so it gives the same decision as the test: reject $$H_0$$.
- The whole interval is above 0, which says type A is the denser brick on average.
- The deck prints a different interval for this step. See Clarifications.

## More examples (the posted handwritten file)

### Example 6: a lower-tail t test at a very small α

- A sample of $$n = 15$$ gives $$\bar{x} = 3107$$ and $$s = 188$$. The design value is 3200, and $$\alpha = 0.001$$.
- The hypotheses are $$H_0: \mu \ge 3200$$ against $$H_a: \mu < 3200$$, a lower-tail test with 14 degrees of freedom.

$$
\begin{aligned}
t &= \frac{3107 - 3200}{188 / \sqrt{15}} \\
&= \frac{-93}{48.54} \\
&= -1.916
\end{aligned}
$$

- The rule is to reject when $$t < -t_{0.001, 14} = -3.787$$.
- $$-1.916$$ is not below $$-3.787$$, so do not reject $$H_0$$.
- The sample mean is below 3200, but with $$\alpha$$ this small the evidence is not strong enough to conclude the true mean is below the design value.

### Example 7: rejection region, power, and what a larger sample does

- The setup is $$\sigma = 1.8$$, $$n = 100$$, and $$H_0: \mu \le 3$$ against $$H_a: \mu > 3$$ at $$\alpha = 0.05$$.
- The standard error is $$\frac{1.8}{\sqrt{100}} = 0.18$$.
- The rejection region for $$\bar{x}$$ is built from the value in $$H_0$$.

$$
\begin{aligned}
\bar{x} &\ge 3 + 1.645 \times 0.18 \\
\bar{x} &\ge 3.2961
\end{aligned}
$$

- The power when the true mean is $$\mu = 3.2$$ is the chance of landing in that region when $$\bar{x}$$ is centred at 3.2.

$$
\begin{aligned}
\text{power} &= P(\bar{x} \ge 3.2961 \mid \mu = 3.2) \\
&= P\left(Z \ge \frac{3.2961 - 3.2}{0.18}\right) \\
&= P(Z \ge 0.53) \\
&= 0.2981
\end{aligned}
$$

- With $$n = 400$$ the standard error halves to 0.09, so the cut-off moves down to $$3 + 1.645 \times 0.09 = 3.148$$.

$$
\begin{aligned}
\text{power} &= P\left(Z \ge \frac{3.148 - 3.2}{0.09}\right) \\
&= P(Z \ge -0.58) \\
&= 0.7190
\end{aligned}
$$

- Four times the sample size raised the power from about 0.30 to about 0.72.
- A larger sample raises the power and lowers the probability of a Type II error, with $$\alpha$$ unchanged at 0.05.

## Next class

- Chapter 10: analysis of variance (ANOVA).

## Clarifications

- **The deck's confidence interval for the bricks is too narrow.** Slide 13 writes the right formula but then prints $$1.2 \pm 0.33$$, which is $$(0.87, 1.53)$$. The 0.33 is only the standard error, $$0.695 \times \sqrt{\frac{1}{8} + \frac{1}{10}} = 0.3295$$. The margin of error is the table value times the standard error, $$2.12 \times 0.3295 = 0.70$$, so the interval is $$(0.50, 1.90)$$. The conclusion does not change, because both intervals exclude 0. The recording was not read, so whether this was corrected in class is not known.
- **Slide 4 calls $$\Delta_0$$ "the hypothesized value of the population mean".** It is the hypothesised value of the difference $$\mu_1 - \mu_2$$.
- **Pooled is not the same as averaged.** $$s_p^2$$ is the plain average of $$s_1^2$$ and $$s_2^2$$ only when the two samples are the same size. Otherwise each variance is weighted by $$n - 1$$.
