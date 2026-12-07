# STAT 251 — Topic Ledger

Built from the **official Learning Outcomes doc** (Dept of Statistics, rev. Dec 20 2025). The
instructor says: *"Refer to this document throughout the course to clarify the outcomes you are
expected to attain."* That makes this the exam blueprint — the chapter list is not.

Grades and next reviews live only in `ledger.md`, where the quiz scripts own them. A ledger topic starts with the
codes of the outcomes it covers (`1b–c Box plots`), so the site's Topics tab can show each outcome's grade and next
review. An outcome without a code, such as 1+, is found by its words instead.

---

## 1. Exploratory data analysis · Ch 1
| # | Outcome |
|---|---|
| 1a | Distinguish types of data |
| 1b | Interpret boxplots, histograms; mean/median/mode/variance/IQR *(so far: freq table, pie, bar, dot, stem-leaf, histogram, box plot, mean, median, range, variance, SD, percentiles, quartiles, IQR)* |
| 1c | Choose the right summary method for a data set *(lec 4: median and IQR versus mean and s, box plot versus histogram)* |
| 1d | Identify features describing a distribution *(lec 3: mound type, shape, centre, spread, outliers; lec 4: the $$1.5 \times \text{IQR}$$ outlier rule)* |
| 1e | Use software for data summary / EDA |
| 1+ | Descriptive vs. inferential statistics *(lecture-added; not in the LO doc)* |

## 2. Probability basics · Ch 3
| # | Outcome |
|---|---|
| 2a | Rudimentary mathematical properties of probability *(lec 5: outcome probabilities lie in [0, 1] and sum to 1, countable additivity, a subset has the smaller probability)* |
| 2b | Describe the sample space *(lec 5: coin flips, accident counts, two component lifetimes; discrete, continuous, bivariate)* |
| 2c | Probability as long-run relative frequency *(lec 6: the proportion-of-heads graph, long run versus short run)* |
| 2d | Independent vs. mutually exclusive vs. complementary *(lec 5: disjoint and complementary; lec 6: independence, three equivalent tests)* |
| 2e | Judge whether an independence assumption is justifiable *(lec 6: never assume it unless stated or physically certain; disjoint events are never independent)* |
| 2f | Probabilities of single, complementary, union, intersection *(lec 5: complement rule, general addition rule, the three-event rule as an exercise)* |
| 2g | Venn diagrams *(lec 5: complement, intersection, union, disjoint pictures)* |
| 2h | Independence + conditional probability to solve problems *(lec 6: definition, multiplication rule, the switches example)* |
| 2i | Posterior probabilities — tree diagrams / Bayes *(WeBWorK 2: which plant the defective item came from, which factory, the iClicker left in the 5th class; lec 7 Sep 23 covers it)* |
| 2j | Law of total probability *(WeBWorK 2: the marginal P(C) read off a two-stage tree; lec 7 Sep 23)* |
| 2k | **Reliability of series/parallel circuits** *(WeBWorK 2: parallel block in series with a third component, and the set-notation version of the same circuit; lec 7: the four-component system, parallel block times series block)* |

