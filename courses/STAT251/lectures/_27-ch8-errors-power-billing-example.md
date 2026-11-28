# STAT 251 — Lec 27 (Fri Nov 20) — Ch 8: Type I and Type II errors, power, and one Z test worked from start to finish

This page is built from the after-class deck `Lecture_28_Chapter_8_CanvastPost_AL.pdf` (18 slides); the recording was not read for this page. Canvas numbers this class Lecture 28. Slides 3 and 4 repeat the errors table that closes the [lec 26 page](26-ch8-t-interval-example-hypothesis-tests-errors.md). Slide 9 is a picture in the deck. The [question bank](../02-questions.md) lists this lecture under "Lec 27".

## The two errors (slides 3 to 5)

### The four outcomes

- A test ends in one of two decisions, and the truth is one of two things, so there are four outcomes.

| Decision | $$H_0$$ true | $$H_0$$ false |
|---|---|---|
| Reject $$H_0$$ | Type I error | Correct decision |
| Do not reject $$H_0$$ | Correct decision | Type II error |

- A **Type I error** is rejecting $$H_0$$ when $$H_0$$ is true.
- A **Type II error** is not rejecting $$H_0$$ when $$H_0$$ is false.
- A good test rarely makes either error.

### The two probabilities

- $$P(\text{Type I error}) = \alpha$$, the significance level.
- $$P(\text{Type II error}) = \beta$$.
- You control $$\alpha$$ directly, because you choose the significance level.
- You do not choose $$\beta$$, and it is hard to control.
- $$\alpha$$ and $$\beta$$ are properties of the test, not of the data. They are fixed by how the test is set up, before any sample is taken.

### Why the decision is worded "do not reject"

- The deck's rule is to write "do not reject $$H_0$$" and never "accept $$H_0$$".
- Not rejecting only means the sample was not strong enough evidence against $$H_0$$.
- "Accept $$H_0$$" would claim that $$H_0$$ is true. That claim is a Type II error whenever $$H_0$$ is false, and its probability $$\beta$$ is not under your control.
- "Do not reject $$H_0$$" makes no claim that $$H_0$$ is true, so it avoids that risk.

## Power (slides 5 and 6)

- The **power** of a test is the probability of correctly rejecting $$H_0$$ when $$H_0$$ is false.

$$
\begin{aligned}
\text{power} &= P(\text{reject } H_0 \mid H_0 \text{ false}) \\
&= 1 - \beta
\end{aligned}
$$

- Power and $$\beta$$ split the same case, $$H_0$$ false, into "caught it" and "missed it", so they add to 1.
- You want the power to be large.

## What α means as a rate (slide 7)

- The slide takes $$H_0: \mu = 10$$ against $$H_1: \mu > 10$$ with $$\alpha = 5\%$$.
- It asks how often the test would wrongly reject $$H_0$$ if $$\mu = 10$$ were actually true.
- The answer is 5% of the time. That is what $$\alpha$$ is: the chance of a Type I error.

## What β depends on (slides 8 and 9)

- A Type II error happens when $$H_0$$ is false but the test does not reject it.
- The probability of a Type II error depends on three things.
  - The **effect size**, which is the difference between the value in $$H_0$$ and the true value. A larger difference is easier to detect, so $$\beta$$ is smaller.
  - The sample size. A larger $$n$$ makes $$\bar{x}$$ vary less, so $$\beta$$ is smaller.
  - The probability of a Type I error. A smaller $$\alpha$$ makes the test harder to pass, so $$\beta$$ is larger.
- The deck lists the three things. The directions are the standard ones, and the worked example below shows the first two with numbers.

## Worked example: the billing system (slides 10 to 17)

### The setup

- A department store's new billing system is cost-effective only if the mean monthly account is more than 170 dollars.
- A random sample of $$n = 400$$ monthly accounts has a sample mean of $$\bar{x} = 178$$ dollars.
- Monthly accounts are approximately Normal with a known $$\sigma = 65$$ dollars.
- The test uses $$\alpha = 0.05$$.

