
# Experiment 001 — Statistical Analysis

## Research Objective
Compare fixed and adaptive agent performance
using paired results across independent random seeds.

## Dataset
- Source: experiment_001_results.csv
- Planned trials: 100
- Primary comparison: Post-change reward
- Secondary comparison: Overall reward

## Statistical Methods
- Paired reward differences
- Mean difference
- Sample standard deviation
- 95% Student-t confidence interval
- Paired t-test
- Cohen's dz

## Assumptions and Limitations
- Trials should be independent across seeds.
- Paired differences should be reasonably compatible
  with the t-test distributional assumption.
- Statistical significance does not establish causality
  beyond the experimental design.
- This experiment uses one particular environment
  and one adaptive algorithm.

## Results
Pending execution.

## Interpretation
Pending statistical analysis.

## Conclusion
Pending evidence review.





## 4. Statistical Robustness Analysis

### 4.1 Dataset

- Experiment: SI-EXP-001
- Number of paired trials: 100
- Bootstrap resamples: 10,000
- Overall metric: Total reward over 2,000 steps
- Post-change metric: Reward over the final 1,000 steps
- Bootstrap seeds: 20261228 (overall), 20261229 (post-change)

### 4.2 Overall Paired Reward Differences

The paired difference was defined as:

D_i = AdaptiveReward_i - FixedReward_i

| Metric | Result |
|---|---:|
| Mean difference | +23.54 |
| Median difference | +15.00 |
| Standard deviation | 45.0498 |
| Q1 | -1.25 |
| Q3 | 42.00 |
| IQR | 43.25 |
| Minimum | -57 |
| Maximum | 208 |
| Positive trials | 70 |
| Negative trials | 28 |
| Ties | 2 |
| Potential Tukey outliers | 4 |

Confidence intervals:

- Student-t 95% CI: [14.6011, 32.4789]
- Bootstrap percentile 95% CI: [14.9700, 32.4900]

Statistical tests:

| Test | Statistic | p-value |
|---|---:|---:|
| One-sample t-test | 5.225330 | 9.660305147e-07 |
| Wilcoxon signed-rank | 1046.0 | 1.014515396e-06 |
| Sign test | N/A | 2.640244976e-05 |

Paired standardized effect size:

- Cohen's dz: 0.5225

### 4.3 Post-Change Paired Reward Differences

| Metric | Result |
|---|---:|
| Mean difference | +54.43 |
| Median difference | +47.00 |
| Standard deviation | 41.5557 |
| Q1 | 24.75 |
| Q3 | 63.25 |
| IQR | 38.50 |
| Minimum | -3 |
| Maximum | 208 |
| Positive trials | 98 |
| Negative trials | 2 |
| Ties | 0 |
| Potential Tukey outliers | 9 |

Confidence intervals:

- Student-t 95% CI: [46.1845, 62.6755]
- Bootstrap percentile 95% CI: [46.4397, 62.7105]

Statistical tests:

| Test | Statistic | p-value |
|---|---:|---:|
| One-sample t-test | 13.098092 | 2.434421134e-23 |
| Wilcoxon signed-rank | 7.0 | 4.796177802e-18 |
| Sign test | N/A | 7.969072865e-27 |

Paired standardized effect size:

- Cohen's dz: 1.3098

### 4.4 Interpretation

All three statistical tests show evidence of a positive paired reward difference in both the overall and post-change comparisons.

Both Student-t and bootstrap 95% confidence intervals are above zero.

The post-change comparison shows a larger mean difference and a larger paired standardized effect size than the overall comparison.

The median differences are also positive, indicating that the observed advantage is not represented only by the mean.

### 4.5 Limitations

1. These findings apply to the specific two-action, two-phase simulated environment.
2. Statistical significance does not establish general intelligence or super intelligence.
3. The adaptive agent's previously measured post-change B-selection rate was only 9.407%, indicating limited adaptation.
4. Potential Tukey outliers require investigation; they must not be removed without a documented scientific reason.
5. The statistical tests use the same 100 trials and are not independent replications.
6. Separate random streams were used for the two agents. Future experiments should consider common random numbers or pre-generated reward tapes.
7. Bootstrap percentile intervals depend on the representativeness and independence of the seed-level paired differences.

### 4.6 Research Conclusion

Experiment SI-EXP-001 provides statistically consistent evidence that the implemented adaptive agent achieved a higher mean reward than the fixed baseline under the tested environment.

However, the agent did not demonstrate strong adaptation to the environment change. A new algorithm and a separately designed evaluation are required.

**Status: Statistical robustness analysis executed. Algorithmic adaptation remains an open research problem.**
