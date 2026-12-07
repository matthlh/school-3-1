# STAT 251 — Lec 34 (Mon Dec 7) — Ch 11 and 2: r squared, the sums of squares, a full regression example and inference for the slope

This page was prepared on 2026-12-07 from two decks attached to the Canvas page for this class: `Lecture_35_Chapter_11_CanvasPost_AL.pdf` (23 slides, Canvas Lecture 35) and `Lecture_36_Chapter_11_CanvasPost_AL.pdf` (15 slides, Canvas Lecture 36, inference for the slope). Today is the last class of the term, so both decks are on this page. The recording was not read, so the page is from the decks only. The [question bank](../02-questions.md) lists this lecture under "Lec 34".

## Recap of least squares (slides 3 to 8)

- The **residual** for a point is $$e_i = y_i - \hat{y}_i$$, positive above the line and negative below it.
- The **least squares line** makes the residual sum of squares, $$\sum (y_i - \hat{y}_i)^2$$, as small as possible.
- The estimates are the same as in lecture 33.

$$
\begin{aligned}
b_1 &= \frac{\sum x_i y_i - n\bar{x}\bar{y}}{\sum x_i^2 - n\bar{x}^2} \\
&= r \frac{s_y}{s_x} \\
b_0 &= \bar{y} - b_1 \bar{x}
\end{aligned}
$$

- The line always passes through $$(\bar{x}, \bar{y})$$.

## Reading the line (slides 9 and 10)

- The **intercept** is the predicted $$y$$ when $$x = 0$$. It means nothing when no data have $$x$$ near 0.
- The **slope** is the change in predicted $$y$$ for a one-unit increase in $$x$$.
- The line gives one predicted value at each $$x$$, but real $$y$$ values at that $$x$$ still vary.
- So $$\hat{y}$$ is the estimated **mean** of $$y$$ at that $$x$$.

## r squared and the sums of squares (slides 11 to 14)

- The **coefficient of determination**, $$r^2$$, is the correlation squared.
- It is the share of the variation in $$y$$ that the linear model explains.
- Example: $$r = 0.9$$ gives $$r^2 = 0.81$$, so 81% of the variation in $$y$$ is explained by the linear relationship with $$x$$.
- The three sums of squares:

$$
\begin{aligned}
SST &= \sum (y_i - \bar{y})^2 \\
SSR &= \sum (\hat{y}_i - \bar{y})^2 \\
SSE &= \sum (y_i - \hat{y}_i)^2
\end{aligned}
$$

- $$SST$$ is the total variation of $$y$$ around its mean.
- $$SSR$$ is the part the line explains.
- $$SSE$$ is the part left unexplained.
- They add up: $$SST = SSR + SSE$$.

$$
\begin{aligned}
r^2 &= \frac{SSR}{SST} \\
&= 1 - \frac{SSE}{SST}
\end{aligned}
$$

- The estimate of the error variance $$\sigma^2$$ divides by $$n - 2$$, because two parameters were estimated.

$$
s^2 = \frac{SSE}{n - 2}
$$

## Inference for the slope (Lecture 36 deck, slides 4 to 7)

- If $$x$$ and $$y$$ have no linear relationship, the true line is flat, so its slope is zero.
- To test for a useful linear relationship:

$$
\begin{aligned}
H_0 &: \beta_1 = 0 \\
H_1 &: \beta_1 \neq 0
\end{aligned}
$$

- The test statistic has a t distribution with $$n - 2$$ degrees of freedom.

$$
t = \frac{b_1 - \beta_1}{s_{b_1}}
$$

- $$s_{b_1}$$ is the **standard error of the slope**:

$$
s_{b_1} = \frac{s}{s_x \sqrt{n - 1}}
$$

- Here $$s = \sqrt{\frac{SSE}{n - 2}}$$ and $$s_x$$ is the sample standard deviation of $$x$$.
- Under $$H_0$$ the statistic is $$t_{obs} = \frac{b_1}{s_{b_1}}$$.
- Reject $$H_0$$ when $$|t_{obs}| \ge t_{\alpha/2,\, n-2}$$. The p-value approach works too.
- A $$(1 - \alpha)100\%$$ confidence interval for the slope:

$$
b_1 \pm t_{\alpha/2,\, n-2} \times s_{b_1}
$$

## The highway runoff example (Lecture 35 slides 15 to 22, Lecture 36 slides 8 to 12)

- Data: rainfall volume $$x$$ and runoff volume $$y$$, in cubic metres, at 15 sites in BC.
- Summaries: $$\sum x = 798$$, $$\sum y = 643$$, $$\sum x^2 = 63040$$, $$\sum y^2 = 41999$$, $$\sum xy = 51232$$.
- (a) The scatter plot shows a strong positive linear pattern, so a simple linear model fits, and $$r$$ should be above 0.9.
- (b) The correlation:

$$
\begin{aligned}
s_x &= 38.35 \\
s_y &= 32.11 \\
\operatorname{cov}(x, y) &= 1216.03 \\
r &= \frac{1216.03}{38.35 \times 32.11} \\
&= 0.987
\end{aligned}
$$

- (c) The line:

$$
\begin{aligned}
b_1 &= 0.987 \times \frac{32.11}{38.35} \\
&= 0.826 \\
b_0 &= \frac{643}{15} - 0.826 \times \frac{798}{15} \\
&= -1.077
\end{aligned}
$$

- (d) Each extra cubic metre of rainfall raises the predicted runoff by 0.826 cubic metres.
- (e) At $$x = 50$$ the predicted mean runoff is $$-1.077 + 0.826 \times 50 = 40.22$$.
- (f) Residuals: at $$x = 112$$, $$y = 99$$, the line predicts 91.435, so $$e = 7.565$$; at $$x = 127$$, $$y = 100$$, it predicts 103.825, so $$e = -3.825$$.
- (g) $$r^2 = 0.987^2 = 0.974$$, so 97.4% of the variation in runoff is explained by the line.
- (h) With $$SST = 14436$$ and $$SSR = 14079$$, $$SSE = 357$$:

$$
\begin{aligned}
s^2 &= \frac{357}{13} \\
&= 27.46 \\
s &= 5.24
\end{aligned}
$$

- (i) The test of $$H_0: \beta_1 = 0$$ at $$\alpha = 0.05$$:

$$
\begin{aligned}
s_{b_1} &= \frac{5.24}{38.35 \sqrt{14}} \\
&= 0.0372 \\
t_{obs} &= \frac{0.826}{0.0372} \\
&= 22.2
\end{aligned}
$$

- The critical value is $$t_{0.025,\, 13} = 2.160$$. Since 22.2 is far above it, reject $$H_0$$: there is strong evidence of a useful linear relationship.
- (j) The 95% interval for the slope is $$0.826 \pm 2.160 \times 0.0372 = 0.826 \pm 0.080$$, which is $$(0.746, 0.906)$$.
- The interval does not contain 0, which agrees with rejecting $$H_0$$ in (i).

## Clarifications

- Lecture 36 slide 10 says "where $$s = 5.34$$" but uses 5.24 in the calculation. Part (h) gives 5.24, so 5.34 is a typo.
- The last slide of Lecture 36 asks everyone to complete the course evaluation, which is worth the 1% class bonus if 75% of the class fills it in.
