# STAT 251 — Final review (Mon Dec 14, 15:30)

- The final is on Mon Dec 14, from 15:30 to 18:00, in OSB1 A.
- It covers chapters 1 to 8, 10 and 11, which is the whole course.
- The questions are multiple choice, short answer and short calculations.
- You bring one handwritten formula sheet (both sides), a simple calculator and your UBC ID.
- The z, t and F tables are handed out.
- There is no R coding. A question can show R output and ask what it means.
- Work that is shown earns part marks, even when the final number is wrong.

## How to use this page

- There is one section per chapter.
- Every method has the same five parts: when to use it, the steps, one small example, the formula, and the one trap.
- If the steps do not make sense, read the example first.
- The last section, [Which method?](09-final-review.md#which-method), is for telling apart methods that look alike.
- The [cheat sheet](06-cheat-sheet.md) has the chapter 1 to 6 recipes in a tighter form, for copying onto your formula sheet.
- The [question bank](02-questions.md) has practice questions for every method here.

### Words used all through the exam

| Word | Plain meaning |
|---|---|
| Population | Everyone or everything the question is about. |
| Sample | The part of the population that was actually measured. |
| Parameter | A fixed number that describes the population, such as its mean $$\mu$$. It is usually unknown. |
| Statistic | A number worked out from the sample, such as the sample mean $$\bar{x}$$. It changes from sample to sample. |
| Random variable | A number whose value depends on chance, such as the number of heads in 10 tosses. |
| Distribution | The values a random variable can take, and how likely each one is. |
| Mean (expected value) | The long-run average value. |
| Variance | The average squared distance from the mean. It measures spread. |
| Standard deviation | The square root of the variance. It is in the same units as the data. |
| Independent | Knowing one result does not change the chance of the other. |

## How to write an answer

Written answers are marked for the method, not only for the number.

1. Say what the random variable is, in words. Example: "Let $$X$$ be the number of defective parts in the box."
2. Name its distribution with its numbers. Example: "$$X$$ is Binomial with $$n = 20$$ and $$p = 0.1$$."
3. Write the formula first. Then put the numbers in.
4. Write the check for any approximation. Example: "$$np = 6$$, which is at least 5."
5. Write the reason beside the step. Write "by independence" beside a product of probabilities. Write "continuity correction" beside a 0.5. Write "by CLT" when you use the Central Limit Theorem.
6. Finish with one sentence that answers the question in its own words.

A multiple-choice question needs none of this.

## Chapter 1 · Describing data

### Types of data

**When to use it.** The question asks what type a variable is.

| Type | What it means | Example |
|---|---|---|
| Categorical, nominal | Labels with no order. | Blood type. |
| Categorical, ordinal | Labels with an order. | Small, medium, large. |
| Numerical, discrete | Counts. | Number of siblings. |
| Numerical, continuous | Measurements on a scale. | Height. |

- **Descriptive statistics** summarise the data you have.
- **Inferential statistics** use a sample to say something about the whole population.

**Trap.** A number used as a name is categorical. A jersey number is a label, not an amount.

### Mean, median, quartiles and outliers

**When to use it.** The question gives a list of numbers. It asks for the centre, the quartiles, the IQR, the outliers or a box plot.

**Steps.**

1. Sort the numbers from smallest to largest. Every rule below goes by position in the sorted list.
2. Mean: add the numbers and divide by how many there are, $$n$$.
3. Median: take the middle value. With an even $$n$$, average the two middle values.
4. Quartile: work out $$np + 0.5$$, with $$p = 0.25$$ for $$Q_1$$ and $$p = 0.75$$ for $$Q_3$$. If the result is a whole number $$m$$, the quartile is the $$m$$th value. If not, average the two values on either side of that position.
5. IQR: subtract, $$Q_3 - Q_1$$. It is the width of the middle half of the data.
6. Fences: go $$1.5 \times \text{IQR}$$ below $$Q_1$$ and above $$Q_3$$. A value outside the fences is an **outlier**, which means it is unusually far from the rest.

**Example.** The data are 2, 4, 5, 7, 8, 9, 11, 30, so $$n = 8$$.

- Mean: the sum is 76, and $$\frac{76}{8} = 9.5$$.
- Median: the 4th and 5th values are 7 and 8, so the median is 7.5.
- $$Q_1$$: $$8 \times 0.25 + 0.5 = 2.5$$, which is between positions 2 and 3. Those values are 4 and 5, so $$Q_1 = 4.5$$.
- $$Q_3$$: $$8 \times 0.75 + 0.5 = 6.5$$, which is between positions 6 and 7. Those values are 9 and 11, so $$Q_3 = 10$$.
- IQR: $$10 - 4.5 = 5.5$$.
- Fences: $$4.5 - 8.25 = -3.75$$ and $$10 + 8.25 = 18.25$$.
- The value 30 is above 18.25, so it is an outlier.

**Formula.**

$$
\begin{aligned}
\bar{x} &= \frac{1}{n}\sum x_i \\
\text{IQR} &= Q_3 - Q_1 \\
\text{lower fence} &= Q_1 - 1.5\,\text{IQR} \\
\text{upper fence} &= Q_3 + 1.5\,\text{IQR}
\end{aligned}
$$

**Trap.** On a box plot, a whisker stops at the last data value inside the fence. Here the upper whisker stops at 11, not at 18.25.

### Variance and standard deviation

**When to use it.** The question asks how spread out the data are.

**Steps.**

1. Find the mean.
2. Subtract the mean from each value. This gives each value's distance from the centre.
3. Square each distance. Squaring stops the negative and positive distances from cancelling.
4. Add the squares and divide by $$n - 1$$. This is the variance, $$s^2$$.
5. Take the square root. This is the standard deviation, $$s$$, in the data's own units.

**Example.** The data are 2, 4 and 9, so $$n = 3$$ and the mean is 5.

- The distances from 5 are $$-3$$, $$-1$$ and $$4$$.
- Their squares are 9, 1 and 16, which add to 26.
- Variance: $$s^2 = \frac{26}{2} = 13$$.
- Standard deviation: $$s = \sqrt{13} = 3.61$$.

**Formula.**

$$
\begin{aligned}
s^2 &= \frac{1}{n - 1}\sum (x_i - \bar{x})^2 \\
s &= \sqrt{s^2}
\end{aligned}
$$

**Trap.** Divide by $$n - 1$$, not by $$n$$.

### Shape, and which summary to report

**When to use it.** The question shows a histogram or a box plot and asks about its shape. Or it asks which summary fits the data.

- **Symmetric** means the left and right sides look alike. The mean and the median are close.
- **Right skewed** means a long tail on the right. The tail pulls the mean above the median.
- **Left skewed** means a long tail on the left. The mean is below the median.

| The data are | Report | Why |
|---|---|---|
| Symmetric, no outliers | Mean and standard deviation | They use every value. |
| Skewed, or with outliers | Median and IQR | One extreme value barely moves them. |

**Example.** In the data 2, 4, 5, 7, 8, 9, 11, 30 the mean is 9.5 and the median is 7.5. The 30 pulls the mean up, so the data are right skewed. Report the median and the IQR.

**Trap.** An outlier changes the mean, the variance and the standard deviation a lot. It hardly changes the median, the quartiles or the IQR.

### Changing units

**When to use it.** Every value is changed by the same rule, $$y = a + bx$$. Celsius to Fahrenheit is one such rule.

**Steps.**

1. Put the old mean through the rule to get the new mean. The median works the same way.
2. Multiply the old standard deviation by the size of $$b$$. Adding $$a$$ moves every value by the same amount, so it does not change the spread.
3. Multiply the old variance by $$b^2$$.

**Example.** Temperatures have mean 20 and standard deviation 5 in Celsius. The rule is $$y = 32 + 1.8x$$.

- New mean: $$32 + 1.8 \times 20 = 68$$.
- New standard deviation: $$1.8 \times 5 = 9$$.
- New variance: $$1.8^2 \times 25 = 81$$.

**Formula.**

$$
\begin{aligned}
\bar{y} &= a + b\bar{x} \\
s_y &= |b|\,s_x \\
s_y^2 &= b^2 s_x^2
\end{aligned}
$$

**Trap.** Do not add $$a$$ to the standard deviation.

## Chapter 3 · Probability

### Or, and, neither

**When to use it.** The question gives percentages for two groups that overlap. It asks for "either", "at least one", "both" or "neither".

- $$A \cup B$$, the **union**, means A or B or both.
- $$A \cap B$$, the **intersection**, means both A and B.
- $$A^c$$, the **complement**, means A does not happen.
- **Disjoint** events cannot happen together. Another name is mutually exclusive.

**Steps.**

1. Add the two probabilities.
2. Subtract the probability of both. The people in both groups were counted twice in step 1.
3. For "neither", subtract the answer from 1.

**Example.** 60% of students own a bike, 30% own a car and 10% own both.

- Bike or car: $$0.60 + 0.30 - 0.10 = 0.80$$.
- Neither: $$1 - 0.80 = 0.20$$.

**Formula.**

$$
\begin{aligned}
P(A \cup B) &= P(A) + P(B) \\
&\quad - P(A \cap B) \\
P(A^c) &= 1 - P(A)
\end{aligned}
$$

**Trap.** Skip the subtraction only when the events are disjoint.

### Given that, and independence

**When to use it.** The question says "given that", "if we know that" or "among those who". Or it asks whether two events are independent.

- $$P(A \mid B)$$ is the **conditional probability** of A given B. It is the chance of A when you only look at the cases where B happened.
- Two events are **independent** when knowing one does not change the chance of the other.

**Steps.**

1. Find the "given" group. It becomes the new total.
2. Find the part of that group where the other event also happens.
3. Divide the part by the new total.
4. To test independence, compare $$P(A \mid B)$$ with $$P(A)$$. If they are equal, the events are independent.

**Example.** In a class of 100, 40 take statistics. Of those 40, 10 also play in the band. In the whole class, 25 play in the band.

- $$P(\text{band} \mid \text{stats}) = \frac{10}{40} = 0.25$$.
- $$P(\text{band}) = \frac{25}{100} = 0.25$$.
- The two are equal, so band and statistics are independent.

**Formula.**

$$
\begin{aligned}
P(A \mid B) &= \frac{P(A \cap B)}{P(B)} \\
P(A \cap B) &= P(A \mid B)\,P(B)
\end{aligned}
$$

For independent events only:

$$
P(A \cap B) = P(A)\,P(B)
$$

**Trap.** $$P(A \mid B)$$ is not $$P(B \mid A)$$. The given event decides the bottom of the fraction.

- Disjoint is not the same as independent. If two disjoint events each have some chance, they are never independent, because one happening rules the other out.

### Two stages: total probability and Bayes

**When to use it.** Something happens in two stages. The question tells you the result of the second stage and asks about the first. Cue words: "came from which machine", "tested positive", "given that it is defective".

**Steps.**

1. Draw a tree. The first branches are the sources. The second branches are the results from each source.
2. Multiply along each branch. This gives the chance of that source and that result together.
3. Add the branches that end in the result you saw. This is the total chance of that result. The rule is called the **law of total probability**.
4. Divide the branch you want by that total. This is **Bayes' theorem**.

**Example.** Machine 1 makes 60% of the parts, and 2% of its parts are defective. Machine 2 makes 40%, and 5% of its parts are defective. A part is defective. What is the chance it came from Machine 2?

- Machine 1 and defective: $$0.60 \times 0.02 = 0.012$$.
- Machine 2 and defective: $$0.40 \times 0.05 = 0.020$$.
- Defective in total: $$0.012 + 0.020 = 0.032$$.
- From Machine 2, given defective: $$\frac{0.020}{0.032} = 0.625$$.

**Formula.** With $$D$$ for defective and $$M_1$$, $$M_2$$ for the machines:

$$
\begin{aligned}
P(D) &= P(D \mid M_1)P(M_1) \\
&\quad + P(D \mid M_2)P(M_2) \\
P(M_2 \mid D) &= \frac{P(D \mid M_2)P(M_2)}{P(D)}
\end{aligned}
$$

**Trap.** The bottom of the fraction is every defective part, not every part.

### Reliability: series and parallel

**When to use it.** The question has components that each work or fail, joined in a line or side by side.

- **Series** means in a line. The system works only if every part works.
- **Parallel** means side by side. The system works if at least one part works.

**Steps.**

1. Check that the parts are independent. The question must say so.
2. Series block: multiply the chances of working.
3. Parallel block: multiply the chances of failing, then subtract from 1. The block fails only if every part fails.
4. Replace each block by its one number. Repeat until one number is left.

**Example.** Parts A and B are in parallel, and each works with probability 0.9. That block is in series with part C, which works with probability 0.8.

- Parallel block: $$1 - (0.1 \times 0.1) = 0.99$$.
- Whole system: $$0.99 \times 0.8 = 0.792$$.

**Formula.** With $$R_i$$ for the chance that part $$i$$ works:

$$
\begin{aligned}
R_{\text{series}} &= R_1 R_2 \cdots R_n \\
R_{\text{parallel}} &= 1 - (1 - R_1)\cdots(1 - R_n)
\end{aligned}
$$

**Trap.** Write "by independence" beside each product. The product rule is only true for independent parts.

## Chapter 4 · Random variables

- A **discrete** random variable takes separate values, usually counts.
- A **continuous** random variable takes any value in an interval, such as a time or a length.

### Discrete random variable from a table

**When to use it.** The question gives a table of values and their probabilities.

- The **pmf** is the table itself: the probability of each value.
- The **cdf**, written $$F(x)$$, is the running total: the probability of $$x$$ or less.

**Steps.**

1. Check that the probabilities add to 1. If one is missing, this gives it.
2. Mean: multiply each value by its probability and add.
3. Do the same with each value squared. This gives $$E(X^2)$$.
4. Variance: subtract the mean squared from $$E(X^2)$$.

**Example.** $$X$$ is the number of repairs a machine needs in a week.

| $$x$$ | 0 | 1 | 2 |
|---|---|---|---|
| $$P(X = x)$$ | 0.5 | 0.3 | 0.2 |

- Mean: $$0(0.5) + 1(0.3) + 2(0.2) = 0.7$$.
- $$E(X^2)$$: $$0(0.5) + 1(0.3) + 4(0.2) = 1.1$$.
- Variance: $$1.1 - 0.7^2 = 0.61$$.
- cdf at 1: $$F(1) = P(X \le 1) = 0.5 + 0.3 = 0.8$$.

**Formula.**

$$
\begin{aligned}
E(X) &= \sum x\,p(x) \\
E(X^2) &= \sum x^2\,p(x) \\
\operatorname{Var}(X) &= E(X^2) - [E(X)]^2
\end{aligned}
$$

**Trap.** "At least 1" includes 1. "More than 1" does not.

### Continuous random variable from a formula

**When to use it.** The question gives a formula $$f(x)$$ on an interval. It may ask for a constant, a probability, the median or the mean.

- The **pdf**, written $$f(x)$$, is a curve. Probability is the area under it.
- The **cdf**, written $$F(x)$$, is the area to the left of $$x$$.

**Steps.**

1. Find the constant: set the total area equal to 1.
2. Find the cdf: integrate the pdf from the start of the interval up to $$x$$.
3. Probability between two values: subtract the two cdf values.
4. Median: solve $$F(m) = 0.5$$. Half the area is to the left of the median.
5. Mean: integrate $$x\,f(x)$$ over the interval.

**Example.** $$f(x) = cx$$ for $$0 \le x \le 2$$.

- Constant: the total area is $$\int_0^2 cx\,dx = 2c$$. Setting $$2c = 1$$ gives $$c = 0.5$$.
- cdf: $$F(x) = \int_0^x 0.5t\,dt = \frac{x^2}{4}$$ for $$0 \le x \le 2$$. It is 0 below 0 and 1 above 2.
- Probability: $$P(X \le 1) = F(1) = 0.25$$.
- Median: $$\frac{m^2}{4} = 0.5$$ gives $$m = \sqrt{2} = 1.41$$.
- Mean: $$\int_0^2 x(0.5x)\,dx = \frac{4}{3} = 1.33$$.

**Formula.**

$$
\begin{aligned}
\int f(x)\,dx &= 1 \\
F(x) &= \int_{-\infty}^{x} f(t)\,dt \\
P(a < X < b) &= F(b) - F(a) \\
E(X) &= \int x\,f(x)\,dx \\
E(X^2) &= \int x^2 f(x)\,dx
\end{aligned}
$$

- The variance is $$E(X^2) - [E(X)]^2$$, the same as for a discrete variable.
- To go back from the cdf to the pdf, differentiate.

**Trap.** The height of the curve is not a probability. The chance of one exact value is 0, so $$<$$ and $$\le$$ give the same answer.

### Uniform and exponential

**When to use it.** These are the two continuous models with ready-made answers.

- **Uniform**: every value between $$a$$ and $$b$$ is equally likely. Cue words: "at a random time between", "equally likely anywhere".
- **Exponential**: the waiting time until something happens, or a lifetime. Cue words: "time until", "lifetime", "mean time between".

| | Uniform on $$[a, b]$$ | Exponential with rate $$\lambda$$ |
|---|---|---|
| Probability | Length of the piece, divided by $$b - a$$ | $$P(X > x) = e^{-\lambda x}$$ |
| Mean | $$\frac{a + b}{2}$$ | $$\frac{1}{\lambda}$$ |
| Variance | $$\frac{(b - a)^2}{12}$$ | $$\frac{1}{\lambda^2}$$ |

**Example, uniform.** A bus comes at a random time in the next 10 minutes.

- Wait more than 7 minutes: $$\frac{10 - 7}{10} = 0.3$$.
- Mean wait: $$\frac{0 + 10}{2} = 5$$ minutes.

**Example, exponential.** A battery lasts 4 years on average.

- Rate: $$\lambda = \frac{1}{4} = 0.25$$ per year.
- Lasts more than 6 years: $$e^{-0.25 \times 6} = e^{-1.5} = 0.223$$.

**Trap.** A question usually gives the mean of an exponential. The rate is 1 divided by the mean.

### Mean and variance of a combination

**When to use it.** The question asks for the mean or the variance of a sum, a difference, a multiple or an average.

**Steps.**

1. Mean: put the means through the same rule. This always works.
2. Variance: square each multiplier, multiply by that variable's variance, and add. This needs independent variables. A minus sign still adds, because the multiplier is squared.
3. A constant that is added changes the mean and not the variance.
4. For the standard deviation, find the variance first. Then take the square root.

**Example.** $$X$$ has mean 10 and variance 4. $$Y$$ has mean 6 and variance 9. They are independent. Let $$W = 2X - Y + 3$$.

- Mean: $$2(10) - 6 + 3 = 17$$.
- Variance: $$2^2(4) + (-1)^2(9) = 25$$.
- Standard deviation: $$\sqrt{25} = 5$$.

**Formula.** For independent $$X$$ and $$Y$$:

$$
\begin{aligned}
E(aX + bY + c) &= aE(X) + bE(Y) + c \\
\operatorname{Var}(aX + bY + c) &= a^2\operatorname{Var}(X) \\
&\quad + b^2\operatorname{Var}(Y)
\end{aligned}
$$

- If the variables are not independent, the variance has one more term, $$2ab\operatorname{Cov}(X, Y)$$.
- The **covariance** is $$\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y)$$. It is 0 for independent variables.