## 3. Random variables — discrete & continuous · Ch 4–6
| # | Outcome |
|---|---|
| 3a | Identify discrete vs. continuous *(lec 8: finite set or sequence of values versus an interval; P at a point is 0 for continuous)* |
| 3b | Probabilities over finite discrete sets *(lec 8: pmf properties, find k, probability statements)* |
| 3c | Continuous probabilities using calculus *(lec 9: probability as area under the pdf, endpoints do not matter)* |
| 3d | Mean/variance of discrete RVs (Bernoulli, Binomial, Geometric, Poisson) *(lec 8: general discrete mean and variance, the shortcut; lec 15: Bernoulli $$p$$ and $$p(1 - p)$$, Binomial $$np$$ and $$np(1 - p)$$)* |
| 3e | Find constants making a pdf legitimate *(lec 9: total area 1 gives the constant)* |
| 3f | pdf ↔ cdf both directions *(lec 8: discrete cdf as a step function; lec 9: integrate f to get F, differentiate F to get f)* |
| 3g | Mean/var/median/IQR of continuous RVs (integration by parts) *(lec 9 video: E and Var by integration, median and quartiles from F, Example 7)* |
| 3h | Uniform distribution characteristics *(lec 9 video: mean $$\frac{a + b}{2}$$, variance $$\frac{(b - a)^2}{12}$$, derived as an exercise)* |
| 3i | Exponential distribution characteristics *(lec 9 video: mean $$\frac{1}{\lambda}$$, variance $$\frac{1}{\lambda^2}$$, by parts)* |
| 3j | Expectation & variance operators on linear combinations *(lec 10: E(aX + b), the mean of a sum, Var(aX + bY + c) with the covariance term, proof of the shortcut)* |
| 3k | Var of sum/average vs. var of a multiple *(lec 10: variance of a sum of independent variables, $$\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}$$, $$\operatorname{Var}(X_1 + X_2)$$ versus $$\operatorname{Var}(2X_1)$$; lec 14: $$\bar{X} \sim N(\mu, \frac{\sigma^2}{n})$$ for a Normal sample, the total and the mean give the same z)* |
| 3l | pdf/cdf of functions of one RV (simple polynomials) *(lec 12: the cdf method, $$F_Y$$ as a probability statement about $$X$$ then differentiate; $$Y = e^X$$ for a uniform, $$Y = X^2$$ needs both roots)* |
| 3m | pdf/cdf of **min/max** of independent RVs, incl. non-identical *(lec 10: cdf of the max as a product of cdfs, pdf by the chain rule; lec 12: cdf of the min through the complement, the max of two different uniforms as a piecewise cdf)* |
| 3n | **Min/max lifetimes of series/parallel circuits** *(lec 10: a parallel system's lifetime is the max, a series system's is the min; lec 12: the min of n exponentials is exponential with rate $$n\lambda$$)* |
| 3o | Normal properties, incl. preservation under linear transformation *(lec 13: symmetric bell shape, $$\mu$$ is the centre and the median, $$\sigma$$ the spread, the 68-95-99.7 rule, the pdf; $$Z = \frac{X - \mu}{\sigma}$$ is $$N(0, 1)$$; lec 14: $$aX + b$$ stays Normal, a linear combination of independent Normals is Normal with means added by the coefficients and variances by their squares, $$\phi$$ and $$\Phi$$)* |
| 3p | Normal: probability, percentile, $$\mu$$ given $$\sigma^2$$ (and vice versa), $$\mu$$ and $$\sigma^2$$ from two probabilities *(lec 13: z-scores, Table A areas to the left, forward and backward three-step calculations, pnorm)* |
| 3q–s | Binomial — recognise, characteristics, compute *(lec 16: exactly, fewer than, at most and at least as pmf sums or complements; lec 17: Binomial or not by the 10% condition, Activity 7 guessing on a quiz; lec 15: a Bernoulli trial is 1 on success and 0 on failure, mean $$p$$ and variance $$p(1 - p)$$; the Binomial counts successes in $$n$$ independent trials with one $$p$$, pmf $$\binom{n}{x} p^{x}(1 - p)^{n - x}$$, mean $$np$$, variance $$np(1 - p)$$; the three assumptions and the 10% condition for sampling without replacement)* |
| 3t–v | Geometric — recognise, characteristics (incl. **return period**), compute *(lec 17: trials until the first success, pmf $$p(1 - p)^{x - 1}$$, mean $$\frac{1}{p}$$ is the return period, variance $$\frac{1 - p}{p^2}$$, cdf $$1 - (1 - p)^x$$ by the geometric series)* |
| 3w–y | Poisson **process** — recognise, counts in an interval, **wait time between events** *(lec 18: four process properties, the rate scales to $$\lambda t$$, the time between events is exponential with mean $$\frac{1}{\lambda}$$; ledger row 3w–aa; lec 19: Activity 6 on earthquake recurrence intervals, $$P(T > t) = P(X_t = 0) = e^{-\lambda t}$$, the $$k$$th event after time $$t$$ means at most $$k - 1$$ events in $$t$$, convert $$t$$ into the rate's unit first; ledger row 3y)* |
| 3z–aa | Poisson distribution — characteristics, compute *(lec 18: pmf $$\frac{\lambda^x e^{-\lambda}}{x!}$$, sums to 1 by the series for $$e^{\lambda}$$, mean and variance both $$\lambda$$; ledger row 3w–aa)* |
| 3bb | Poisson approximation to Binomial *(lec 18: use $$\text{Poisson}(np)$$ when $$n \ge 20$$ and $$np < 5$$, checked first)* |
| 3cc | **Pick the right model for a situation; combine models** *(lec 19: the which-distribution drill, Binomial for a fixed $$n$$, Geometric for trials to the first success, Poisson for a rate over an interval, exponential for the wait, and a per-trial probability from one model feeding a Binomial count; ledger row 3cc)* |

## 4. Normal approximation · Ch 7
| # | Outcome |
|---|---|
| 4a | Binomial → Poisson approximation |
| 4b | Binomial → Normal approximation *(lec 22: use $$N(np, np(1 - p))$$ when both $$np \ge 5$$ and $$n(1 - p) \ge 5$$; the Binomial is a sum of $$n$$ Bernoulli trials, so the CLT for a sum applies; Example 3 compares the exact Binomial with the approximation without and with the continuity correction; ledger row 4b)* |
| 4c | Normal approximation to the Poisson *(lec 23: use $$N(\lambda, \lambda)$$ when $$\lambda \ge 20$$, because the Poisson mean and variance are both $$\lambda$$; standardise with $$\sqrt{\lambda}$$; the continuity correction applies because the Poisson is a count; Example 4 with 55 particles per second; ledger row 4c)* |
| 4d | **Continuity correction** — why it matters *(lec 22 and 23: the bar for a whole number $$k$$ runs from $$k - 0.5$$ to $$k + 0.5$$, so at most $$k$$ ends at $$k + 0.5$$ and at least $$k$$ starts at $$k - 0.5$$, strict inequalities are rewritten first, and without it the approximation to $$P(X = k)$$ is 0, because the continuous Normal $$Y$$ has $$P(Y = k) = 0$$; Example 3 gave 0.0287 without it and 0.0571 with it, against the exact 0.0547; ledger row 4d)* |
| 4e | CLT applied to sums and averages *(lec 21: statistic vs parameter, the sampling distribution, $$\bar{X}$$ has mean $$\mu$$ and standard error $$\frac{\sigma}{\sqrt{n}}$$, exactly Normal from a Normal population, approximately $$N(\mu, \frac{\sigma^2}{n})$$ from any population when $$n \ge 20$$, the total $$T \approx N(n\mu, n\sigma^2)$$; lec 22: the CLT is needed for a skewed population with $$n \ge 20$$ and not needed for a Normal population, where $$\bar{X}$$ is exactly Normal for any $$n$$, and the activity on the average of 100 exponential call lengths; ledger row 4e)* |

## 5. Foundations of inference · Ch 8
| # | Outcome |
|---|---|
| 5a | Sample statistic vs. population parameter |
| 5b–d | Point and interval estimation and unbiased estimators *(lec 23: inference from a sample to a population, point estimate as one number and interval estimate as a range, estimator as the formula and estimate as its value, unbiased when $$E(\hat{\theta}) = \theta$$, bias $$E(\hat{\theta}) - \theta$$, $$\bar{X}$$ unbiased for $$\mu$$ and $$S^2$$ for $$\sigma^2$$, and of two unbiased estimators the one with the smaller standard error; ledger row 5b–d)* |
| 5e–f | Confidence interval for μ with σ known *(lec 24: $$\bar{X}$$ Normal when n is large (CLT) or the population is Normal, the interval $$\bar{x} \pm Z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$$ derived from the standard Normal, $$Z_{\alpha/2}$$ 1.645, 1.96 and 2.575 for 90%, 95% and 99%, wider with a higher level and narrower with a larger n, point estimate plus or minus margin of error; ledger row 5e–f)* |
| 5g–i | Hypothesis tests about μ: components of a hypothesis test, using normality or the CLT for testing, and the p-value approach **and** critical value approach *(lec 26: $$H_0$$ holds the equality and $$H_a$$ is what the test tries to establish, the three forms, $$Z$$ with $$\sigma$$ known and $$t_{n-1}$$ with $$s$$, the p-value as the chance of a result as extreme or more toward $$H_a$$ assuming $$H_0$$, reject when the p-value is at most $$\alpha$$, critical values and rejection regions; ledger row 5g–i; 5h is folded in)* |
| 5j | Confidence intervals and two-tailed tests: relationship between CIs and hypothesis tests *(lec 28: reject $$H_0: \mu = \mu_0$$ at level $$\alpha$$ when the $$(1 - \alpha)100\%$$ interval excludes $$\mu_0$$, 95% pairs with 0.05 and 99% with 0.01, a rejection at 0.01 carries to 0.05 but never the reverse; ledger row 5j)* |
| 5k | t-distribution family and its link to the Normal *(lec 25: $$s$$ replaces $$\sigma$$, so $$\frac{\bar{X} - \mu}{s / \sqrt{n}} \sim t_{n-1}$$, the interval $$\bar{x} \pm t_{\alpha/2, \, n-1} \frac{s}{\sqrt{n}}$$, symmetric about 0 with thicker tails than the Normal, approaches Z as n grows, Z allowed when $$n \ge 30$$, needs a random sample and a Normal population unless n is large; ledger row 5k)* |
| 5l–m | Type I and Type II errors, in context *(lec 26: Type I rejects a true $$H_0$$ with probability $$\alpha$$, Type II keeps a false $$H_0$$ with probability $$\beta$$, the decision table; ledger row 5l–m)* |
| 5n–o | Power and the probability of a Type II error: interpret **and calculate** power, and the effect of n, effect size and α on power and β *(lec 27 and lec 29: power is $$1 - \beta$$, the rejection region for $$\bar{x}$$ is built from $$\mu_0$$ and $$\beta$$ is found at the true mean, a larger n, effect size or $$\alpha$$ raises power; ledger row 5n–o)* |

## 6. Inference on Normal means · Ch 8
| # | Outcome |
|---|---|
| 6a | Definition of the t statistic |
| 6b | Inference for one mean, $$\sigma^2$$ known and unknown; CIs + 1/2-sided tests |
| 6c | Difference of two means with a pooled variance, equal variances assumed *(lec 29: independent random samples from Normal populations with equal variances, $$s_p^2$$ weights each sample variance by $$n - 1$$, the t statistic has $$n_1 + n_2 - 2$$ degrees of freedom, the interval for $$\mu_1 - \mu_2$$ uses the same standard error; ledger row 6c)* |

## 7. One-way ANOVA · Ch 10
| # | Outcome |
|---|---|
| 7a | When one-way ANOVA fits and its hypotheses: when ANOVA is / isn't appropriate *(lec 30, with 7c: three or more group means, a quantitative response and one categorical factor, $$H_0$$ all means equal against at least one differs, rejecting does not say which; ledger row 7a)* |
| 7b | Modeling assumptions *(ANOVA modelling assumptions, lec 30 and WW9: the model $$Y_{ij} = \mu_i + \epsilon_{ij}$$, independent observations, a Normal population per group, equal population variances; equal means is H0, not an assumption; ledger row 7b)* |
| 7c | Null and alternative hypotheses *(lec 30, with 7a; ledger row 7a)* |
| 7d | Partition of total SS into within / between *(with 7e–7h: the one-way ANOVA table and the F test, lec 30, lec 31 and WW9: SST = SSTr + SSE in the deck and SST = SSF + SSE in WeBWorK, df k − 1 and N − k, F = MSF/MSE, MSE estimates the common variance; ledger row 7d–h)* |
| 7e | Degrees of freedom for each SS |
| 7f | Interpret an ANOVA table |
| 7g | Perform the F test |
| 7h | Estimate within-group variance |
| 7i | Read software ANOVA output *(lec 31: R's table has the factor's row and a Residuals row; questions sit in ledger row 7d–h)* |

## 8. Bivariate data & simple linear regression · Ch 2, 11
| # | Outcome |
|---|---|
| 8a | Spot a relationship from a scatterplot *(lec 32: direction, form, strength and outliers, positive and negative association, lurking variables, and correlation is not causation, only a designed experiment shows cause; ledger row 8a)* |
| 8b–c | Properties of sample correlation; interpret it *(lec 32: the sample covariance with $$n - 1$$ and its shortcut, $$r = \frac{\operatorname{cov}(x, y)}{s_x s_y}$$, $$r$$ between $$-1$$ and $$1$$, no units, the same when $$x$$ and $$y$$ swap, linear only, not resistant to outliers; ledger row 8b–c)* |
| 8d | Identify the response variable *(lec 32: the explanatory variable $$x$$ is fixed by the experimenter and the response $$Y$$ is random for a fixed $$x$$; questions sit in ledger row 8a)* |
| 8e | Least squares estimation *(lec 33: the model $$Y = \beta_0 + \beta_1 X + \varepsilon$$ with $$\varepsilon \sim N(0, \sigma^2)$$, residuals, minimizing the residual sum of squares, $$b_1 = r \frac{s_y}{s_x}$$, $$b_0 = \bar{y} - b_1 \bar{x}$$, the line through $$(\bar{x}, \bar{y})$$; ledger row 8e)* |
| 8f | Fit a linear model via software |
| 8g | Interpret parameter estimates *(lec 33: the slope as the change in predicted $$y$$ per unit of $$x$$, the intercept only near $$x = 0$$, $$r^2$$ and $$SST = SSR + SSE$$, $$s^2 = \frac{SSE}{n - 2}$$; lec 34 adds $$SSR$$, $$SSE$$ and $$r^2 = \frac{SSR}{SST}$$ with a full worked example; ledger row 8g–h)* |
| 8h | Evaluate fit via residuals |
| 8i | Inference for the slope — CIs and tests *(lec 34: $$H_0: \beta_1 = 0$$ for a useful linear relationship, $$t = \frac{b_1}{s_{b_1}}$$ with $$n - 2$$ degrees of freedom, $$s_{b_1} = \frac{s}{s_x \sqrt{n - 1}}$$, the interval $$b_1 \pm t_{\alpha/2,\, n-2}\, s_{b_1}$$; ledger row 8i)* |
| 8j | Read software regression output |

---

## Notes on where marks get lost
- **Circuits appear twice** (2k reliability, 3n min/max lifetimes) and are the least
  "textbook-feeling" items on the list. Easy to skip in review, easy to examine.
- **3cc is the hard one** — choosing *which* distribution fits a situation. That's exactly what
  interleaved practice trains and blocked practice doesn't. Mixed-model drills, always.
- **5n calculate power** and **5o** — students usually learn to *describe* power and never
  practise computing it.
- Several outcomes say "using software" (1e, 7i, 8f, 8j) — those are the labs. Don't treat lab
  work as separate from exam prep.
- **Presentation costs marks on written answers** (lecture 20). Define the random variable in
  words and give its distribution with both parameters; "X is Normal" with no mean and variance
  earns only part marks. Write the general formula before substituting numbers.

## Look-alikes

Topics that are easy to mix up. When a quiz picks a question from one, a question from its look-alike comes right after it.

| Topic | Look-alike | Why they get confused |
|---|---|---|
| 3a–b Random variables and the pmf | 3f Discrete cdf | The pmf gives the probability of one exact value, while the cdf adds up the probabilities of every value up to x, and the two share a letter, lower-case f and capital F. |
| 3c Continuous random variables and the pdf | 3f Continuous cdf in both directions | A pdf value is a density that can exceed 1 and only areas under it are probabilities, while a cdf value is itself a probability, and each is found from the other by integrating or differentiating. |
| 3a–b Random variables and the pmf | 3c Continuous random variables and the pdf | Both are written f, but a pmf value is the probability of that value, while a pdf value is not a probability and any single point has probability 0. |
| 2d–e Independence | 2g Events as sets and Venn diagrams | Disjoint events cannot happen together, while independent events overlap by exactly the product of their probabilities, so two disjoint events with positive probability are never independent. |
| 2h Conditional probability and the multiplication rule | 2i Bayes' theorem and the law of total probability | Both divide the same intersection, but the given event sets the denominator, so the chance of A given B is not the chance of B given A, and Bayes' theorem turns one into the other. |
| 2k Reliability of series and parallel systems | 3m–n Maximum and minimum of independent random variables | The same circuits come back as lifetimes: a series system needs every part, so its reliability is a product and its lifetime is the minimum, while a parallel system fails only when every part fails and its lifetime is the maximum. |
| 3l Functions of one random variable | 3m–n Maximum and minimum of independent random variables | Both find a new pdf by writing a cdf and differentiating, but a function of one variable rewrites the event in terms of that one variable, while a max or min multiplies the cdfs, or the survival probabilities, of several independent variables.
| 3p Z-scores and standard Normal calculations | 3f Continuous cdf in both directions | Both find a value from a given proportion, but a Normal backward problem reads z off Table A and unstandardises, while a general continuous one solves F(x) = p by integration; and the Normal cdf has no closed form, which is why the table exists. |
| 3j Rules for the mean and variance | 3j–k Covariance, sums and the sample mean | Doubling one value multiplies its variance by 4, while adding two independent values with that same variance only doubles it, so the two answers get swapped. |
| 1b Percentiles, quartiles and the IQR | 1b–c Box plots | The fences come from the quartiles and the IQR, but a whisker stops at the last observation inside its fence, not at the fence and not always at the minimum or maximum. |
| 3d Mean and variance of a discrete random variable | 1b Mean and median | A random variable's mean weights each possible value by its probability, while the Chapter 1 sample mean adds up the data and divides by n, and both are called the mean. |
| 3o Linear combinations of Normals and the sample mean | 3j–k Covariance, sums and the sample mean | Both give a sum's mean and variance by the same arithmetic, but the Chapter 4 version works for any variables and stops at the two numbers, while the Normal fact adds the shape, so only when the parts are Normal and independent can a probability for the sum or the mean be read from Table A. |
| 4e CLT for averages and sums | 3o Linear combinations of Normals and the sample mean | Both end at X̄ ~ N(μ, σ²/n) and T with mean nμ and variance nσ², but lecture 14 needs a Normal population and is exact for any n, while the CLT takes any population and is only approximate, and only once n ≥ 20. |
| 3q–s Bernoulli and Binomial distributions | 3j–k Covariance, sums and the sample mean | A Binomial count is the sum of n independent Bernoulli trials, so its mean np and variance np(1 − p) are the Chapter 4 sum rules applied to identical parts; the Binomial answer is the sum's, so dividing the variance by n, as for the sample mean, is the wrong move here. |
| 3t–v Geometric distribution | 3q–s Bernoulli and Binomial distributions | Both are built from independent trials with one success probability, but the Binomial fixes the number of trials and counts the successes, while the Geometric counts the trials until the first success, so its values start at 1 and have no upper limit. |
| 3w–aa Poisson process and Poisson distribution | 3g–i Mean, variance, uniform and exponential | The same rate runs both, but the Poisson counts events in an interval and is discrete with the rate as its mean, while the exponential is the continuous waiting time between events with one over the rate as its mean, so the two means get swapped. |
| 3bb Poisson approximation to the Binomial | 3q–s Bernoulli and Binomial distributions | The approximation answers a Binomial question with the Poisson pmf at rate np, and it is only allowed when n is at least 20 and np is below 5, so using it without the check, or using the exact Binomial when the question asks for the approximation, loses the marks. |
| 3y Waiting times in a Poisson process | 3w–aa Poisson process and Poisson distribution | Both answers are e^(−λt), but for the count it is the Poisson zero term P(X_t = 0) and for the wait it is the exponential upper tail P(T > t); a wait longer than t is the count being 0, a wait for the kth event is the count being at most k − 1, and the 1 − belongs to the cdf side only. |
| 3bb Poisson approximation to the Binomial | 3w–aa Poisson process and Poisson distribution | Both end in a Poisson pmf, but the approximation stands in for a Binomial with a fixed n and uses λ = np, allowed only when n ≥ 20 and np < 5, while a real Poisson count has a rate per interval, λt, and no n at all, so writing λ = np for a rate problem or checking n ≥ 20 for a Poisson process are the two crossed wires. |
| 3cc Which distribution fits | 3q–s Bernoulli and Binomial distributions | A which-model question is usually lost by defaulting to the Binomial: a Binomial count needs a fixed n with a success probability on every trial, a Geometric counts trials to the first success, a Poisson has a rate and no n, and an exponential is a time rather than a count. |
| 4b Normal approximation to the Binomial | 3bb Poisson approximation to the Binomial | Both stand in for a Binomial count, but the Poisson is for rare successes, with n at least 20 and np below 5, while the Normal needs np and n(1 - p) both at least 5 and takes the continuity correction, so the conditions decide which one is allowed. |
| 4c Normal approximation to the Poisson | 4b Normal approximation to the Binomial | Both replace a count by a Normal and take the continuity correction, but the Poisson needs λ ≥ 20 and uses N(λ, λ), while the Binomial needs np ≥ 5 and n(1 − p) ≥ 5 and uses N(np, np(1 − p)). |
| 5e–f Confidence interval for μ with σ known | 5k t-distribution and the confidence interval for μ with σ unknown | Both intervals are point estimate plus or minus a table value times a standard error, but the Z interval needs σ known and uses σ/√n, while the t interval uses s/√n and a t-value at n − 1 degrees of freedom, so the choice turns on whether σ is known, not on the sample size. |
| 5l–m Type I and Type II errors | 5g–i Hypothesis tests about μ | The significance level α is both the rejection cut-off for the p-value and the probability of a Type I error, while β, the Type II probability, is not set by the tester; a Type I error needs H0 true and rejected, a Type II error needs H0 false and kept. |
| 5n–o Power and the probability of a Type II error | 5l–m Type I and Type II errors | Both are about the two errors, but 5l–m names and describes them in context, while power is a calculation: the cut-off for x̄ comes from the value in H0 and β is then found at the true mean, so standardising with the wrong mean is the usual slip. |
| 5j Confidence intervals and two-tailed tests | 5g–i Hypothesis tests about μ | The interval method is a third way to run the same two-tailed test, but it pairs a (1 − α)100% interval only with a two-tailed test at level α, so a 95% interval cannot settle a test at 0.01 and it does not replace a one-tailed test. |
| 6c Difference of two means with a pooled variance | 5k t-distribution and the confidence interval for μ with σ unknown | Both use a t table value and an estimated standard deviation, but the one-sample method uses s/√n with n − 1 degrees of freedom, while the two-sample method pools two variances, uses s_p√(1/n1 + 1/n2) and has n1 + n2 − 2 degrees of freedom. |
| 7d–h One-way ANOVA table and the F test | 6c Difference of two means with a pooled variance | Both pool the groups' variances under an equal-variance assumption, but the two-sample test compares two means with a t statistic on n1 + n2 − 2 degrees of freedom, while ANOVA compares three or more with F = MSTr/MSE on (k − 1, n − k) degrees of freedom and rejects in the upper tail only. |
| 8b–c Sample covariance and correlation | 3j–k Covariance, sums and the sample mean | Both are called covariance, but Chapter 4's Cov(X, Y) = E(XY) − E(X)E(Y) is a property of two random variables worked out from probabilities, while the Chapter 11 sample covariance is computed from n data pairs and divides by n − 1; and only the correlation, which divides by both standard deviations, has no units and can be read as strong or weak. |
| 8i Inference for the slope | 5g–i Hypothesis tests about μ | Both are t tests with the same reject rule, but the slope test uses $$t = \frac{b_1}{s_{b_1}}$$ with $$n - 2$$ degrees of freedom because two parameters were estimated, while the test about one mean uses $$\frac{\bar{x} - \mu_0}{s / \sqrt{n}}$$ with $$n - 1$$. |
