---
theme:
  path: ../../.presenterm/theme.yaml
  override:
    footer:
      style: template
      right: "{current_slide} / {total_slides}"
options:
  list_item_newlines: 2
---


Build Your Own Tools
====================

<!-- alignment: center -->

*a.k.a. the final project*

To follow along, clone the course repo:

```bash
git clone https://github.com/dsc-courses/dsc190-tools-2026-fa.git
```

---

<!-- new_lines: 4 -->
<!-- alignment: center -->

![image:w:70%](../COMMON/logo.png)

**<span class="term">Build Your Own Tools</span>**

(a.k.a. the Final Project)


Build Your Own Tools
====================

- This quarter, we've seen many tools of the trade.
    - Unix, git, uv, docker, etc.
- Use these tools!
- But also, **build tools of your own**.
<!-- pause -->
- (or, configure existing tools to your liking)

Why?
====

- **Reason 1**: Customization.
- Your work is unique to you.
- Your *workflows* are unique, too.
- General purpose tools are one-size-fits-all.
- A custom-built tool can solve a problem only you have, or be more comfortable to use.

Why?
====

- **Reason 2**: You'll learn a lot.
- Building your own tools is a low-stakes learning opportunity.
- It is self-motivating: you'll see the direct benefit of improving your tools.

Why?
====

- **Reason 3**: It's easier than ever.
- The cost/benefit ratio is *very* favorable.

---

<!-- alignment: center -->

![image:w:60%](images/is-it-worth-the-time.png)

Source: xkcd #1205, "Is It Worth the Time?" by Randall Munroe (https://xkcd.com/1205/), CC BY-NC 2.5.

<span class="bad">**Why Not?**</span>
=====================================

- It's easy to spend more time working on your tools than doing "real work".
    - Example: my vim configuration is about 12,000 lines of code.

The Final Project
=================

- This quarter's final project is to build a custom tool.
    - Full instructions are in the course repo.
    - Using an agent is heavily encouraged, but not required.
- It can be any one of:
    1. A Python command line app.
    2. A web app.
    3. An *agentic development environment*.

---

<!-- new_lines: 4 -->
<!-- alignment: center -->

![image:w:70%](../COMMON/logo.png)

**<span class="term">Option 1: Build a CLI App</span>**

Custom Command Line Apps
========================

- Build a custom command line app to make working in the shell more efficient.
- <span class="good">**Good Example**</span>: take JSON attendance files and generate a PDF attendance report.
- <span class="bad">**Bad Example**</span>: a workout logger (better as a web or iOS/Android app).

Tips
====

- Command line applications don't have to be boring.
- Python packages like *rich* make it easy to build colorful, interactive terminal apps.

<!-- alignment: center -->

![image:w:90%](images/rich-features.png)

My Own Examples
===============

- **removesoln**: strips the solutions out of LaTeX homework files to make the student version.
- **autogradescope**: a pytest-based framework for building Gradescope autograders with friendly error messages.
- **practicebank**: builds a website of practice problems from a folder of problem files.

My Own Examples: automata
=========================

- **automata**: generates a course website from annotated course materials.

<!-- alignment: center -->

![image:w:80%](images/automata-dsc40b-schedule.png)

Ideas
=====

- **new-quarter**: archives the directories for last quarter's classes and creates new ones for this quarter
- **hw-status**: scans your homework folders for TODO files and summarizes what is left to do for each assignment

Project
=======

- For the final project, you'll need to package your app using *uv*.
    - e.g., with a `pyproject.toml`

---

<!-- new_lines: 4 -->
<!-- alignment: center -->

![image:w:70%](../COMMON/logo.png)

**<span class="term">Option 2: Build a Web App</span>**

Custom Web App
==============

- Build a web app when you want a graphical interface, or when you want to allow others to use your tool.
- Remember, web apps can either run in the user's browser (in JavaScript) or on a server (in Python, etc.).
    - Favor running in the user's browser when possible.


My Own Examples: househunt
==========================