For a sample of $$n$$ independent values, each with mean $$\mu$$ and variance $$\sigma^2$$:

| | Mean | Variance |
|---|---|---|
| Total of the $$n$$ values | $$n\mu$$ | $$n\sigma^2$$ |
| Average of the $$n$$ values, $$\bar{X}$$ | $$\mu$$ | $$\frac{\sigma^2}{n}$$ |

**Trap.** Doubling one value gives $$\operatorname{Var}(2X) = 4\operatorname{Var}(X)$$. Adding two separate values gives $$\operatorname{Var}(X_1 + X_2) = 2\operatorname{Var}(X)$$.

### Largest or smallest of several

**When to use it.** The question asks about the longest or the shortest of several independent times. Cue words: "fails when the first part fails", "works until the last part fails", "the later of the two".

- A series system stops at its first failure, so its lifetime is the **minimum**.
- A parallel system stops at its last failure, so its lifetime is the **maximum**.

**Steps.**

1. For one part, find the chance that it lasts longer than $$t$$, and the chance that it does not.
2. Minimum longer than $$t$$: every part must last longer than $$t$$. Multiply those chances.
3. Maximum at most $$t$$: every part must have failed by $$t$$. Multiply those chances.
4. Use 1 minus the answer to change "longer than" into "at most", or back.

