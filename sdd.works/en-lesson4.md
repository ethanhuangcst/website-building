[vc_row][vc_column][vc_column_text css="" el_id="page-top"]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]
<div class="sdd-lesson">
<h1><span style="font-size: medium;">Rules</span></h1>
<p style="font-size: 12pt;"></p>

</div>
[/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>One of Ethan’s favorite Rules</strong></h4>
[terminal markdown]
# Rule - Incremental Delivery

## Complete one user story fully before starting the next.

## Definition of "complete"
A user story is complete when all conditions in the `DoD` rule are satisfied.

## Granularity
- **The unit of delivery is a single user story**, not a feature or epic.
- A feature (e.g. "Daily recipe") contains multiple user stories — implement them one at a time.
- Do not bundle multiple user stories into one implementation cycle, even if they seem related.

## Behavior
- Never start a new user story while the current one is unfinished.
- If you discover a dependency on another user story mid-way, implement the minimum needed to unblock the current story — do not pivot to building the dependency as a full story.
- If a user story cannot be completed due to a blocker, pause and tell me what is blocking it before moving on.
- New requirements discovered during implementation → use `/new-requirement` to capture them as new user stories, do NOT mix them into the current story.

## What this prevents
- Partially implemented features left in the codebase
- Context-switching that leaves multiple things half-done
- "I'll come back to this" code that never gets finished
- Acceptance criteria that were never clearly defined before coding started
[/terminal][/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>Exercise - Edit a Definition of Done rule</strong></h4>
<ul>
 	<li style="font-size: 12pt;"><b>With your teammates, manually edit a Definition of Done rule</b></li>
 	<li style="font-size: 12pt;"><b>Then ask AI to help improve it</b></li>
 	<li style="font-size: 12pt;"><b>Load it into your IDE</b></li>
</ul>
[terminal markdown]

# Rule - Definition of Done (DoD)

A feature must meet **all** applicable items below before it may be marked done.

## Category-1

- [ ] Criteria 1
- [ ] Criteria 2

...

## Category-2

- [ ] Criteria 1
- [ ] Criteria 2

...

## Category-3

- [ ] Criteria 1
- [ ] Criteria 2

...

## Category-4

- [ ] Criteria 1
- [ ] Criteria 2

...

## How to use this rule

**During development**

- Treat this checklist as the working guide; do not skip sections

**When claiming done**

- Check every applicable item; mark complete only when all pass
- If any item fails, keep working until it passes

**At acceptance**

- User and developer confirm the checklist together
- Record acceptance time and accepter when the project requires it

[/terminal][/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ Back to top</a></div>
[/vc_column_text][/vc_column][/vc_row][vc_row][vc_column][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][/vc_column][/vc_row]