- "Collaborative Zillow": my wife and I rated our favorite houses, and the app showed us which ones we agreed on.

<!-- alignment: center -->

![image:w:80%](images/househunt-web.png)

My Own Examples: seat-planner
=============================

- Used to plan the seating arrangement for our wedding.
- Optimized according to cost function, constraints.

<!-- alignment: center -->

![image:w:80%](images/seat-planner.png)

My Own Examples: Live Q&A
=========================

- Used to ask questions and take attendance in lecture.
- Built with FastAPI.

<!-- alignment: center -->

![image:w:90%](images/live-qa.png)

My Own Examples: shop-planner
=============================

- Plan the layout of my garage workshop.
- Runs entirely in the browser, no server needed.

<!-- alignment: center -->

![image:w:85%](images/shop-planner.png)

Ideas
=====

- **quarter-planner**: drag courses into quarters until graduation, checking prerequisites and major requirements as you go
- **grade-what-if**: sliders for your remaining assignments and exams that show your final course grade as you move them

---

<!-- new_lines: 4 -->
<!-- alignment: center -->

![image:w:70%](../COMMON/logo.png)

**<span class="term">Option 3: Build an *Agentic Development Environment*</span>**

2026
====

- The way we program computers changed more in 2026 than any other year in history.

Before
======

- To program, you needed:
    - A text editor: vim, emacs, etc.
    - Various development tools: a compiler, version control system, a debugger, type checker, test runner, etc.
    - A way to see the result: a terminal, a browser, a PDF viewer, etc.
- The interface to this collection of tools was your <span class="term">**development environment.**</span>

The Shell as a Development Environment
======================================

- The shell is a development environment.
- The tools are used "directly" through their CLI.
    - e.g., to use git, you use the `git` command in the shell.
- Working this way forced you to know your tools well.
- Highly customizable!


How I Used to Work
==================

- Neovim, a terminal compiling my dissertation, and a PDF viewer.

<!-- alignment: center -->

![image:w:95%](images/old-setup.png)


Integrated Development Environments
===================================

- Over time, people developed <span class="term">**Integrated Development
  Environments**</span> (IDEs) that bring the tools into a single GUI.
    - e.g., VS Code, PyCharm, etc.
- The tools are used "indirectly" through a graphical interface built on top of them.
    - e.g., to use git, you click buttons in the IDE instead of typing `git` commands.
- Working this way is convenient, but you are separated from your tools.
- Not always as customizable.

VS Code
=======

<!-- alignment: center -->

![image:w:95%](images/vscode.png)

Then Came Agents
================

- At first, coding agents were secondary to the text editor.

<!-- alignment: center -->

![image:w:95%](images/old-setup-claude.png)

Then Came (Good) Agents
=======================

- Now, however, I *primarily* interact with the agents, and only secondarily with the text editor.
- In fact, I am usually interacting with several agents at once:
    - E.g., one is working on the autograder for DSC 190, one is updating the syllabus for DSC 40B, another is helping find a bug in my course software.
- There is a need for a new kind of interface: an <span class="term">**agentic development environment**</span>.


Agentic Development Environments
================================

- An <span class="term">**agentic development environment**</span> (ADE) is a development environment built around agents.
    - You mainly talk to agents; they edit files, run commands, and drive the tools.
    - The editor, terminal, browser, etc., are still there, but mostly for *reviewing* the agents' work.
    - Usually built to run several agents at once and keep track of their progress.

Examples
========

- **Cursor**: a VS Code fork with an agent-first mode.
- **Google Antigravity**: an IDE with a "manager" view for many agents.
- **Warp**: a terminal that calls itself an "agentic development environment."
- **Conductor**: runs several Claude Code agents side by side, each in its own git worktree.

You Can Build Your Own
======================

- You can build your own ADE.
- Desiderata:
    - Integrates with your existing tools (git, uv, docker, etc.).
    - Can be modified and controlled by agents.
    - Optimized for your work and your machine.

Demo: JADE
==========

<!-- alignment: center -->

![image:w:95%](images/jade.png)


---

📡 Signals: [free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