**Example.** Two independent parts each have an exponential lifetime with mean 5 years. For one part, $$P(X > 5) = e^{-5/5} = 0.368$$ and $$P(X \le 5) = 0.632$$.

- Series: $$P(\min > 5) = 0.368 \times 0.368 = 0.135$$.
- Parallel: $$P(\max \le 5) = 0.632 \times 0.632 = 0.400$$, so $$P(\max > 5) = 0.600$$.

**Formula.** With $$F_i$$ for the cdf of part $$i$$:

$$
\begin{aligned}
P(\max \le t) &= F_1(t)\cdots F_n(t) \\
P(\min > t) &= [1 - F_1(t)]\cdots[1 - F_n(t)]
\end{aligned}
$$

- To get the pdf of the maximum or the minimum, write its cdf and differentiate.
- The minimum of $$n$$ independent exponentials with rate $$\lambda$$ is exponential with rate $$n\lambda$$.

**Trap.** The minimum works with "longer than". The maximum works with "at most". Mixing them up gives the wrong product.

### A function of a random variable

**When to use it.** The question builds a new variable from an old one, such as $$Y = X^2$$, and asks for its cdf or pdf.

**Steps.**

1. Write the cdf of $$Y$$ as a probability: $$P(Y \le y)$$.
2. Replace $$Y$$ by its rule and solve for $$X$$. This turns it into a question about $$X$$.
3. Use the cdf of $$X$$ to write the answer.
4. Differentiate to get the pdf of $$Y$$. Say which values $$y$$ can take.

**Example.** $$X$$ is uniform on $$[0, 1]$$, so $$F_X(x) = x$$. Let $$Y = X^2$$.

$$
\begin{aligned}
F_Y(y) &= P(X^2 \le y) \\
&= P(X \le \sqrt{y}) \\
&= \sqrt{y} \\
f_Y(y) &= \frac{1}{2\sqrt{y}}
\end{aligned}
$$

- This holds for $$0 < y \le 1$$, because $$X^2$$ is between 0 and 1.
- If $$X$$ could be negative, $$X^2 \le y$$ would mean $$-\sqrt{y} \le X \le \sqrt{y}$$, with both roots.

**Trap.** Do not put $$\sqrt{y}$$ straight into the pdf of $$X$$. Go through the cdf, then differentiate.

## Chapter 5 · The Normal distribution

- The **Normal** distribution is the bell-shaped curve. Its mean $$\mu$$ is the centre and its standard deviation $$\sigma$$ is the spread.
- It is written $$X \sim N(\mu, \sigma^2)$$. The second number is the variance.
- The **standard Normal**, $$Z$$, has mean 0 and standard deviation 1.
- The z table is for $$Z$$ only. It gives the area to the left of a value.
- About 68% of values are within 1 standard deviation of the mean, 95% within 2 and 99.7% within 3.

### From a value to a probability

**When to use it.** The variable is Normal. The question asks for the chance of being below, above or between values.

**Steps.**

1. Subtract the mean and divide by the standard deviation. The result is the **z-score**: how many standard deviations the value is from the mean.
2. Look up $$z$$ in the table. The table gives the area to the left, which is $$P(Z < z)$$.
3. For "greater than", subtract the table value from 1.
4. For "between", subtract the smaller area from the larger.

**Example.** Exam scores are Normal with mean 50 and standard deviation 10.

- Below 62: $$z = \frac{62 - 50}{10} = 1.20$$, and the table gives 0.8849.
- Above 62: $$1 - 0.8849 = 0.1151$$.
- Between 45 and 62: for 45, $$z = -0.50$$ and the table gives 0.3085. The answer is $$0.8849 - 0.3085 = 0.5764$$.

**Formula.**

$$
z = \frac{x - \mu}{\sigma}
$$

**Trap.** In $$N(50, 100)$$ the 100 is the variance. Take its square root before dividing.

### From a probability to a value

**When to use it.** The question gives a percentage and asks for the value. Cue words: "top 10%", "90th percentile", "what score is needed".

**Steps.**

1. Turn the percentage into an area to the left. The top 10% means 0.90 to the left.
2. Find the closest area in the body of the table and read off $$z$$.
3. Multiply $$z$$ by the standard deviation and add the mean. This undoes the z-score.

**Example.** Scores are Normal with mean 50 and standard deviation 10. What score puts you in the top 10%?

- Area to the left: 0.90.
- The closest table entry is 0.8997, at $$z = 1.28$$.
- Score: $$50 + 1.28 \times 10 = 62.8$$.

**Formula.**

$$
x = \mu + z\sigma
$$

| Area to the left | 0.90 | 0.95 | 0.975 | 0.99 | 0.995 |
|---|---|---|---|---|---|
| $$z$$ | 1.28 | 1.645 | 1.96 | 2.326 | 2.575 |

**Trap.** Look for the area in the body of the table. The numbers on the edges are the $$z$$ values.

### Sums, differences and averages of Normals

**When to use it.** The question combines independent Normal variables into a total, a difference or an average. Cue words: "total weight of 4 boxes", "A is larger than B", "the mean of 25 measurements".

**Steps.**

1. Write the combination as one new variable, such as $$D = A - B$$ or $$\bar{X}$$.
2. Find its mean and variance with the rules from Chapter 4.
3. The new variable is also Normal. Use the z-score as before, with the new mean and the new standard deviation.

**Example 1, a difference.** $$A$$ is Normal with mean 30 and standard deviation 3. $$B$$ is Normal with mean 25 and standard deviation 4. They are independent. What is $$P(A > B)$$?

- Let $$D = A - B$$. Then $$A > B$$ is the same as $$D > 0$$.
- Mean of $$D$$: $$30 - 25 = 5$$.
- Variance of $$D$$: $$3^2 + 4^2 = 25$$, so the standard deviation is 5.
- $$z = \frac{0 - 5}{5} = -1.00$$, and $$P(Z > -1.00) = 0.8413$$.

**Example 2, an average.** Scores are Normal with mean 50 and standard deviation 10. Take 25 scores at random. What is the chance that their average is above 53?

- $$\bar{X}$$ has mean 50 and standard deviation $$\frac{10}{\sqrt{25}} = 2$$.
- $$z = \frac{53 - 50}{2} = 1.50$$, and $$P(Z > 1.50) = 0.0668$$.

**Formula.**

$$
\begin{aligned}
\bar{X} &\sim N\left(\mu, \frac{\sigma^2}{n}\right) \\
z &= \frac{\bar{x} - \mu}{\sigma / \sqrt{n}}
\end{aligned}
$$

**Trap.** Divide by $$\sqrt{n}$$ only when the question is about an average. For one single value, divide by $$\sigma$$ alone.

## Chapter 6 · Counting models

