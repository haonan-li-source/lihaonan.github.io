---
layout: default
title: TRS Information Technology Internship
---

[← Internships](../) · [← Portfolio](../../../)

# Data Analysis Internship at TRS Information Technology

<div class="project-meta"><strong>Role:</strong> Data-analysis intern &nbsp; · &nbsp; <strong>Period:</strong> Feb–Mar 2025 &nbsp; · &nbsp; <strong>Tools:</strong> SQL and FineBI</div>

<div class="project-actions"><a class="button" href="../">Browse all internship case studies</a></div>

<div class="project-figure-grid project-figure-grid-wide">
  <figure class="project-figure">
    <img src="../../../assets/images/trs-sales-overview-dashboard.png" alt="FineBI sales overview with sales and discount metrics on the left, a regional map in the center, and rankings and breakdowns on the right">
    <figcaption>
      <strong>Sales overview</strong>
      <ul>
        <li><strong>Upper left:</strong> The time and region filters set the scope. The KPI cards show units sold and sales after discounts, alongside prior-period values. The discount panel compares sales figures before and after discounts.</li>
        <li><strong>Center:</strong> The map shows the geographic breakdown. The national view shown here covers 137,913 units and approximately RMB 18.01 million in sales after discounts.</li>
        <li><strong>Bottom and right:</strong> The line chart tracks performance over time, the bottom-center panel lists popular products, and the bar charts show more granular breakdowns. The ranking table lists retail value, sales after discounts, and units sold.</li>
      </ul>
    </figcaption>
  </figure>
  <figure class="project-figure">
    <img src="../../../assets/images/trs-plan-attainment-dashboard.png" alt="FineBI target dashboard comparing planned and actual sales value and units sold, with a breakdown by reporting code">
    <figcaption>
      <strong>Sales against plan</strong>
      <ul>
        <li><strong>Top row:</strong> Actual sales of about RMB 6.47 million reached 90.19% of the RMB 7.17 million target.</li>
        <li><strong>Second row:</strong> 51,809 units sold against a target of 45,316. The dashboard shows the ratio as 1.14, or approximately 114% of plan.</li>
        <li><strong>Bottom chart:</strong> Blue bars show planned sales value, the teal line shows actual sales value, and the thin blue line shows actual divided by planned sales value for each reporting code. These views come from the internship training project.</li>
      </ul>
    </figcaption>
  </figure>
</div>

## Business context

The project turned multi-table sales records into a consistent business-intelligence workflow. Transaction, product, regional, and target data were integrated so that performance could be reviewed through time, region, product, discount, ranking, and plan-completion views.

## My contribution

- Used SQL to integrate sales, product, region, and target tables into a reusable business-analysis model.
- Standardized the definitions of sales volume, revenue, discounts, and plan attainment, and added checks for missing values, duplicate records, and cross-table inconsistencies.
- Independently built a FineBI dashboard with interactive filters and drill-downs.
- Designed views for time trends, regional distribution, product performance, discount patterns, rankings, and plan completion.
- Cross-checked dashboard totals against source-level aggregates and prepared the final analytical presentation.

## Scale and results

The project dataset represented 137,913 units and approximately RMB 18.0094 million in sales. The final output was a multi-view FineBI dashboard supported by verified metric definitions and a presentation that received an Excellent Performance evaluation.

The dashboard allowed users to filter and drill down by time, region, product, and discount to locate sales fluctuations and target gaps, supporting adjustments to sales planning rather than simply displaying summary totals.

## Challenge and solution

Inconsistent joins or time definitions can make a polished dashboard misleading. I used staged joins, field standardization, reconciliation checks, and repeated comparisons between dashboard totals and source aggregates to keep each view aligned with the same business definitions.

<div class="tag-list"><span>SQL</span><span>FineBI</span><span>Business Intelligence</span><span>Data Quality</span><span>Sales Analytics</span></div>
