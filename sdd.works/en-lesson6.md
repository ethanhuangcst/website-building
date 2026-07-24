[vc_row][vc_column][vc_column_text css="" el_id="page-top"]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]
<div class="sdd-lesson">
<h1><span style="font-size: medium;">Workflow</span></h1>
<p style="font-size: 12pt;"></p>

</div>
[/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>Exercise - Based on the steps from the previous exercise:</strong></h4>
<ol>
 	<li style="font-size: 12pt;"><b>Write the Functional Spec</b></li>
 	<li style="font-size: 12pt;"><b>Write detailed requirements / user story map</b></li>
 	<li style="font-size: 12pt;"><b>UI design and build an interface prototype</b></li>
 	<li style="font-size: 12pt;"><b>Review the prototype; give feedback so AI can adjust the feature docs</b></li>
 	<li style="font-size: 12pt;"><b>Define the test strategy and DoD</b></li>
 	<li style="font-size: 12pt;"><b>Complete technical design per component</b></li>
 	<li style="font-size: 12pt;"><b>Plan MVP development batches</b></li>
 	<li style="font-size: 12pt;"><b>Complete feature development</b></li>
 	<li style="font-size: 12pt;"><b>Retrospective</b></li>
</ol>
<h4 style="font-size: 12pt;"><strong>Write a workflow definition file for new feature development: new-feature.md</strong></h4>
[terminal markdown]

---
name: new-requirement
description: SDD workflow for implementing a new feature — guides through spec writing, TDD development, and DoD validation
triggers:
- User says "开发新功能", "新需求", "implement feature", "add feature"
- User invokes /new-requirement
- User starts a new feature development task
---

# New Requirement Workflow

Implement a new feature using the SDD (Spec-Driven Development) process.

## Step 0: Determine feature type and scope

Before starting, clarify:
- Is this a **brand-new feature**, or a **sub-feature / user story of an existing feature**?
- What is the feature name? (used for folder / file naming)
- **List all user stories under this feature** — confirm with the user before continuing

**Brand-new feature**: create `specs/../feature-stories.md`
**Sub-feature / user story**: update the existing `specs/../parent-feature-stories.md`

&gt; Per the `Incremental Delivery` rule: **implement one user story at a time**.
&gt; After listing all user stories, ask the user: "Which user story should we start with?"

## Step 1: Write the requirements specification
Based on the Business Requirement Document (BRD) xxx-brd.md, write more concrete requirements.
### **Starting a blank project from scratch**:
```
# Analyze the product business requirements (specs/.../xxx-brd.md), write the requirements spec into specs/.../xxx-function-spec.md
## Part 1: At the top of the document, list a Product Backlog table:
- Index (natural sequence)
- Feature ID: module abbreviation + feature number, e.g. the first feature under Account Management can be ACCT-01
- Component (app / MCP / agent / RAG; if a feature uses both app and MCP, split it into two features)
- Feature name
- Feature summary
- Link to the user story map (stories.md, to be filled later)
- "MVP batch": which MVP batch to build in; default TBD
- Status (ToDo / Done)
## Part 2: Write the requirements for each feature in order
## Granularity: keep it moderate; leave details for the later user story map
- Examples of appropriate granularity:
Register account
Reset account
Look up a Pokémon card from an uploaded photo

```
### **Adding a feature to an in-progress project**:
Append the new feature information at the corresponding place in the existing specs/.../xxx-function-spec.md

## Next steps...

[/terminal][/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ Back to top</a></div>
[/vc_column_text][/vc_column][/vc_row][vc_row][vc_column][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][/vc_column][/vc_row]