Each model here answers a different kind of counting question. The [Which method?](09-final-review.md#which-method) tables compare them side by side.

### Binomial

**When to use it.** There is a fixed number of tries. Each try is a success or a failure. You count the successes. Cue words: "out of 10", "how many of the 20".

Check three things first.

- The number of tries, $$n$$, is fixed in advance.
- The tries are independent.
- The chance of success, $$p$$, is the same on every try.

**Steps.**

1. Name $$n$$ and $$p$$.
2. Turn the words into a list of counts. "At most 2" is the counts 0, 1 and 2.
3. Use the formula for each count and add. When the list is long, do the opposite list and subtract from 1.

**Example.** A quiz has 10 questions with 4 choices each, and you guess every one. So $$n = 10$$ and $$p = 0.25$$.

- Exactly 2 right: $$\binom{10}{2}(0.25)^2(0.75)^8 = 0.2816$$.
- At least 1 right: $$1 - 0.75^{10} = 0.9437$$. This is 1 minus the chance of none right.
- Mean number right: $$10 \times 0.25 = 2.5$$.
- Variance: $$10 \times 0.25 \times 0.75 = 1.875$$.

**Formula.**

$$
\begin{aligned}
P(X = x) &= \binom{n}{x}p^x(1 - p)^{n - x} \\
E(X) &= np \\
\operatorname{Var}(X) &= np(1 - p)
\end{aligned}
$$

| Words | Meaning | How to compute |
|---|---|---|
| At most 3 | $$X \le 3$$ | Add the counts 0 to 3. |
| Fewer than 3 | $$X \le 2$$ | Add the counts 0 to 2. |
| At least 3 | $$X \ge 3$$ | $$1 - P(X \le 2)$$ |
| More than 3 | $$X \ge 4$$ | $$1 - P(X \le 3)$$ |

- A **Bernoulli** trial is one single try. Its mean is $$p$$ and its variance is $$p(1 - p)$$.
- Sampling without putting items back still counts as Binomial when the sample is at most 10% of the population.

**Trap.** If the chance of success changes from try to try, the count is not Binomial.

### Geometric

**When to use it.** You repeat independent tries until the first success. You count the tries. Cue words: "until the first", "how many attempts before", "return period".

**Steps.**

1. Name $$p$$, the chance of success on one try.
2. First success on try $$x$$: the first $$x - 1$$ tries fail, then one succeeds. Multiply those chances.
3. More than $$x$$ tries needed: the first $$x$$ tries all fail.

**Example.** Each attempt succeeds with probability 0.2.

- First success on the 3rd attempt: $$0.8 \times 0.8 \times 0.2 = 0.128$$.
- More than 3 attempts needed: $$0.8^3 = 0.512$$.
- Mean number of attempts: $$\frac{1}{0.2} = 5$$.

**Formula.**

$$
\begin{aligned}
P(X = x) &= (1 - p)^{x - 1}p \\
P(X > x) &= (1 - p)^x \\
E(X) &= \frac{1}{p} \\
\operatorname{Var}(X) &= \frac{1 - p}{p^2}
\end{aligned}
$$

- The mean $$\frac{1}{p}$$ is called the **return period**. A flood with a 1% chance each year has a return period of 100 years.

**Trap.** The count includes the successful try. So the smallest value is 1, not 0.

### Poisson

**When to use it.** Events happen at random at a steady rate. You count how many happen in a stretch of time or space. There is no fixed number of tries. Cue words: "3 calls per hour", "on average 2 flaws per metre".

**Steps.**

1. Find the mean count for the stretch in the question. Multiply the rate by the length of the stretch, in the same units.
2. Use the formula with that mean.

**Example.** Calls arrive at 3 per hour.

- In 2 hours the mean count is $$3 \times 2 = 6$$.
- Exactly 4 calls in 2 hours: $$\frac{6^4 e^{-6}}{4!} = 0.1339$$.
- In 20 minutes the mean count is $$3 \times \frac{1}{3} = 1$$.
- No calls in 20 minutes: $$e^{-1} = 0.368$$.

**Formula.** With rate $$\lambda$$ and a stretch of length $$t$$, the mean count is $$\lambda t$$.

$$
\begin{aligned}
P(X = x) &= \frac{(\lambda t)^x e^{-\lambda t}}{x!} \\
E(X) &= \lambda t \\
\operatorname{Var}(X) &= \lambda t
\end{aligned}
$$

**Trap.** Match the units first. A rate per hour with a stretch in minutes gives the wrong mean.

### Waiting time between events

**When to use it.** Events follow a Poisson process, and the question asks about the time until the next one. Cue words: "time until the next", "how long before", "wait more than".

- A **Poisson process** is events arriving at random at a steady rate. Separate stretches of time do not affect each other.
- The wait is exponential with the same rate $$\lambda$$ as the count.

**Steps.**

1. Put the time into the rate's units.
2. Waiting longer than $$t$$ means no events in time $$t$$. That chance is $$e^{-\lambda t}$$.
3. Waiting at most $$t$$ is 1 minus that.

**Example.** Calls arrive at 3 per hour.

- Mean wait: $$\frac{1}{3}$$ hour, which is 20 minutes.
- Wait more than 30 minutes: $$e^{-3 \times 0.5} = e^{-1.5} = 0.223$$.
- Wait at most 30 minutes: $$1 - 0.223 = 0.777$$.

**Formula.**

$$
\begin{aligned}
P(T > t) &= e^{-\lambda t} \\
P(T \le t) &= 1 - e^{-\lambda t} \\
E(T) &= \frac{1}{\lambda}
\end{aligned}
$$

- Waiting longer than $$t$$ for the 2nd event means at most 1 event in time $$t$$. Add the Poisson chances of 0 and 1.

**Trap.** The count has mean $$\lambda$$ per unit of time. The wait has mean $$\frac{1}{\lambda}$$. Do not swap them.

### Poisson approximation to the Binomial

**When to use it.** A Binomial has many tries and a small chance of success, and the question says "approximate".

**Steps.**

1. Check both conditions and write them down: $$n \ge 20$$ and $$np < 5$$.
2. Set the Poisson mean to $$np$$.
3. Use the Poisson formula.

**Example.** A box has 200 items. Each one is defective with probability 0.01.

- Check: $$n = 200 \ge 20$$ and $$np = 2 < 5$$.
- No defectives: $$e^{-2} = 0.135$$.
- At most 1 defective: $$e^{-2}(1 + 2) = 0.406$$.

**Formula.**

$$
\lambda = np
$$

**Trap.** This is only for a Binomial. A real rate problem has no $$n$$, so there is nothing to check.

### Two models in one question

**When to use it.** One model gives a probability. That probability becomes the $$p$$ of a second model.

**Steps.**

1. Find the chance of the event for one stretch, such as one day, one break or one item.
2. Decide what is counted over the stretches. A fixed number of stretches is Binomial. Stretches until the first event is Geometric.
3. Use the second model with the probability from step 1.

**Example.** Calls arrive at 3 per hour. You take 5 separate 20-minute breaks. What is the chance that exactly 2 of the breaks have no calls?

- One break: $$P(\text{no calls}) = e^{-1} = 0.368$$.
- The number of breaks with no calls is Binomial with $$n = 5$$ and $$p = 0.368$$.
- Exactly 2: $$\binom{5}{2}(0.368)^2(0.632)^3 = 0.342$$.

**Trap.** Say why the stretches are independent. Here it is because the breaks do not overlap.

## Chapter 7 · The Central Limit Theorem

- A **sampling distribution** is the distribution of a statistic, such as $$\bar{X}$$, over all the samples you could have taken.
- The **standard error** is the standard deviation of a sampling distribution. For $$\bar{X}$$ it is $$\frac{\sigma}{\sqrt{n}}$$.

### The mean or total of a large sample

**When to use it.** The question asks about the average or the total of many values. The population is not Normal, or its shape is not given. Cue words: "the mean of 36 customers", "the total of 50 items", "approximate probability".

- The **Central Limit Theorem** (CLT) says that for a large random sample from any population, $$\bar{X}$$ is approximately Normal.
- In this course "large" means $$n \ge 20$$.

**Steps.**

1. Check that $$n \ge 20$$ and write "by CLT".
2. For an average, the mean is $$\mu$$ and the standard error is $$\frac{\sigma}{\sqrt{n}}$$.
3. For a total, the mean is $$n\mu$$ and the standard deviation is $$\sigma\sqrt{n}$$.
4. Find the z-score and use the table.

**Example.** Service times are skewed, with mean 4 minutes and standard deviation 2 minutes. Take 36 customers.

- Check: $$n = 36 \ge 20$$, so by CLT the average is approximately Normal.
- Standard error: $$\frac{2}{\sqrt{36}} = 0.333$$.
- Average above 4.5 minutes: $$z = \frac{4.5 - 4}{0.333} = 1.50$$, so the chance is $$1 - 0.9332 = 0.0668$$.
- The same question as a total: the 36 customers take more than 162 minutes. The total has mean $$36 \times 4 = 144$$ and standard deviation $$2 \times \sqrt{36} = 12$$. Then $$z = \frac{162 - 144}{12} = 1.50$$, which gives the same answer.

**Formula.** With $$T$$ for the total:

$$
\begin{aligned}
\bar{X} &\approx N\left(\mu, \frac{\sigma^2}{n}\right) \\
T &\approx N(n\mu, n\sigma^2)
\end{aligned}
$$

| Population | Sample size | $$\bar{X}$$ is |
|---|---|---|
| Normal | Any | Exactly Normal. The CLT is not needed. |
| Not Normal, or unknown | $$n \ge 20$$ | Approximately Normal, by CLT. |
| Not Normal, or unknown | Small | Unknown. The CLT does not apply. |

**Trap.** The CLT is about the average or the total. It says nothing about one single value, and it does not make the population Normal.

### Normal approximation to the Binomial

**When to use it.** A Binomial count has a large $$n$$, so adding up the exact formula would take too long. The question says "approximate".

- The **continuity correction** is the 0.5 you add or subtract. A count is a whole number, and its bar on a histogram runs from half below it to half above it. The Normal curve must cover the whole bar.

**Steps.**

1. Check both conditions and write them down: $$np \ge 5$$ and $$n(1 - p) \ge 5$$.
2. Find the mean $$np$$ and the standard deviation $$\sqrt{np(1 - p)}$$.
3. Rewrite the event with $$\le$$ or $$\ge$$. For example, "more than 59" is "at least 60".
4. Move the cut-off by 0.5 so that the whole bar is included. Write "continuity correction".
5. Find the z-score and use the table.

**Example.** A fair coin is tossed 100 times. What is the chance of at least 60 heads?

- Check: $$np = 50$$ and $$n(1 - p) = 50$$, and both are at least 5.
- Mean: 50. Standard deviation: $$\sqrt{100 \times 0.5 \times 0.5} = 5$$.
- "At least 60" includes the bar for 60, which starts at 59.5.
- $$z = \frac{59.5 - 50}{5} = 1.90$$, so the chance is $$1 - 0.9713 = 0.0287$$.

**Formula.**

$$
X \approx N\big(np,\; np(1 - p)\big)
$$

Here $$X$$ is the count and $$Y$$ is the Normal variable that stands in for it.

| Event for the count | Normal cut-off |
|---|---|
| At most 4, $$X \le 4$$ | $$Y \le 4.5$$ |
| Fewer than 4, $$X < 4$$ | $$Y \le 3.5$$ |
| At least 4, $$X \ge 4$$ | $$Y \ge 3.5$$ |
| More than 4, $$X > 4$$ | $$Y \ge 4.5$$ |
| Exactly 4, $$X = 4$$ | $$3.5 \le Y \le 4.5$$ |

**Trap.** This is one count, not an average. Divide by $$\sqrt{np(1 - p)}$$, and do not divide by $$\sqrt{n}$$ again.

### Normal approximation to the Poisson

**When to use it.** A Poisson count has a large mean, and the question says "approximate".

**Steps.**

1. Check and write down: $$\lambda \ge 20$$.
2. The mean is $$\lambda$$ and the standard deviation is $$\sqrt{\lambda}$$. A Poisson has its variance equal to its mean.
3. Use the continuity correction, the same way as for the Binomial.

**Example.** Customers arrive at 25 per hour. What is the chance of at most 30 in one hour?

- Check: $$\lambda = 25 \ge 20$$.
- Standard deviation: $$\sqrt{25} = 5$$.
- "At most 30" includes the bar for 30, which ends at 30.5.
- $$z = \frac{30.5 - 25}{5} = 1.10$$, so the chance is 0.8643.

**Formula.**

$$
X \approx N(\lambda, \lambda)
$$

**Trap.** Match the rate to the stretch in the question first. For 2 hours at 25 per hour, $$\lambda = 50$$.

## Chapter 8 · Estimating and testing a mean

- **Inference** means using a sample to say something about the population.
- A **point estimate** is one number, such as $$\bar{x} = 80$$.
- An **interval estimate** is a range, such as 76 to 84.

### Estimators and bias

**When to use it.** The question gives a formula for estimating a parameter. It asks whether the formula is unbiased, or which of two formulas is better.

- An **estimator** is the formula. An **estimate** is the number it gives for one sample.
- An estimator is **unbiased** when its mean equals the parameter it estimates.
- The **bias** is the estimator's mean minus the parameter.

**Steps.**

1. Take the expected value of the estimator, with the rules from Chapter 4.
2. Compare it with the parameter. Equal means unbiased. The difference is the bias.
3. Between two unbiased estimators, the better one has the smaller variance.

**Example.** $$X_1$$ and $$X_2$$ are two independent values from a population with mean $$\mu$$ and variance $$\sigma^2$$. Compare $$A = \frac{X_1 + X_2}{2}$$ with $$B = \frac{X_1 + 2X_2}{3}$$.

- $$E(A) = \frac{\mu + \mu}{2} = \mu$$, so A is unbiased.
- $$E(B) = \frac{\mu + 2\mu}{3} = \mu$$, so B is unbiased.
- $$\operatorname{Var}(A) = \frac{\sigma^2 + \sigma^2}{4} = 0.5\sigma^2$$.
- $$\operatorname{Var}(B) = \frac{\sigma^2 + 4\sigma^2}{9} = 0.556\sigma^2$$.
- A has the smaller variance, so A is better.

**Formula.** With $$\hat{\theta}$$ for the estimator and $$\theta$$ for the parameter:

$$
\operatorname{bias}(\hat{\theta}) = E(\hat{\theta}) - \theta
$$

- $$\bar{X}$$ is unbiased for $$\mu$$.
- $$S^2$$, with $$n - 1$$ on the bottom, is unbiased for $$\sigma^2$$.

**Trap.** Adding a constant to an unbiased estimator makes it biased by that constant.

### Confidence interval for a mean, sigma known

**When to use it.** The question asks for a range for the population mean, and it gives the population standard deviation $$\sigma$$. Cue words: "confidence interval", "known standard deviation".

- A **confidence interval** is a range, built from the sample, that is likely to contain the true mean.
- The **confidence level**, such as 95%, says how often the method works.
- The **margin of error** is the amount added and subtracted. It is half the width of the interval.

**Steps.**

1. Find the standard error, $$\frac{\sigma}{\sqrt{n}}$$. It says how much $$\bar{x}$$ varies from sample to sample.
2. Pick the z value for the level: 1.645 for 90%, 1.96 for 95%, 2.575 for 99%.
3. Multiply the two. This is the margin of error.
4. The interval is $$\bar{x}$$ minus the margin of error to $$\bar{x}$$ plus the margin of error.
5. Write the conclusion in words.

**Example.** A sample of $$n = 25$$ has mean $$\bar{x} = 80$$. The population standard deviation is $$\sigma = 10$$. Find the 95% interval.

- Standard error: $$\frac{10}{\sqrt{25}} = 2$$.
- Margin of error: $$1.96 \times 2 = 3.92$$.
- Interval: $$80 \pm 3.92$$, which is $$(76.08, 83.92)$$.
- In words: we are 95% confident that the true mean is between 76.08 and 83.92.

**Formula.**

$$
\bar{x} \pm Z_{\alpha/2}\frac{\sigma}{\sqrt{n}}
$$

- Here $$\alpha$$ is 1 minus the confidence level, so 95% gives $$\alpha = 0.05$$.
- A higher confidence level makes the interval wider.
- A larger sample makes the interval narrower.
- The method needs a Normal population or a large sample.

**Trap.** "95% confident" describes the method. If you took many samples, about 95% of the intervals would contain the true mean. The true mean is one fixed number, so it does not have a 95% chance of moving into your interval.

### Sample size for a chosen margin of error

**When to use it.** The question asks how many observations are needed to get a margin of error of a given size.

**Steps.**

1. Set the margin of error formula equal to the size wanted.
2. Solve for $$n$$.
3. Round up, always.

**Example.** $$\sigma = 10$$, and you want a margin of error of 2 at 95%.

$$
\begin{aligned}
n &= \left(\frac{1.96 \times 10}{2}\right)^2 \\
&= 9.8^2 \\
&= 96.04
\end{aligned}
$$

- Round up to 97.

**Formula.** With $$m$$ for the margin of error wanted:

$$
n = \left(\frac{Z_{\alpha/2}\,\sigma}{m}\right)^2
$$

**Trap.** Rounding 96.04 down to 96 leaves the margin of error slightly too big.

- If the question gives a width, the margin of error is half the width.

### Confidence interval for a mean, sigma unknown

**When to use it.** The question gives the sample standard deviation $$s$$, not $$\sigma$$.

- Using $$s$$ in place of $$\sigma$$ adds uncertainty. The **t distribution** allows for it. It looks like the standard Normal, with thicker tails.
- The **degrees of freedom** (df) say which t curve to use. Here df is $$n - 1$$.

**Steps.**

1. Find the standard error with $$s$$: $$\frac{s}{\sqrt{n}}$$.
2. Find df, which is $$n - 1$$.
3. Read the t value from the t table. Use the row for df and the column for an upper-tail area of $$\frac{\alpha}{2}$$, which is 0.025 for 95%.
4. The interval is $$\bar{x}$$ minus and plus the t value times the standard error.

**Example.** A sample of $$n = 9$$ has mean $$\bar{x} = 20$$ and standard deviation $$s = 3$$. Find the 95% interval.

- Standard error: $$\frac{3}{\sqrt{9}} = 1$$.
- df: $$9 - 1 = 8$$.
- t value: $$t_{0.025, 8} = 2.306$$.
- Interval: $$20 \pm 2.306$$, which is $$(17.69, 22.31)$$.

**Formula.**

$$
\bar{x} \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt{n}}
$$