### (a) Is the system cost-effective?

- What the manager wants to show is "more than 170", so that goes in the alternative.
- The hypotheses are $$H_0: \mu \le 170$$ against $$H_a: \mu > 170$$, so $$\mu_0 = 170$$. This is an upper-tail test.
- $$\sigma$$ is known, so the statistic is Z. The standard error is $$\frac{65}{\sqrt{400}} = 3.25$$.

$$
\begin{aligned}
Z_{\text{obs}} &= \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}} \\
&= \frac{178 - 170}{3.25} \\
&= 2.46
\end{aligned}
$$

- Critical value approach: the upper 5% of the standard Normal starts at $$Z_{0.05} = 1.645$$. Since $$2.46 > 1.645$$, the statistic is in the rejection region, so reject $$H_0$$.
- p-value approach: the p-value is the chance of a sample mean of 178 or more when $$\mu = 170$$.

$$
\begin{aligned}
\text{p-value} &= P(\bar{x} \ge 178 \mid \mu = 170) \\
&= P(Z \ge 2.46) \\
&= 0.0069
\end{aligned}
$$

- Since $$0.0069 < 0.05$$, reject $$H_0$$. Both approaches always give the same decision.
- Conclusion in context: at the 0.05 significance level, the new system will be cost-effective.

### (b) The two errors in context

- A Type I error here is concluding that the system is cost-effective (true mean above 170) when it really is not.
- A Type II error here is concluding that the system is not cost-effective when it really is.

### (c) The rejection region written for the sample mean

- The test rejects when $$Z > 1.645$$. Solving that inequality for $$\bar{x}$$ gives the cut-off in dollars.

$$
\begin{aligned}
\frac{\bar{x} - 170}{3.25} &> 1.645 \\
\bar{x} &> 170 + 1.645 \times 3.25 \\
\bar{x} &> 175.35
\end{aligned}
$$

- The rejection region is $$\bar{x} > 175.35$$. Any sample mean above 175.35 dollars rejects $$H_0$$.

### (d) The probability of a Type II error at a true mean of 180

- A true mean of 180 belongs to $$H_a$$, so $$H_0$$ is false, and the only possible error is not rejecting.
- Not rejecting means the sample mean falls below the cut-off, $$\bar{x} < 175.35$$.
- When $$\mu = 180$$, $$\bar{x}$$ is Normal with mean 180 and the same standard error 3.25, so standardise with 180, not 170.

$$
\begin{aligned}
\beta &= P(\bar{x} < 175.35 \mid \mu = 180) \\
&= P\left(Z < \frac{175.35 - 180}{3.25}\right) \\
&= P(Z < -1.43) \\
&= 0.0764
\end{aligned}
$$

### (e) The power at a true mean of 180

$$
\begin{aligned}
\text{power} &= 1 - \beta \\
&= 1 - 0.0764 \\
&= 0.9236
\end{aligned}
$$

- When the true mean is 180, the test makes the correct decision 92.36% of the time.

### The order of the steps for β and power

- Step 1 is to find the cut-off for $$\bar{x}$$ using the value in $$H_0$$ (here 170).
- Step 2 is to find the probability of landing on the "do not reject" side of that cut-off using the true mean (here 180). That probability is $$\beta$$.
- Step 3 is power, which is $$1 - \beta$$.

## Next class

- More on hypothesis tests about the mean, with examples.

## Clarifications

- **Slide 16 prints an equals sign inside the probability.** The step that standardises 175.35 should read $$P\left(\frac{\bar{x} - \mu^*}{\sigma / \sqrt{n}} < \frac{175.35 - 180}{3.25}\right)$$, with a less-than sign. The numbers that follow on the slide are correct.
- **Two different means appear in one problem.** The cut-off 175.35 is built from $$\mu_0 = 170$$, because the rejection rule is always set assuming $$H_0$$ is true. $$\beta$$ and power are then computed at the true mean, 180, because they describe what happens when $$H_0$$ is false.
