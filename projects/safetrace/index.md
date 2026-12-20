---
layout: default
title: SafeTrace Asset Security Platform
---

[← Portfolio](../../)

# SafeTrace Asset Security Decision Support

<div class="project-meta"><strong>Role:</strong> Technical lead in a five-person team &nbsp; · &nbsp; <strong>Recognition:</strong> Beijing municipal-level entrepreneurship training project, rated Outstanding at completion</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/safetrace-business-plan-en.pdf' | relative_url }}">SafeTrace Business Plan (English PDF)</a><a class="button" href="{{ '/assets/papers/safetrace-business-plan-zh-public.pdf' | relative_url }}">SafeTrace Business Plan (Chinese PDF)</a><a class="button" href="https://github.com/haonan-li-source/safetrace-asset-security-platform">View repository</a></div>

<figure class="project-figure"><img src="../../assets/images/safetrace-system-showcase.png" alt="SafeTrace multi-scenario asset protection console with web and mobile interfaces"><figcaption>The English-localized project showcase connects the web control center, mobile tracking interface, device status, geofence monitoring, route replay, and response actions. All displayed routes and statuses are simulated.</figcaption></figure>

## Problem

Asset-tracking products often stop at showing a location. SafeTrace explores the next decision layer: how asset type, route, geofence status, device health, time context, and emergency events can be organized into an understandable risk explanation and response prompt.

## Prototype design

- Three interactive scenarios for an electric bicycle, transport/luggage, and a high-value asset.
- Route replay, electronic-geofence events, and SOS triggers.
- Device-status monitoring for battery, connectivity, and signal state.
- Structured event logs and scenario switching.
- Scenario-based low, medium-low, and medium risk levels with reasons and recommended actions.
- Privacy and authorization reminders alongside location-based functions.

## My contribution

I led the technical work and contributed across product planning, prototype architecture, scenario design, rule logic, feasibility analysis, validation, and final materials. I developed and maintained the JavaScript prototype, including webpage interaction, route replay, geofence and SOS events, device-status views, structured logs, and explainable response prompts. Schedule and financial coordination were shared within the team.

## Scenario testing

We tested the full workflow from event sensing to risk assessment and response recommendations in three simulated scenarios: an electric bicycle, luggage, and a high-value asset. The prototype shows the risk level, the reasons for it, and the recommended action.

The project also received an **RMB 15,000 university entrepreneurship grant**, supporting its progression from an initial tracker concept to a documented interactive prototype.

## Challenge and solution

An early tracker concept did not clearly show decision value. I reorganized the prototype around a complete sense–assess–respond flow. Simulated routes and events make each step visible, while rule-based explanations show why the interface assigns a risk level and what the user should do next.

## View the prototype

Open the static `index.html` file in a modern browser. No build step or external service is required.

## Project materials

The team submitted its original documents in Chinese through a university entrepreneurship program. English translations are available for international review.

- [SafeTrace Completion Report Excerpt (English translation, PDF)]({{ '/assets/papers/safetrace-completion-report-en-public-excerpt.pdf' | relative_url }})
- [SafeTrace Completion Report Excerpt (Chinese original, PDF)]({{ '/assets/papers/safetrace-completion-report-zh-public-excerpt.pdf' | relative_url }})
- [SafeTrace Outstanding Completion Certificate (Chinese original)]({{ '/assets/papers/safetrace-outstanding-completion-certificate.pdf' | relative_url }})

<div class="tag-list"><span>Asset Tracking</span><span>Risk Management</span><span>JavaScript</span><span>Geofencing</span><span>IoT Prototype</span></div>