- The method needs a random sample. It also needs a Normal population, unless the sample is large.
- As $$n$$ grows, t gets closer to Z. The course allows Z in place of t when $$n \ge 30$$, but t is the exact answer.

**Trap.** The choice between Z and t depends on whether $$\sigma$$ is known. It does not depend on the sample size.

### Hypothesis test for a mean

**When to use it.** The question asks whether the data give evidence for a claim about the mean. Cue words: "is there evidence that", "test whether", "at the 5% level".

- The **null hypothesis**, $$H_0$$, is the starting assumption. It always contains the equals sign.
- The **alternative hypothesis**, $$H_a$$, is what the test is trying to show.
- The **significance level**, $$\alpha$$, is the cut-off for "unusual". It is usually 0.05.
- The **test statistic** counts how many standard errors $$\bar{x}$$ is from the value in $$H_0$$.
- The **p-value** is the chance of data this extreme, or more extreme, if $$H_0$$ were true. A small p-value is evidence against $$H_0$$.

Here $$\mu_0$$ is the value of the mean that the claim is about.

| The claim to show | $$H_0$$ | $$H_a$$ | Name |
|---|---|---|---|
| The mean is less than $$\mu_0$$ | $$\mu \ge \mu_0$$ | $$\mu < \mu_0$$ | Lower-tail test |
| The mean is more than $$\mu_0$$ | $$\mu \le \mu_0$$ | $$\mu > \mu_0$$ | Upper-tail test |
| The mean is different from $$\mu_0$$ | $$\mu = \mu_0$$ | $$\mu \ne \mu_0$$ | Two-tailed test |

**Steps.**

1. Write $$H_0$$ and $$H_a$$. They are about $$\mu$$, never about $$\bar{x}$$.
2. Note the significance level $$\alpha$$.
3. Work out the test statistic. Use Z when $$\sigma$$ is known, and t when you only have $$s$$.
4. Decide. There are two ways, and they always agree.
5. Write the conclusion in the question's words.

The two ways to decide in step 4:

| Way | What to find | Reject $$H_0$$ when |
|---|---|---|
| p-value | The tail area beyond your test statistic. Double it for a two-tailed test. | The p-value is at most $$\alpha$$. |
| Critical value | The table value that cuts off an area of $$\alpha$$ in the tail. Use $$\frac{\alpha}{2}$$ in each tail for a two-tailed test. | The test statistic is beyond the critical value. |

**Example.** A machine should fill bottles with 500 ml. You suspect it underfills. A sample of $$n = 16$$ bottles has mean $$\bar{x} = 497$$ and standard deviation $$s = 6$$. Test at $$\alpha = 0.05$$.

- Hypotheses: $$H_0: \mu \ge 500$$ against $$H_a: \mu < 500$$.
- Standard error: $$\frac{6}{\sqrt{16}} = 1.5$$.
- Test statistic: $$t = \frac{497 - 500}{1.5} = -2.00$$, with df $$= 15$$.
- Critical value way: $$t_{0.05, 15} = 1.753$$, so reject when $$t \le -1.753$$. Here $$-2.00$$ is beyond $$-1.753$$, so reject $$H_0$$.
- p-value way: in the df 15 row, 2.00 is between 1.753 (area 0.05) and 2.131 (area 0.025). So the p-value is between 0.025 and 0.05, which is below $$\alpha$$. Reject $$H_0$$.
- In words: at the 5% level, there is evidence that the mean fill is less than 500 ml.

**Formula.**

$$
\begin{aligned}
Z &= \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}} \\
t &= \frac{\bar{x} - \mu_0}{s / \sqrt{n}}
\end{aligned}
$$

- The t statistic has $$n - 1$$ degrees of freedom.
- When the p-value is above $$\alpha$$, write "do not reject $$H_0$$". Do not write "accept $$H_0$$".

**Trap.** Put the claim you want to show in $$H_a$$. The equals sign always stays in $$H_0$$.

### Type I and Type II errors, and power

**When to use it.** The question asks what kind of mistake a test could make. Or it asks how $$\alpha$$ or the sample size changes the chance of a mistake.

