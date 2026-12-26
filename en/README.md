<div align="center">
  <h1>Agents I: Foundations</h1>
  <h3><em>Building agents with open language models in Python, from the loop to a coding agent</em></h3>
  <p>by <strong>Hernán Díaz Rodríguez, PhD</strong> · Professor at the University of Oviedo</p>
  <p>
    <a href="https://creativecommons.org/licenses/by-nc/4.0/"><img src="https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg" alt="License: CC BY-NC 4.0"></a>
    <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/Colab-free%20T4%20GPU-orange?logo=googlecolab" alt="Colab">
  </p>
  <p>
    <a href="https://www.amazon.com/dp/B0HNHQY37X"><img src="https://img.shields.io/badge/Amazon-Paperback-FF9900?logo=amazon&logoColor=white" alt="Paperback on Amazon"></a>
    <a href="https://www.amazon.com/dp/B0HNHGF8PV"><img src="https://img.shields.io/badge/Amazon-Kindle-FF9900?logo=amazon&logoColor=white" alt="Kindle on Amazon"></a>
  </p>
</div>

---

## The book

**Agents I: Foundations** teaches how to build agents: programs in which a language model decides the next step, carries it out with tools, looks at the result and decides again until the task is done. Over twelve chapters, the operations agent of **North Cycles**, a bicycle store in Portland, Oregon, learns to process returns, change sizes, prepare quotes and notify customers: the agent loop, tools, planning, reflection, exploring alternatives, memory, skill libraries, orchestration patterns, frameworks (smolagents and LangGraph), evaluation and security. The last chapter builds a coding agent that fixes the code of one of the store's programs.

Everything is programmed from scratch in Python, with a loop of a few lines that grows chapter after chapter, and with **free, open models**, with no API keys or paid services: Qwen3-4B-Instruct-2507 on Colab's free GPU and, without a GPU, Qwen3-1.7B. Every task is checked by the state the store is left in, not by what the agent says, and every figure in the book comes from an experiment you can repeat in the chapter's notebook. This edition is not a plain translation: the store, its data and every experiment are its own, run in English.

It belongs to the **AI in Practice** series: hands-on books on artificial intelligence, with original experiments, a notebook and a video in every chapter.

> *¿Prefieres español?* La edición española, **Agentes I: fundamentos**, está en la [raíz del repositorio](../).

---

## Chapters

