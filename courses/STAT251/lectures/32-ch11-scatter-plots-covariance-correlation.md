# STAT 251 — Lec 32 (Wed Dec 2) — Ch 11 and 2: scatter plots, covariance and correlation

This page was prepared on 2026-12-02 from the deck `Lecture_33_Chapter_11_CanvasPost.pdf` (22 slides). Canvas numbers this class Lecture 33. The Dec 2 recording is not linked on Canvas yet, so the page is from the deck only. Slides 6 to 8 and 13 to 15 are pictures of scatter plots with no text. The Nov 30 recording shows the ANOVA activity was skipped in class ("the next example is more similar to the activity"), so this lecture starts Chapter 11. The [question bank](../02-questions.md) lists this lecture under "Lec 32".

## What Chapter 11 covers (slide 2)

- Scatter plots.
- Covariance and correlation.
- Simple linear regression and its least squares estimates.
- Interpreting the parameters of a fitted line.
- Inference for the slope: a confidence interval and a hypothesis test.
- This lecture covers the first two. The next class starts regression.

## Two kinds of variable (slide 3)

- The **explanatory variable**, also called the predictor or independent variable, is written $$x$$. Its value is fixed by the experimenter.
- The **response variable**, also called the dependent variable, is random for a fixed $$x$$. The random variable is $$Y$$ and its observed values are $$y$$.
- The deck's examples:
  - Blood alcohol level is the response and the number of beers drunk is explanatory.
  - The grade on a test is the response and the amount of study time is explanatory.
- The data are $$n$$ pairs, $$(x_1, y_1), (x_2, y_2), \ldots, (x_n, y_n)$$, where $$y_i$$ is the value observed with $$x_i$$.

## Scatter plots (slides 4 to 9)

- A **scatter plot** shows the relationship between two quantitative variables, one on the horizontal axis and the other on the vertical axis.
- The explanatory variable goes on the horizontal axis and the response on the vertical axis.
- Describe the overall pattern by four things:
  1. Direction: positive, negative or none.
  2. Form: linear, curved or no clear form.
  3. Strength: strong, weak or no relationship.
  4. Outliers: any points far from the pattern.
- **Positively associated** means high values of $$x$$ tend to occur with high values of $$y$$, and low with low.
- **Negatively associated** means high values of one variable tend to occur with low values of the other.
- Slide 9 asks what association to expect, if it is linear:
  - The age of a car and the mileage on its odometer: positive, since older cars have usually been driven further.
  - The age of a car and its resale value: negative, since older cars sell for less.

## Covariance (slides 10 and 11)

- Covariance and correlation measure how strongly two variables are linearly associated.
- **Covariance** measures how changes in one variable go with changes in the other.
- The sample covariance, in three equivalent forms:

$$
\begin{aligned}
\operatorname{cov}(x, y) &= \frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) \\
&= \frac{1}{n - 1} \left[ \sum x_i y_i - \frac{\sum x_i \sum y_i}{n} \right] \\
&= \frac{1}{n - 1} \left[ \sum x_i y_i - n \bar{x} \bar{y} \right]
\end{aligned}
$$

- Each term $$(x_i - \bar{x})(y_i - \bar{y})$$ is positive when the point is above both means or below both, and negative when it is above one and below the other. That is why the sign gives the direction.
- If $$x$$ and $$y$$ are positively associated, the covariance is large and positive.
- If they are negatively associated, it is large and negative.
- If they are neither, it is small.
- The last form is the quickest when a question gives $$\sum x_i y_i$$ and the two means.

## The correlation coefficient (slides 12 to 15)

- The **correlation coefficient** $$r$$ measures the strength and direction of the linear association between $$x$$ and $$y$$.
- It is the average product of the standardized values, which is the covariance divided by both standard deviations:

$$
\begin{aligned}
r &= \frac{1}{n - 1} \sum_{i=1}^{n} \left( \frac{x_i - \bar{x}}{s_x} \right) \left( \frac{y_i - \bar{y}}{s_y} \right) \\
&= \frac{\operatorname{cov}(x, y)}{s_x s_y}
\end{aligned}
$$

- Here $$s_x$$ and $$s_y$$ are the ordinary sample standard deviations:

$$
\begin{aligned}
s_x &= \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}} \\
s_y &= \sqrt{\frac{\sum (y_i - \bar{y})^2}{n - 1}}
\end{aligned}
$$

- A positive $$r$$ means a positive association, a negative $$r$$ a negative one, and $$r$$ close to 0 a weak linear association.
- Slides 13 to 15 are pictures of positive, negative and no correlation.

## Properties and cautions (slides 16 and 17)

- $$r$$ always lies between $$-1$$ and $$+1$$.
- Its sign gives the direction: minus for a negative linear association, plus for a positive one.
- $$r$$ has no units, so it does not change when the units of $$x$$, $$y$$ or both change (centimetres to metres, say). The covariance does change, because its units are the units of $$x$$ times the units of $$y$$.
- $$r$$ is the same whichever variable is treated as the response.
- Both variables must be quantitative.
- $$r$$ does not describe curved relationships, however strong they are. A strong U shape can give $$r$$ near 0.
- $$r$$ is not resistant: a few outlying points can change it a lot.
- $$r$$ is not a complete summary of two-variable data. Show the scatter plot too.

## Correlation is not causation (slides 18 to 21)

- Slides 18 and 19 are a clicker example. For every fire in greater Vancouver over two years, $$x$$ is the number of firefighters at the fire and $$y$$ is the cost of the damage. The scatter plot shows a positive linear association.
- Does sending more firefighters make the damage worse? No.
- A third variable is a common cause of both: the **intensity of the fire**. A bigger fire brings more firefighters and does more damage. The other choice offered, the distance from the fire station, does not drive both.
- A **lurking variable** is a variable, usually not observed, that influences the association between the variables of interest.
- **Correlation** means there is a relationship or pattern between the values of two quantitative variables. **Causation** means one event makes another happen.
- Slide 21's clicker question asks where causation can be determined from. The answer is (B), an appropriately designed experiment, not an observational study. In an experiment the experimenter sets $$x$$ and randomizes, so a lurking variable cannot be what drives both.

## Next class

- Correlation and simple linear regression. The Lecture 34 decks, including "Guess the least squares regression line", are already posted.

## Clarifications

- **Why $$n - 1$$ in the covariance.** It divides by $$n - 1$$ for the same reason the sample variance does. In fact $$\operatorname{cov}(x, x) = s_x^2$$.
- **Sample covariance and the Chapter 4 covariance.** Chapter 4's $$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y)$$ is a property of two random variables and uses probabilities. This lecture's covariance is computed from $$n$$ data pairs and divides by $$n - 1$$. The ideas match, but they are not the same formula.
- **The size of a covariance says little on its own.** Because it carries the units of both variables, a covariance of 500 can be a weak association and one of 0.5 a strong one. Use $$r$$ to judge strength.