| Decision | $$H_0$$ is true | $$H_0$$ is false |
|---|---|---|
| Reject $$H_0$$ | Type I error | Correct |
| Do not reject $$H_0$$ | Correct | Type II error |

- A **Type I error** is rejecting a true $$H_0$$. You conclude there is an effect when there is none. Its probability is $$\alpha$$.
- A **Type II error** is not rejecting a false $$H_0$$. You miss an effect that is there. Its probability is $$\beta$$.
- **Power** is $$1 - \beta$$. It is the chance of correctly rejecting a false $$H_0$$.

**Example.** In the bottle test, $$H_0$$ says the machine is fine and $$H_a$$ says it underfills.

- Type I error: the machine is fine, but the test says it underfills.
- Type II error: the machine underfills, but the test does not detect it.

| Change | Type I chance, $$\alpha$$ | Type II chance, $$\beta$$ | Power |
|---|---|---|---|
| Lower $$\alpha$$, such as 0.05 to 0.01 | Down | Up | Down |
| Larger sample | Same | Down | Up |
| True mean further from $$\mu_0$$ | Same | Down | Up |

- The distance between the true mean and $$\mu_0$$ is called the **effect size**. A bigger effect is easier to detect.
- You choose $$\alpha$$. You do not choose $$\beta$$.
- Both are set by how the test is built, before any data are collected.
- "Do not reject $$H_0$$" is the safe wording. "Accept $$H_0$$" claims $$H_0$$ is true, and that claim is wrong whenever a Type II error happens.

**Trap.** $$\alpha$$ is not the chance that $$H_0$$ is true. It is the chance of rejecting $$H_0$$ when it is true.

### Calculating power

**When to use it.** The question gives a test and one particular true mean. It asks for the chance that the test detects it, or for the chance of a Type II error.

**Steps.**

1. Find the cut-off for $$\bar{x}$$: the value where the test starts to reject $$H_0$$. Use the mean from $$H_0$$ here.
2. Now use the true mean from the question. Find the chance that $$\bar{x}$$ lands beyond the cut-off, on the reject side. This is the power.
3. The Type II chance, $$\beta$$, is the chance of landing on the other side. It is 1 minus the power.

The lecture finds $$\beta$$ first and then takes power as $$1 - \beta$$. Either order gives the same two numbers.

**Example.** Test $$H_0: \mu \le 50$$ against $$H_a: \mu > 50$$ at $$\alpha = 0.05$$, with $$\sigma = 6$$ and $$n = 36$$. The standard error is $$\frac{6}{\sqrt{36}} = 1$$. What is the power when the true mean is 53?

- Cut-off: reject when $$\bar{x} \ge 50 + 1.645 \times 1 = 51.645$$.
- With a true mean of 53: $$z = \frac{51.645 - 53}{1} = -1.36$$.
- Power: $$P(Z \ge -1.36) = 0.9131$$.
- Type II chance: $$\beta = 1 - 0.9131 = 0.0869$$.

**Formula.** For an upper-tail test, with $$\mu_a$$ for the true mean:

$$
\begin{aligned}
c &= \mu_0 + Z_{\alpha}\frac{\sigma}{\sqrt{n}} \\
\text{power} &= P\left(Z \ge \frac{c - \mu_a}{\sigma / \sqrt{n}}\right)
\end{aligned}
$$

- A larger sample makes the standard error smaller. The cut-off moves closer to $$\mu_0$$, so the power goes up while $$\alpha$$ stays the same.

**Trap.** The cut-off uses the mean from $$H_0$$. The power uses the true mean. They are two different Normal curves.

### A confidence interval and a test agree

**When to use it.** The question gives a confidence interval and asks about a two-tailed test, or the other way round.

**Steps.**

1. Match the levels. A 95% interval goes with $$\alpha = 0.05$$.
2. See whether the value $$\mu_0$$ from $$H_0$$ is inside the interval.
3. Outside means reject $$H_0$$. Inside means do not reject $$H_0$$.

**Example.** $$n = 36$$, $$\bar{x} = 52$$ and $$\sigma = 6$$. Test $$H_0: \mu = 50$$ against $$H_a: \mu \ne 50$$ at $$\alpha = 0.05$$.

- By the test: $$z = \frac{52 - 50}{6 / \sqrt{36}} = 2.00$$. The area above 2.00 is 0.0228, so the p-value is $$2 \times 0.0228 = 0.0456$$. That is below 0.05, so reject $$H_0$$.
- By the interval: $$52 \pm 1.96 \times 1$$ is $$(50.04, 53.96)$$. The value 50 is outside, so reject $$H_0$$.

- The interval holds every value of $$\mu_0$$ that the two-tailed test would not reject.
- A value outside the 99% interval is also outside the 95% interval, which is narrower. So a rejection at $$\alpha = 0.01$$ is also a rejection at $$\alpha = 0.05$$.
- It does not work the other way. A value outside the 95% interval can still be inside the 99% interval.

**Trap.** Check whether $$\mu_0$$ is inside the interval. The sample mean $$\bar{x}$$ is always inside its own interval, so it tells you nothing.

### Comparing two means

**When to use it.** There are two separate groups. The question asks whether their means differ. Or it asks for an interval for the difference. Cue words: "two brands", "treatment and control", "difference between the means", "equal variances".

- The method assumes two independent random samples, Normal populations and equal population variances.
- The **pooled variance**, $$s_p^2$$, is one combined estimate of that common variance.
- $$\Delta_0$$ is the difference between the means that $$H_0$$ claims. In most questions it is 0, because the claim is "no difference".

**Steps.**

1. Pool the two sample variances. Weight each by its sample size minus 1. This gives more say to the larger sample.
2. Find the standard error of the difference: $$s_p$$ times $$\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}$$.
3. The degrees of freedom are $$n_1 + n_2 - 2$$.
4. For a test, take the difference in sample means, subtract $$\Delta_0$$, and divide by the standard error. Compare with the t table.
5. For an interval, take the difference minus and plus the t value times the standard error.

**Example.** Group 1 has $$n_1 = 10$$, mean 52 and variance 16. Group 2 has $$n_2 = 12$$, mean 48 and variance 20. Test whether the means differ at $$\alpha = 0.05$$.

- Hypotheses: $$H_0: \mu_1 = \mu_2$$ against $$H_a: \mu_1 \ne \mu_2$$.
- Pooled variance: $$\frac{9 \times 16 + 11 \times 20}{20} = 18.2$$. Quick check: it lies between the two sample variances, 16 and 20.
- Standard error: $$\sqrt{18.2 \times \left(\frac{1}{10} + \frac{1}{12}\right)} = 1.827$$.
- Test statistic: $$t = \frac{52 - 48}{1.827} = 2.19$$, with df $$= 20$$.
- Critical value: $$t_{0.025, 20} = 2.086$$. Since 2.19 is beyond 2.086, reject $$H_0$$.
- 95% interval for the difference: $$4 \pm 2.086 \times 1.827$$, which is $$(0.19, 7.81)$$. Zero is outside, which agrees with the test.

**Formula.**

$$
\begin{aligned}
s_p^2 &= \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2} \\
SE &= s_p\sqrt{\frac{1}{n_1} + \frac{1}{n_2}} \\
t &= \frac{(\bar{x}_1 - \bar{x}_2) - \Delta_0}{SE}
\end{aligned}
$$

The interval for $$\mu_1 - \mu_2$$ is:

$$
(\bar{x}_1 - \bar{x}_2) \pm t_{\alpha/2,\,n_1 + n_2 - 2}\,SE
$$

- The one-tailed forms work as they do for one mean. "Group 1 is larger" gives $$H_a: \mu_1 - \mu_2 > 0$$.
- Pooled is not the same as averaged. The pooled variance is the plain average only when the two samples are the same size.

**Trap.** For "is there a difference", check whether 0 is inside the interval. The observed difference is always inside.

## Chapter 10 · One-way ANOVA

- **ANOVA** stands for analysis of variance. It tests whether three or more groups have the same mean.
- The **response** is the number that is measured on each item.
- A **factor** is the thing that defines the groups, such as shelf height or brand. Its values are the **levels**, also called **treatments**.
- $$k$$ is the number of groups and $$n$$ is the total number of observations. Some questions write the total as $$N$$.

### When ANOVA fits, and what it assumes

**When to use it.** There are three or more separate groups. One number is measured on each item. The question asks whether the group means differ.

| Hypothesis | In symbols | In words |
|---|---|---|
| $$H_0$$ | $$\mu_1 = \mu_2 = \cdots = \mu_k$$ | All the group means are equal. |
| $$H_a$$ | Not all equal | At least one group mean is different. |

The model assumes three things.

- The observations are independent, within each group and between groups.
- Each group comes from a Normal population.
- All the populations have the same variance.

| Situation | Is ANOVA right? |
|---|---|
| Three or more independent groups, numerical response | Yes. |
| Exactly two independent groups | It works, but the two-means t test does the same job. |
| The same items measured several times | No. The groups are not independent. |
| The response is a category, not a number | No. |

**Trap.** Equal means is $$H_0$$, the thing being tested. It is not an assumption. The equal-variance assumption is about the populations, not about the sample standard deviations.

### The ANOVA table and the F test

**When to use it.** The question gives group data or group summaries and asks for the ANOVA table, the F statistic or the conclusion.

- A **sum of squares** (SS) measures variation.
- The **between-groups** SS measures how far the group means are from the overall mean. The lectures call it SSTr, for treatment. WeBWorK and R label the same row Factor, Between or Group.
- The **within-groups** SS measures the spread inside each group. It is called SSE, for error.
- The **total** SS, called SST, measures how far every value is from the overall mean. It is the sum of the other two.
- A **mean square** (MS) is a sum of squares divided by its degrees of freedom.

**Steps.**

1. Find each group's mean and the overall mean of all the data.
2. Between-groups SS: take one group. Find its mean minus the overall mean. Square it. Multiply by the group's size. Do this for every group and add the results.
3. Within-groups SS: for each group, multiply its sample variance by its size minus 1. Add these up.
4. Degrees of freedom: $$k - 1$$ between groups and $$n - k$$ within groups.
5. Divide each SS by its df to get the mean squares.
6. $$F$$ is the between-groups mean square divided by the within-groups mean square.
7. Compare $$F$$ with the F table value for $$k - 1$$ and $$n - k$$ degrees of freedom. A larger $$F$$ means reject $$H_0$$.