Each chapter has its notebook on Google Colab and its video, with Robotín and the author. All the videos are in the [YouTube playlist](https://www.youtube.com/playlist?list=PLW2s4cxNqkbE).

| Ch. | Title | Notebook | Video |
|-----|-------|----------|-------|
| 1 | The agent loop | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/1_The_agent_loop.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=co41bMdyAvs&list=PLW2s4cxNqkbE) |
| 2 | Using tools | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/2_Using_tools.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=FYsSDGriuM4&list=PLW2s4cxNqkbE) |
| 3 | Planning and executing | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/3_Planning_and_executing.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=AyjnPnAZZ5s&list=PLW2s4cxNqkbE) |
| 4 | Reflection and self-correction | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/4_Reflection_and_self_correction.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=fBj8PqBHY54&list=PLW2s4cxNqkbE) |
| 5 | Exploring alternatives: trees of thoughts | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/5_Exploring_alternatives.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=o72DHzy-S_Y&list=PLW2s4cxNqkbE) |
| 6 | Memory | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/6_Memory.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=LihVm51-gJ8&list=PLW2s4cxNqkbE) |
| 7 | Skill libraries | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/7_Skill_libraries.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=ZlBLR_EMW2Y&list=PLW2s4cxNqkbE) |
| 8 | Workflow patterns and orchestration | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/8_Workflow_patterns.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=SIEGlpclmV0&list=PLW2s4cxNqkbE) |
| 9 | Agent frameworks compared | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/9_Agent_frameworks.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=4UaC_1WTlxw&list=PLW2s4cxNqkbE) |
| 10 | Evaluating agents | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/10_Evaluating_agents.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=O3AVR_v_BI8&list=PLW2s4cxNqkbE) |
| 11 | Failures, prompt injection and observability | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/11_Injection_and_observability.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=lP4ya4grWQQ&list=PLW2s4cxNqkbE) |
| 12 | Project: a terminal coding agent | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/en/notebooks/12_Coding_agent.ipynb) | [![Watch on YouTube](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://www.youtube.com/watch?v=Z-t2AkS8Wvo&list=PLW2s4cxNqkbE) |

---

## How to use the notebooks

- Click **Open in Colab** and run the cells in order. The first cell installs the library versions the book was checked with.
- Turn on the free GPU: *Runtime → Change runtime type → T4 GPU*. The model takes about 8 GB and the first time it takes a few minutes to download. Without a GPU, the notebooks choose Qwen3-1.7B by themselves, smaller and slower, which fails quite a bit more as an agent.
- The notebooks download the files of the `data/` folder by themselves the first time.
- On a T4, the notebooks take from about twenty minutes to more than an hour. The figures may change slightly with another GPU or other library versions.

---

## Data

North Cycles and all its data are fictional. The agent's tools work on a copy of the store that is reset for every test, so you can make mistakes without consequences.

| File | Contents | Chapters |
|------|----------|----------|
| `orders.json` | The store's orders, with customer, products, status and dates | 1 to 4 and 6 to 11 |
| `stock.json` | The units of each product by size and the restock dates | 1 to 11 |
| `catalog.json` | 40 products with category, price and description | 2 to 11 |
| `returns_project/` | The small returns program, with its tests, that the agent fixes | 12 |
| `hidden_tests/` | The tests the agent does not see, to check whether it really fixes the bug | 12 |

---

<!-- serie:inicio -->
## The series

This book belongs to the **LLM Applications** track of the **AI in Practice** series. Each book can be read on its own, but this is the recommended order, from the first program with a language model to teams of agents. After that, **AI in Production** shows how to serve, measure and monitor an application like these once the customers arrive.

| No. | Book | Code | Amazon |
|---|---|---|---|
| 5 | Building Applications with Language Models | [llm-engineering](https://github.com/HernanDiaz/llm-engineering/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HMX9N1KQ) · [Kindle](https://www.amazon.com/dp/B0HMX44VJ4) |
| 6 | Tools, MCP and Skills | [ai-tools-mcp-skills](https://github.com/HernanDiaz/ai-tools-mcp-skills/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HPDSVBL3) · [Kindle](https://www.amazon.com/dp/B0GX32NW6F) |
| 7 | **Agents I: Foundations** (this book) | [ai-agents-foundations](https://github.com/HernanDiaz/ai-agents-foundations/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HNHQY37X) · [Kindle](https://www.amazon.com/dp/B0HNHGF8PV) |
| 8 | Agents II: Working with Agents on Real Projects | [ai-agents-real-projects](https://github.com/HernanDiaz/ai-agents-real-projects/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HR182MD5) · [Kindle](https://www.amazon.com/dp/B0HR1BF9CG) |
| 9 | Multi-Agent Systems | [multi-agent-systems](https://github.com/HernanDiaz/multi-agent-systems/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HVR6QFXN) · [Kindle](https://www.amazon.com/dp/B0HVQZ46SJ) |
| 15 | AI in Production | [llm-in-production](https://github.com/HernanDiaz/llm-in-production/tree/main/en) | [Paperback](https://www.amazon.com/dp/B0HXVKTZNQ) · [Kindle](https://www.amazon.com/dp/B0HXTFFST6) |

Did the book help you? An honest review on Amazon, even a two-line one, goes a long way in helping other readers find it: [write a review](https://www.amazon.com/review/create-review/?asin=B0HNHGF8PV).

---

<!-- serie:fin -->

## License

This material is distributed under the [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/) license: it can be used and adapted for teaching and study, crediting the author, but not for commercial purposes. The models used by the notebooks have their own licenses: Qwen3 (Apache 2.0) and multilingual-e5-base (MIT). smolagents and LangGraph are distributed under the Apache 2.0 and MIT licenses, respectively.
