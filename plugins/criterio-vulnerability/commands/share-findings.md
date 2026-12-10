---
description: Builds a data-free summary of what this agent ran in this folder and asks whether you want to share it; nothing is sent
argument-hint: "empty"
allowed-tools: Read, Bash(python3:*)
---

# /share-findings — Share findings, always asking

> **How to work without asking permission at each step:** the script is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compartir.py" …`, one action per call, with no `cd`, no `&&` and no pipes. **And no parallel subagents:** everything happens in this same conversation.

> **Nothing is sent.** This command does not publish, upload or send anything anywhere. It builds a summary, shows it to you and, if you say yes, gives you a link that you open yourself (decision 0025).

> Speak to the person in the language they use.

## Flow

**1. The summary.** The code builds it from the local trail of this agent's runs, in `.criterio/corridas/`, and only with fields that do not come from your documents: the plugin and its version, each command with how many times it ran and its median duration, and each signal by its code with how many times it came up. It carries no names, IDs, figures, paths or the text of any report.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compartir.py" resumen
```

Show it **as is and in full**. Do not summarize it, add data to it or rewrite it.

**2. The question, always.** After the summary, a single line: "Do you want to share this summary to improve the product?", in the person's language. Wait for the answer. **Without an explicit yes, the command ends there** and saves nothing.

**3. With a yes, the link.**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compartir.py" enlace
```

Show the link as is and say in one line that it opens the repository's finding template with the summary already written: the person adds in their own words what they found or did not find, checks that there is no client data, and decides whether to publish it. Do not open the link for them or send it anywhere.