**Example.** Three groups have three values each, so $$k = 3$$ and $$n = 9$$.

| Group | Values | Mean | Variance |
|---|---|---|---|
| A | 1, 2, 3 | 2 | 1 |
| B | 3, 4, 5 | 4 | 1 |
| C | 5, 6, 7 | 6 | 1 |

- Overall mean: $$\frac{36}{9} = 4$$.
- Between-groups SS: $$3(2 - 4)^2 + 3(4 - 4)^2 + 3(6 - 4)^2 = 24$$.
- Within-groups SS: $$2(1) + 2(1) + 2(1) = 6$$.
- Degrees of freedom: $$3 - 1 = 2$$ and $$9 - 3 = 6$$.
- Mean squares: $$\frac{24}{2} = 12$$ and $$\frac{6}{6} = 1$$.
- $$F = \frac{12}{1} = 12$$.
- The table value at the 5% level for 2 and 6 degrees of freedom is 5.14. Since 12 is larger, reject $$H_0$$.
- In words: at the 5% level, there is evidence that at least one group mean is different.

The finished table:

| Source | df | SS | MS | F |
|---|---|---|---|---|
| Between groups | 2 | 24 | 12 | 12 |
| Within groups | 6 | 6 | 1 | |
| Total | 8 | 30 | | |

**Formula.** With $$n_i$$, $$\bar{x}_i$$ and $$s_i^2$$ for group $$i$$, and $$\bar{x}$$ for the overall mean:

$$
\begin{aligned}
\text{SSTr} &= \sum n_i(\bar{x}_i - \bar{x})^2 \\
\text{SSE} &= \sum (n_i - 1)s_i^2 \\
\text{SST} &= \text{SSTr} + \text{SSE} \\
\text{MSTr} &= \frac{\text{SSTr}}{k - 1} \\
\text{MSE} &= \frac{\text{SSE}}{n - k} \\
F &= \frac{\text{MSTr}}{\text{MSE}}
\end{aligned}
$$

- The total row adds up: the SS column and the df column each sum to the total. Use this to fill in a missing number.
- MSE is the estimate of the common variance inside the groups. It is the pooled variance for $$k$$ groups.
- The F test is always upper-tail. Only a large $$F$$ is evidence against $$H_0$$.
- When the means are equal, the two mean squares estimate the same variance, so $$F$$ is near 1.
- The F table gives values for a few tail areas only. If your $$F$$ is beyond the value for 0.001, write "the p-value is below 0.001".

Some questions give group totals in place of group means. Then use the shortcut forms.

| The question gives | SSTr | SSE |
|---|---|---|
| Group means and standard deviations | The formula above. | The formula above. |
| Group totals and the sum of all the squared values | See below. | SST minus SSTr. |
| Two of SST, SSTr and SSE | Add or subtract. | Add or subtract. |

Here $$T_i$$ is the total of group $$i$$ and $$T$$ is the total of all the values. The lectures write these as $$y_{i\cdot}$$ and $$y_{\cdot\cdot}$$.

$$
\begin{aligned}
\text{SST} &= \sum y^2 - \frac{T^2}{n} \\
\text{SSTr} &= \sum \frac{T_i^2}{n_i} - \frac{T^2}{n}
\end{aligned}
$$

- Check with the example. The totals are 6, 12 and 18, so $$T = 36$$ and $$\frac{T^2}{n} = \frac{1296}{9} = 144$$.
- The squared values add to 174, so SST is $$174 - 144 = 30$$.
- SSTr is $$\frac{36}{3} + \frac{144}{3} + \frac{324}{3} - 144 = 24$$.
- SSE is $$30 - 24 = 6$$. These match the table.

**Trap.** Rejecting $$H_0$$ says at least one mean is different. It does not say that all the means are different, and it does not say which one.

### Reading ANOVA output from R

**When to use it.** The question shows software output instead of raw data.

The output for the example above looks like this.

```
            Df Sum Sq Mean Sq F value Pr(>F)
group        2     24      12      12  0.008
Residuals    6      6       1
```

| In the output | Meaning |
|---|---|
| The row named after the factor (`group`) | Between groups. |
| The `Residuals` row | Within groups (error). |
| `Df`, `Sum Sq`, `Mean Sq` | df, SS and MS. |
| `F value` | The F statistic. |
| `Pr(>F)` | The p-value. |

- Here the p-value is 0.008, which is below 0.05, so reject $$H_0$$.
- The residual mean square, 1, is the estimate of the common variance.

- R makes this table with `aov()` or with `lm()`. The final has no R coding, so you only need to read the output.

**Trap.** R does not print the total row. Add the two rows yourself if the question needs the total.

### After ANOVA rejects: which groups differ

- The instructor said in class on Nov 30, twice, that no exam question will ask about multiple comparisons. Know that it exists and skip the details.
- In an unbalanced ANOVA (groups of different sizes, as in WeBWorK 9), the grand mean weights each group mean by its group size. It is not the plain average of the group means.

**When to use it.** ANOVA rejected $$H_0$$, and the question asks which groups are different. The instructor's suggested problems skip this topic, so know the idea only.

- ANOVA says that at least one mean differs. It does not say which.
- **Multiple comparisons** means testing the groups two at a time after ANOVA rejects.
- Each pair is compared with a t test. It uses MSE as the pooled variance.
- Running many tests raises the chance of at least one Type I error.
- The **Bonferroni correction** fixes this. Run each test at $$\frac{\alpha}{h}$$, where $$h$$ is the number of pairs.

**Example.** With 4 groups there are $$\frac{4 \times 3}{2} = 6$$ pairs. For an overall level of 0.05, each test uses $$\frac{0.05}{6} = 0.0083$$.

**Formula.**

$$
h = \frac{k(k - 1)}{2}
$$

**Trap.** Do not run plain t tests at 0.05 on every pair. With 6 tests the chance of at least one false rejection is much more than 5%.

## Chapter 11 · Scatter plots, correlation and regression

This section also covers Chapter 2, which introduces the same ideas.

- The **explanatory variable**, $$x$$, is the one used to explain or predict.
- The **response variable**, $$y$$, is the one being explained or predicted. "Predict the score from the hours studied" makes the score the response.
- A **scatter plot** puts one point for each item, with $$x$$ across and $$y$$ up.

The examples below all use the same five students.

| Hours studied, $$x$$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Quiz score, $$y$$ | 2 | 4 | 5 | 4 | 5 |

Three sums are used again and again. Here $$\bar{x} = 3$$ and $$\bar{y} = 4$$.

$$
\begin{aligned}
S_{xx} &= \sum (x_i - \bar{x})^2 = 10 \\
S_{yy} &= \sum (y_i - \bar{y})^2 = 6 \\
S_{xy} &= \sum (x_i - \bar{x})(y_i - \bar{y}) = 6
\end{aligned}
$$

### Reading a scatter plot, and correlation

**When to use it.** The question shows a scatter plot, or asks how strongly two numerical variables are related.

Describe a scatter plot by four things.

| Feature | What to say |
|---|---|
| Direction | Positive (both rise together) or negative (one rises, the other falls). |
| Form | Linear (a straight band) or curved. |
| Strength | Strong (points close to a line) or weak (points spread out). |
| Unusual points | Any point far from the rest. |

- The **covariance** measures how the two variables move together. It is positive when high $$x$$ goes with high $$y$$, and negative when high $$x$$ goes with low $$y$$.
- The **correlation**, $$r$$, is the covariance divided by both standard deviations. It measures the direction and strength of a linear relationship.

**Steps.**

1. Covariance: divide $$S_{xy}$$ by $$n - 1$$. If the question gives $$\sum xy$$ and the means, use $$\sum xy - n\bar{x}\bar{y}$$ in place of $$S_{xy}$$.
2. Standard deviations: $$s_x$$ and $$s_y$$, as in Chapter 1.
3. Correlation: divide the covariance by $$s_x$$ times $$s_y$$.

**Example.** For the five students:

- Covariance: $$\frac{6}{4} = 1.5$$.
- Standard deviations: $$s_x = \sqrt{\frac{10}{4}} = 1.581$$ and $$s_y = \sqrt{\frac{6}{4}} = 1.225$$.

$$
\begin{aligned}
r &= \frac{1.5}{1.581 \times 1.225} \\
&= 0.775
\end{aligned}
$$

- This is a fairly strong positive linear relationship.

**Formula.**

$$
\begin{aligned}
\operatorname{cov}(x, y) &= \frac{S_{xy}}{n - 1} \\
&= \frac{\sum xy - n\bar{x}\bar{y}}{n - 1} \\
r &= \frac{\operatorname{cov}(x, y)}{s_x s_y} \\
&= \frac{S_{xy}}{\sqrt{S_{xx}\,S_{yy}}}
\end{aligned}
$$

| Fact about $$r$$ | Meaning |
|---|---|
| It is always between $$-1$$ and $$1$$. | $$\pm 1$$ means every point is exactly on a line. |
| Its sign gives the direction. | Positive slopes up, negative slopes down. |
| Near 0 means no linear relationship. | There can still be a curved one. |
| It has no units. | Changing units, such as cm to m, does not change it. |
| It is the same if $$x$$ and $$y$$ are swapped. | It does not care which variable is the response. |
| It is pulled by outliers. | One unusual point can change it a lot. |
| Both variables must be numbers. | There is no correlation between categories. |

- The covariance does have units, the units of $$x$$ times the units of $$y$$. So its size alone says nothing about strength. Use $$r$$ for that.

**Trap.** A strong correlation does not show that $$x$$ causes $$y$$.

- A **lurking variable** is a third variable, usually not measured, that drives both. Example: fires with more firefighters have more damage, because a bigger fire brings both.
- Only a well-designed experiment can show causation. An observational study cannot.

### Fitting the least squares line

