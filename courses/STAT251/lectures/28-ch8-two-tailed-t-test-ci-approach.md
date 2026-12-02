# STAT 251 — Lec 28 (Mon Nov 23) — Ch 8: a two-tailed t test done three ways, and eleven clicker questions

This page is built from the after-class deck `Lecture_29_Chapter_8_CanvasPost_AL.pdf` (10 slides) and the posted clicker file with its answer key (11 questions); the recording was not read for this page, so the class's answer percentages are not here. Canvas numbers this class Lecture 29. Slide 8 is a picture in the deck. The [question bank](../02-questions.md) lists this lecture under "Lec 28".

## Worked example: viscosity of asphalt (slides 3 to 7)

### The setup

- An application requires the true average viscosity of a rubber-modified asphalt to be 3000 cps.
- A random sample of $$n = 5$$ gives a sample mean of $$\bar{x} = 2887.6$$ cps and a sample standard deviation of $$s = 84$$ cps.
- The population is assumed Normal.
- The question asks whether the requirement appears to be satisfied.

### Hypotheses and test statistic (slide 4)

- The requirement is one exact value, and the mean could miss it on either side, so the test is two-tailed.
- The hypotheses are $$H_0: \mu = 3000$$ against $$H_a: \mu \ne 3000$$, so $$\mu_0 = 3000$$.
- No $$\alpha$$ is given, so the deck uses $$\alpha = 0.05$$.
- $$\sigma$$ is unknown and $$s$$ replaces it, so the statistic is t with $$n - 1 = 4$$ degrees of freedom.

$$
\begin{aligned}
t &= \frac{\bar{x} - \mu_0}{s / \sqrt{n}} \\
&= \frac{2887.6 - 3000}{84 / \sqrt{5}} \\
&= \frac{-112.4}{37.57} \\
&= -2.992
\end{aligned}
$$

### Method 1: the critical value (slide 5)

- A two-tailed test splits $$\alpha$$ between the two tails, so each tail gets $$\frac{\alpha}{2} = 0.025$$.
- The table value is $$t_{0.025, 4} = 2.776$$.
- The rule is to reject $$H_0$$ when $$|t| > 2.776$$.
- Here $$|-2.992| = 2.992 > 2.776$$, so reject $$H_0$$ at $$\alpha = 0.05$$.
- Conclusion in context: the requirement that the true average viscosity is 3000 cps is not satisfied.

### Method 2: the p-value (slide 6)

- A two-tailed p-value is twice the one-tail area beyond the observed statistic, because a result this extreme in either direction counts against $$H_0$$.

$$
\begin{aligned}
\text{p-value} &= 2 \times P(t_4 \le -2.992)
\end{aligned}
$$

- The t table gives areas only at certain values, so the tail area is bracketed, not computed.
- In the row for 4 degrees of freedom, 2.992 falls between the values for tail areas 0.025 and 0.02.
- So $$P(t_4 \le -2.992)$$ is between 0.02 and 0.025, and the p-value is between 0.04 and 0.05.
- The p-value is below $$\alpha = 0.05$$, so reject $$H_0$$. The conclusion is the same as Method 1.

### Method 3: the confidence interval (slide 7)

- The rule: reject $$H_0$$ when the $$(1 - \alpha)100\%$$ confidence interval for $$\mu$$ does not include the hypothesised value $$\mu_0$$.
- The test is two-tailed with $$\alpha = 0.05$$, so the matching interval is the 95% interval.

$$
\begin{aligned}
&\bar{x} \pm t_{0.025, 4} \frac{s}{\sqrt{n}} \\
&= 2887.6 \pm 2.776 \times \frac{84}{\sqrt{5}} \\
&= 2887.6 \pm 104.28 \\
&= (2783.32, 2991.88)
\end{aligned}
$$

- The interval does not include 3000, so reject $$H_0$$. The requirement is not satisfied.
- Why this works: the interval holds every value of $$\mu_0$$ that a two-tailed test at $$\alpha = 0.05$$ would not reject. The interval and the test use the same $$\bar{x}$$, the same standard error and the same table value.

## The p-value as an area (slide 8)

- The slide is a picture for $$H_0: \mu \ge 10$$ against $$H_a: \mu < 10$$.
- For that lower-tail test the p-value is the area in the lower tail beyond the observed statistic.
- One-tailed tests use one tail area. Two-tailed tests double it.

## Next class

