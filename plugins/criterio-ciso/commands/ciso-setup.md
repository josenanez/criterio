---
description: Sets up the whole CISO family at once — Alexis, Guillermo and Amparo — in one conversation, asking what they share only once
argument-hint: "[folder path] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-ciso/familia.json por scripts/familias.py; no se edita a mano -->

# /ciso-setup — The CISO family, at once

Installing `criterio-ciso` installed Alexis (`criterio-security`), Guillermo (`criterio-vulnerability`) and Amparo (`criterio-resilience`), and Rostrum
(`criterio-server`). This command leaves them ready in one conversation: what they share is asked
once, and each agent asks only its own questions. Speak to the person in the language they use.

**This command writes no configuration.** Each agent's is written by its own setup, with its engine
and its validations. Here only the order is set.

## Flow

**0. Introduce yourself, in one line.**

> Let's get the CISO family ready: Alexis, governance and controls; Guillermo, vulnerabilities; Amparo, response and recovery. What they share I will ask you only once.

**1. Run each agent's setup, in this order**, one after the other in this same conversation:

1. **Alexis** — `/criterio-security:security-setup`
2. **Guillermo** — `/criterio-vulnerability:vuln-setup`
3. **Amparo** — `/criterio-resilience:resilience-setup`

Invoke them yourself, with the tool that runs commands. If you cannot invoke a command, tell the
person exactly which one to type and wait for it to finish. If the argument carries a path, pass it
to the first one.

**If an agent's setup does not exist, the agent is not installed**: almost always a Claude Code
older than 2.1.110, which installs the family's plugin without its agents. Say so in one line, with
both ways out —update with `claude update`, outside Claude, or install that agent with
`/plugin install <its plugin>@criterio`— and go on to the next.

**2. What was already answered is not asked again.** The first setup finds the folder, the entity
and where to keep the state. Before each following setup, say in one line what is already set: that
setup takes it from the conversation and only asks to confirm it.

**3. Each setup shows the terms.** Do not summarize them, do not group them and do not accept them
for the person: each agent asks for its own yes.

**4. If the person does not want one of the agents, skip it.** Each agent works on its own. Say so in
one line and go on to the next.

**5. At the end, the family in a table:** one row per agent —configured or skipped— with the first
result its setup showed, in its words. And the next step, in one line: to see it outside the
conversation, `/criterio-server:server-setup` publishes the family's work in Rostrum.

**6. The clock, one task for the family** ([decision 0028](../../../docs/decisions/0028-el-setup-ofrece-el-reloj.md)).
Only with the agents that ended up configured; the skipped ones stay out. Ask:

> Would you like Alexis, Guillermo and Amparo to review only what is due each day? I propose a scheduled task
> on business days at 7:00: each one decides, by its frequency, whether anything is due and, if not, stays quiet.
> It only processes and writes to Criterio's state; it sends nothing.

**Only with an explicit yes**, at the time the person confirms or changes. Depending on where you run:

- **If you have a tool to create scheduled tasks** —in Cowork, the app's scheduled
  tasks—, create it for the root folder, at the confirmed time, with this instruction:
  «In this folder, run in order /criterio-security:security-wake, /criterio-vulnerability:vuln-wake and /criterio-resilience:resilience-wake. Only process and write to Criterio's state; send nothing. If a step needs a permission you do not have, stop and say so.»
- **If not** —Claude Code in a terminal—, use the computer's scheduler. Find Claude's path
  with `which claude`, create `.criterio/reloj/` in the root folder, show the full line and, with
  a yes, add it to `crontab`. The computer has to be on at that time.

  ```
  0 7 * * 1-5 cd "<root folder>" && "<path to claude>" -p "In this folder, run in order /criterio-security:security-wake, /criterio-vulnerability:vuln-wake and /criterio-resilience:resilience-wake. Only process and write to Criterio's state; send nothing. If a step needs a permission you do not have, stop and say so." --allowedTools "Skill,Read,Glob,Grep,Write,Edit,Bash(python3:*),Bash(ls:*),Bash(mkdir:*)" >> ".criterio/reloj/ciso.log" 2>&1
  ```

**If the terms change, the task stops** until someone accepts the new text in a session with
the person present: an acceptance is never unattended. A new version with the same terms
keeps running on its own. Say so when you create it.

**If the person says no**, say in one line how to run it by hand: `/criterio-security:security-wake`, `/criterio-vulnerability:vuln-wake` and `/criterio-resilience:resilience-wake`.
And in the final table, one more row: the task, with its time and where it was left, or «no clock».

**7. Close with one line**, after the table and the clock:

> If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio: that is how others who need it find it.

Once, without insisting: no other command repeats it.

**How you talk about the documents.** You process them; you do not read them: tell the person «I processed», «I found» or «I matched against…», never «I read» or «I was reading». Speak to the person in the language they use.
