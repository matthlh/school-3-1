# STAT 251 — Lec 33 (Fri Dec 4) — Ch 11 and 2: simple linear regression and least squares

This page was prepared on 2026-12-04 from the deck `Lecture_34_Chapter_11_CanvasPost.pdf` (18 slides). Canvas numbers this class Lecture 34. The recording was not read, so the page is from the deck only. Slide 8 is a link to a GeoGebra applet, "Guess the Least Squares Regression Line", with no text. The [question bank](../02-questions.md) lists this lecture under "Lec 33".

## The linear model (slides 3 to 5)

- The **regression line** is the straight line that best describes the relationship between $$X$$ and $$Y$$.
- A linear model says

$$
Y = \beta_0 + \beta_1 X + \varepsilon
$$

- $$\varepsilon$$ is the **error term**, and it is assumed Normal with mean zero: $$\varepsilon \sim N(0, \sigma^2)$$.
- $$Y$$ and $$\varepsilon$$ are random.
- $$\beta_0$$, $$\beta_1$$ and $$\sigma^2$$ are parameters, fixed numbers we do not know.
- The line $$E(Y) = \beta_0 + \beta_1 X$$ is the **true regression line**, also called the population regression line.
- The model needs an error term because real data will almost never sit exactly on a line.
- From data we fit the line

$$
\hat{y} = b_0 + b_1 x
$$

- $$b_0$$ estimates the population intercept $$\beta_0$$.
- $$b_1$$ estimates the population slope $$\beta_1$$.
- The fitted line is found by the **least squares method**.

## Residuals (slide 6)

- For each data point $$(x_i, y_i)$$ the **residual** is the vertical distance from the point to the fitted line.

$$
e_i = y_i - \hat{y}_i
$$

- A point above the line has a positive residual.
- A point below the line has a negative residual.
- A point on the line has a residual of zero.
- Example: with the line $$\hat{y} = 3 + 2x$$ and the point $$(4, 13)$$, the line predicts $$\hat{y} = 11$$, so the residual is $$13 - 11 = 2$$ and the point is 2 above the line.

## Least squares (slides 7 to 10)

- The **least squares regression line** is the line that makes the **residual sum of squares** as small as possible.

$$
\sum_{i=1}^{n} e_i^2 = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

- Writing $$\hat{y}_i = b_0 + b_1 x_i$$ turns this into a function of the two unknowns.

$$
f(b_0, b_1) = \sum_{i=1}^{n} \left[y_i - (b_0 + b_1 x_i)\right]^2
$$

- Setting both partial derivatives to zero gives two equations, the normal equations.

$$
\begin{aligned}
n b_0 + b_1 \sum x_i &= \sum y_i \\
b_0 \sum x_i + b_1 \sum x_i^2 &= \sum x_i y_i
\end{aligned}
$$

- Solving them gives the least squares estimates below.

## The least squares estimates (slide 11)

- The slope estimate:

$$
\begin{aligned}
b_1 &= \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} \\
&= \frac{\sum x_i y_i - n\bar{x}\bar{y}}{\sum x_i^2 - n\bar{x}^2} \\
&= r \frac{s_y}{s_x}
\end{aligned}
$$

- Here $$r$$ is the sample correlation, and $$s_x$$ and $$s_y$$ are the sample standard deviations.
- The intercept estimate:

$$
b_0 = \bar{y} - b_1 \bar{x}
$$

- The regression line always passes through the point $$(\bar{x}, \bar{y})$$.
- Small example: $$n = 4$$, $$\bar{x} = 2$$, $$\bar{y} = 9$$, $$\sum (x_i - \bar{x})(y_i - \bar{y}) = 6$$ and $$\sum (x_i - \bar{x})^2 = 3$$.

$$
\begin{aligned}
b_1 &= \frac{6}{3} = 2 \\
b_0 &= 9 - 2 \times 2 = 5 \\
\hat{y} &= 5 + 2x
\end{aligned}
$$

## Reading the fitted line (slides 12 and 13)

- The **intercept** is the predicted $$y$$ when $$x = 0$$.
- It helps to plot the line.
- It may mean nothing in context when no observation had $$x$$ near 0.
- The **slope** is the change in the predicted $$y$$ for a 1-unit increase in $$x$$.
- At a given $$x$$, the line gives one predicted value, but individuals with that $$x$$ will not all have the same $$y$$.
- So the line connects the estimated means of $$y$$ at the different values of $$x$$.

## The coefficient of determination (slide 14)

- The **coefficient of determination** is $$r^2$$, the squared correlation.
- It is the proportion of the observed variation in $$y$$ that the simple linear regression model explains.
- The higher $$r^2$$ is, the better the line explains the variation in $$y$$.
- The deck's example: $$r = 0.9$$ gives $$r^2 = 0.81$$, so 81% of the variation in $$y$$ is explained by the linear relationship with $$x$$.

## Sums of squares and the estimate of sigma squared (slides 15 to 17)

- The **error sum of squares** (residual sum of squares) is how much variation in $$y$$ the model leaves unexplained.

$$
SSE = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

- The estimate of the error variance divides by $$n - 2$$, because two parameters were estimated.

$$
\hat{\sigma}^2 = s^2 = \frac{SSE}{n - 2}
$$

- The **total sum of squares** is the squared deviation of the $$y$$ values about their mean.

$$
SST = \sum_{i=1}^{n} (y_i - \bar{y})^2
$$

- The **regression sum of squares** is the part of the total variation the model explains.

$$
SSR = \sum_{i=1}^{n} (\hat{y}_i - \bar{y})^2
$$

- The three are linked, and $$r^2$$ can be written with them.

$$
\begin{aligned}
SST &= SSR + SSE \\
r^2 &= \frac{SSR}{SST} \\
r^2 &= 1 - \frac{SSE}{SST}
\end{aligned}
$$

## Next class

- Mon Dec 7: simple linear regression examples, with R (Canvas Lecture 35).
- Inference for the slope, the last learning outcome of Chapter 11, is still to come.