- Hypothesis tests about the difference of two population means, with examples.

## In class

The deck's last content slide says more questions were discussed as clicker questions. The eleven below are from the posted clicker file, with the answers from its key.

### Clicker 1: correct decision or error

- The test is $$H_0: \mu \le 47$$ against $$H_a: \mu > 47$$. You conclude that the mean is greater than 47, and its true value is really 52.
- The answer is A, a correct decision.
- A true mean of 52 makes $$H_0$$ false, and you rejected it. Rejecting a false $$H_0$$ is neither error.

### Clicker 2: which model gives the critical value

- Reading scores are believed Normal. Fifteen randomly chosen students have a mean of 73 and an SD of 8, and the teacher wants a confidence interval for the population mean.
- The answer is B, the t model with 14 degrees of freedom.
- The SD comes from the sample, so $$\sigma$$ is unknown and the model is t with $$n - 1 = 14$$ degrees of freedom.
- A sample of 15 is not too small, because the population is Normal.

### Clickers 3 to 8: the jam jar label

- The shared setup: a brand's label lists a content weight of 269 grams. A sample of 100 jars from the main factory has an average content weight of 264 grams. The test asks whether the label correctly states the content weight. From question 6 on, the standard deviation of the weights is known to be $$\sigma = 10$$ grams.
- Clicker 3 asks for the parameter of interest. The answer is C, the mean weight of all jars of this brand from the main factory. A parameter describes the population, so it is neither 269 nor 264, which are a claimed value and a sample statistic.
- Clicker 4 asks for the null hypothesis. The answer is D, that the mean weight of jars produced in the main factory is 269 grams. A hypothesis is about the population mean, never about the sampled jars, and $$H_0$$ holds the label's value.
- Clicker 5 asks for the alternative. The answer is D, that the mean weight of jars produced in the main factory is not equal to 269 grams. "Correctly states" can fail in either direction, so the test is two-tailed.
- Clicker 6 asks for the test statistic. The answer is B, which is $$-5$$.

$$
\begin{aligned}
Z &= \frac{264 - 269}{10 / \sqrt{100}} \\
&= \frac{-5}{1} \\
&= -5
\end{aligned}
$$

- Clicker 7 asks about the p-value. The answer is A, close to 0. A Z of $$-5$$ is five standard errors from the hypothesised mean, and almost no area lies beyond it in either tail.
- Clicker 8 asks for the conclusion. The answer is A, reject the null hypothesis at the 5% significance level. The choices that say "proved" are wrong: a test gives evidence against $$H_0$$, and it never proves that $$H_0$$ is false or true.

### Clickers 9 and 10: a confidence interval used as a test

- A 99% confidence interval for the mean IQ of a population is $$(100, 105)$$.
- Clicker 9 asks whether you would reject the null hypothesis that the mean IQ is 106 at level 0.01 in a two-sided test. The answer is A, yes. The 99% interval matches a two-sided test at $$\alpha = 0.01$$, and 106 is outside it.
- Clicker 10 asks the same at the 5% significance level. The answer is A, yes. Rejecting at 0.01 means the p-value is at most 0.01, which is also below 0.05. The 95% interval is narrower than the 99% interval, so 106 is outside it as well.

### Clicker 11: sample size from the standard error

- The sample SD of the letter weights is 7 grams, and the standard error of the mean weight is 1 gram.
- The answer is D, 49 letters.

$$
\begin{aligned}
\frac{s}{\sqrt{n}} &= 1 \\
\sqrt{n} &= 7 \\
n &= 49
\end{aligned}
$$

## Clarifications

- **Slide 5 prints the table value as 2.7776 once.** The value is $$t_{0.025, 4} = 2.776$$, which the next line of the slide uses.
- **Slide 7 calls 3000 "the true mean".** 3000 is the hypothesised value $$\mu_0$$. The true mean is unknown, and the test's conclusion is that it does not appear to be 3000.
- **The interval-to-test rule only runs one way across levels.** A value outside the 99% interval is rejected at 0.01 and at every larger $$\alpha$$, such as 0.05. A value outside the 95% interval is rejected at 0.05, but the 95% interval alone cannot tell you the decision at 0.01, because the 99% interval is wider and might include the value.
- **The interval method as taught is for two-tailed tests.** The deck pairs a $$(1 - \alpha)100\%$$ interval with a two-tailed test at level $$\alpha$$.