**When to use it.** The question asks for the line that predicts $$y$$ from $$x$$, or asks what the slope and intercept mean.

- The **least squares line** is the line closest to the points. "Closest" means the squared vertical distances from the points add up to the smallest total.
- A **residual** is one of those vertical distances: the observed $$y$$ minus the predicted $$y$$.

**Steps.**

1. Slope: divide $$S_{xy}$$ by $$S_{xx}$$.
2. Intercept: take $$\bar{y}$$ minus the slope times $$\bar{x}$$. This makes the line pass through the point of means.
3. To predict, put the $$x$$ value into the line.

**Example.** For the five students:

- Slope: $$\frac{6}{10} = 0.6$$.
- Intercept: $$4 - 0.6 \times 3 = 2.2$$.
- Line: predicted score $$= 2.2 + 0.6 \times \text{hours}$$.
- Prediction for 3.5 hours: $$2.2 + 0.6 \times 3.5 = 4.3$$.
- Residual for the student with 3 hours: the observed score is 5. The predicted score is 4.0. So the residual is $$5 - 4.0 = 1.0$$.

**Formula.** With $$\hat{\beta}_1$$ for the slope, $$\hat{\beta}_0$$ for the intercept and $$\hat{y}$$ for the predicted value:

$$
\begin{aligned}
\hat{\beta}_1 &= \frac{S_{xy}}{S_{xx}} \\
\hat{\beta}_0 &= \bar{y} - \hat{\beta}_1\bar{x} \\
\hat{y} &= \hat{\beta}_0 + \hat{\beta}_1 x \\
\text{residual} &= y - \hat{y}
\end{aligned}
$$

How to say what the numbers mean:

- Slope: for each extra hour studied, the predicted score goes up by 0.6 on average.
- Intercept: the predicted score for 0 hours is 2.2. This only makes sense if 0 is a realistic value of $$x$$.

**Trap.** Do not predict far outside the range of the $$x$$ values in the data. The line is only checked for hours between 1 and 5.

### How good is the fit

**When to use it.** The question asks how well the line fits, shows a residual plot, or asks about $$R^2$$.

- $$R^2$$ is the share of the variation in $$y$$ that the line explains. For one $$x$$ variable it is $$r^2$$.
- A **residual plot** shows the residuals against $$x$$ or against the predicted values.

**Example.** For the five students, $$R^2 = 0.775^2 = 0.60$$. The line explains 60% of the variation in the scores.

| Residual plot shows | Meaning |
|---|---|
| Random scatter around 0, even spread | The line fits. The assumptions look fine. |
| A curve | The relationship is not linear. |
| A funnel (spread grows or shrinks) | The variance is not constant. |
| One point far from 0 | An outlier. |

The regression model assumes four things.

- The relationship is linear.
- The errors are independent.
- The errors are Normal.
- The errors have the same variance at every $$x$$.

**Trap.** A high $$R^2$$ does not prove the line is the right model. Look at the residual plot as well.

### Inference for the slope

**When to use it.** The question asks whether there is a linear relationship in the population, or asks for an interval for the slope.

- $$\beta_1$$ is the true slope in the population. $$\hat{\beta}_1$$ is its estimate from the sample.
- A slope of 0 means $$x$$ does not help to predict $$y$$. So the usual test is $$H_0: \beta_1 = 0$$ against $$H_a: \beta_1 \ne 0$$.

**Steps.**

1. Take the slope estimate and its standard error. Software output gives both.
2. Test statistic: divide the slope estimate by its standard error.
3. The degrees of freedom are $$n - 2$$, because two numbers (slope and intercept) were estimated.
4. Compare with the t table, or read the p-value from the output.
5. For an interval, take the slope minus and plus the t value times the standard error.

**Example.** For the five students, the slope is 0.6 and its standard error is 0.283.

- Test statistic: $$t = \frac{0.6}{0.283} = 2.12$$, with df $$= 5 - 2 = 3$$.
- Critical value: $$t_{0.025, 3} = 3.182$$. Since 2.12 is not beyond 3.182, do not reject $$H_0$$.
- In words: with only five students, there is not enough evidence of a linear relationship.
- 95% interval for the slope: $$0.6 \pm 3.182 \times 0.283$$, which is $$(-0.30, 1.50)$$. Zero is inside, which agrees with the test.

**Formula.**

$$
\begin{aligned}
t &= \frac{\hat{\beta}_1 - 0}{SE(\hat{\beta}_1)} \\
\hat{\beta}_1 &\pm t_{\alpha/2,\,n-2}\,SE(\hat{\beta}_1)
\end{aligned}
$$

If the standard error has to be found by hand:

$$
\begin{aligned}
s^2 &= \frac{\sum (y_i - \hat{y}_i)^2}{n - 2} \\
SE(\hat{\beta}_1) &= \frac{s}{\sqrt{S_{xx}}}
\end{aligned}
$$

- Here the residuals are $$-0.8$$, $$0.6$$, $$1.0$$, $$-0.6$$ and $$-0.2$$. Their squares add to 2.4.
- So $$s^2 = \frac{2.4}{3} = 0.8$$, $$s = 0.894$$, and the standard error is $$\frac{0.894}{\sqrt{10}} = 0.283$$.

**Trap.** The degrees of freedom are $$n - 2$$, not $$n - 1$$.

### Reading regression output from R

**When to use it.** The question shows software output for a fitted line.

The output for the five students looks like this.

```
Coefficients:
            Estimate Std. Error t value Pr(>|t|)
(Intercept)   2.2000     0.9381   2.345    0.101
hours         0.6000     0.2828   2.121    0.124

Residual standard error: 0.8944 on 3 degrees of freedom
Multiple R-squared:  0.6
```

| In the output | Meaning |
|---|---|
| `(Intercept)` row, `Estimate` | The intercept, 2.2. |
| The row named after $$x$$ (`hours`), `Estimate` | The slope, 0.6. |
| `Std. Error` | The standard error of that estimate. |
| `t value` | The estimate divided by its standard error. |
| `Pr(>\|t\|)` | The two-tailed p-value for testing that the true value is 0. |
| `Residual standard error` | $$s$$, the typical size of a residual. |
| `degrees of freedom` | $$n - 2$$. |
| `Multiple R-squared` | $$R^2$$. |

- The slope's p-value is 0.124, which is above 0.05, so do not reject $$H_0: \beta_1 = 0$$.
- To build the interval for the slope, use the `hours` row. Take its estimate and its standard error. The t value comes from the t table with 3 degrees of freedom.

**Trap.** Use the row named after $$x$$ for the slope. The `(Intercept)` row is about the intercept.

## Which method?

Find the row that matches the question. Then go to that method's section above.

### Which counting model?

| The question has | Model | What is counted |
|---|---|---|
| A fixed number of tries, and a count of successes | Binomial | Successes out of $$n$$. |
| Tries until the first success | Geometric | Tries, starting at 1. |
| A rate per time or space, and no $$n$$ | Poisson | Events in a stretch. |
| The time until the next event | Exponential | A time, not a count. |
| A probability from one model used as the $$p$$ of another | Two models | See "Two models in one question". |

### Which approximation?

| Exact model | Approximate by | Check to write down | Continuity correction |
|---|---|---|---|
| Binomial with rare successes | Poisson with $$\lambda = np$$ | $$n \ge 20$$ and $$np < 5$$ | No |
| Binomial | Normal, $$N(np, np(1 - p))$$ | $$np \ge 5$$ and $$n(1 - p) \ge 5$$ | Yes |
| Poisson | Normal, $$N(\lambda, \lambda)$$ | $$\lambda \ge 20$$ | Yes |
| Average or total from any population | Normal, by CLT | $$n \ge 20$$ | No |

### What do I divide by?

| The question is about | Standard deviation to use |
|---|---|
| One value, $$X$$ | $$\sigma$$ |
| The average of $$n$$ values, $$\bar{X}$$ | $$\frac{\sigma}{\sqrt{n}}$$ |
| The total of $$n$$ values | $$\sigma\sqrt{n}$$ |
| A Binomial count | $$\sqrt{np(1 - p)}$$ |
| A Poisson count | $$\sqrt{\lambda}$$ |

### Z or t?

| You are given | Use | Table value |
|---|---|---|
| $$\sigma$$, the population standard deviation | Z | 1.645, 1.96 or 2.575 |
| $$s$$, the sample standard deviation | t with $$n - 1$$ degrees of freedom | From the t table |
| $$s$$, and $$n \ge 30$$ | t is exact. Z is allowed as an approximation. | Say which one you used |

### One mean, two means, or more?

| The data are | Method | Statistic and df |
|---|---|---|
| One sample, and a claim about its mean | One-sample test or interval | Z, or t with $$n - 1$$ |
| Two independent groups | Comparing two means | t with $$n_1 + n_2 - 2$$ |
| Three or more independent groups | One-way ANOVA | F with $$k - 1$$ and $$n - k$$ |
| Two numbers measured on each item, $$x$$ and $$y$$ | Regression | t for the slope with $$n - 2$$ |

### Pairs that get swapped

| Pair | The difference |
|---|---|
| pmf and cdf | The pmf is the chance of one value. The cdf is the chance of that value or less. |
| pdf and probability | A pdf value is a height. Only an area under the curve is a probability. |
| Disjoint and independent | Disjoint events cannot happen together. Independent events do not affect each other. |
| $$P(A \mid B)$$ and $$P(B \mid A)$$ | The given event is the new total, so the two have different bottoms. |
| Series and parallel | Series needs every part. Parallel needs at least one part. |
| Poisson and exponential | Poisson counts events. Exponential measures the wait between them. |
| Standard deviation and standard error | Standard deviation is the spread of single values. Standard error is the spread of a statistic such as $$\bar{x}$$. |
| Type I and Type II | Type I rejects a true $$H_0$$. Type II keeps a false $$H_0$$. |
| $$\alpha$$ and p-value | $$\alpha$$ is the cut-off chosen before the data. The p-value is worked out from the data. |
| Parameter and statistic | A parameter describes the population and is fixed. A statistic comes from the sample and varies. |
