<a href="https://github.com/nickaqmal02">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nickaqmal02/nickaqmal02/master/dark_mode.svg">
    <img alt="Nik Abdul Aqmal — Computer Science @ UPNM. NeoFetch-style card with the Neovim logo, live GitHub stats, and current work: Sentiri (NLP for autism therapy centres), ApexAgent (macOS voice agent in Swift), and AwaseFin (bank reconciliation that never guesses)." src="https://raw.githubusercontent.com/nickaqmal02/nickaqmal02/master/light_mode.svg">
  </picture>
</a>

<p align="center">
  <a href="https://neovim.io"><img src="https://github.com/neovim.png" width="40" alt="Neovim"></a><br>
  <sub>Sponsored Neovim</sub>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&pause=1200&color=2F81F7&center=true&vCenter=true&width=720&lines=Fine-tuned+XLM-R+on+1%2C104+unique+labelled+Malay+messages;Found+a+60%25+test+leak%2C+fixed+it%2C+re-ran+4+transformers;Matched+473+of+474+payments+with+0+wrong+(made-up+data);Ran+17+experiments+on+my+own+RAG+chatbot;Built+a+local-first+macOS+voice+agent+in+pure+Swift;Took+my+agent+from+5%2F24+to+24%2F24+tasks+with+a+tool+loop" alt="Fine-tuned XLM-R on 1,104 unique labelled Malay messages · Found a 60% test leak, fixed it, re-ran 4 transformers · Matched 473 of 474 payments with 0 wrong on made-up data · Ran 17 experiments on my own RAG chatbot · Built a local-first macOS voice agent in pure Swift · Took my agent from 5/24 to 24/24 tasks with a tool loop">
</p>

### Final-year Computer Science @ UPNM · applied NLP & ML · backend engineering

I build models that survive evaluation and backends that people actually use.
Email: **nikabdulaqmal@gmail.com** ·
[🔬 Experiment notebooks](https://d2pa8p77v7bkd2.cloudfront.net/index.html) ·
[📄 Résumé (PDF)](https://raw.githubusercontent.com/nickaqmal02/nickaqmal02/master/nik_resume.pdf)

<table align="center">
  <tr>
    <td align="center" width="20%"><b>0.886</b><br>negative recall</td>
    <td align="center" width="20%"><b>1,104</b><br>unique labelled msgs</td>
    <td align="center" width="20%"><b>77</b><br>published experiments</td>
    <td align="center" width="20%"><b>1,400+</b><br>journal lines</td>
    <td align="center" width="20%"><b>3.78</b><br>CGPA · Dean's List</td>
  </tr>
</table>

<details>
<summary><b>Résumé preview</b></summary>
<br>

![Résumé preview](nik_resume_preview.gif)

</details>

---

## ⚙️ How I work

- **Measure before believing.** Every model choice gets a held-out benchmark — including the ones that prove me wrong ([my first results were inflated by a data leak](#-model-evaluation--xlm-r-vs-mbert-vs-indobert-vs-distilbert)).
- **The LLM proposes, code verifies.** Agents never commit an action (a booking, a tool call) until deterministic Python has checked it.
- **Privacy is a pipeline stage, not a policy.** PII is stripped before any text reaches a model.
- **Online and offline paths.** Every stage of my voice agent has a local fallback, so it degrades instead of dying.
- **Least privilege by default.** Cloud credentials get only the actions they need, and I test the denials, not just the happy path.
- **Infrastructure is written down.** Kubernetes manifests and a rebuild runbook live next to the code, so an idle cluster gets deleted instead of billing overnight.
- **Automate the boring parts.** This profile card rebuilds itself nightly from the GitHub API via Actions.

## 🔬 How I run an experiment

My experiments go into public notebooks, including the results that went against me: **77 experiments across 7 projects**.

1. **Ask one question.** Each experiment has a plain question as its title, such as "Is the reranker worth keeping?"
2. **Set the rule first.** For the main decisions, what counts as a pass is fixed before I see the result.
3. **Change one thing at a time,** and keep a separate set of questions for the final test.
4. **Test the scoring too.** I mix in items with known answers. When my own rating got only 9 of 18 of them right, I threw that rating away.
5. **Write down the decision and its limits.** "No clear difference" is a result, and it usually means keeping the simpler option.

| Notebook | Question it answers | Experiments |
|---|---|---|
| [**AwaseFin**](https://d2pa8p77v7bkd2.cloudfront.net/awasefin/performance_study.html) | Can payments be matched to a bank statement without guessing? | 7 |
| [**Sentiri RAG**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-rag/performance_study.html) | Can parents trust the chatbot's answers? | 17 |
| [**Sentiri Models**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-models/performance_study.html) | Which models should read the messages? | 11 |
| [**ApexAgent**](https://d2pa8p77v7bkd2.cloudfront.net/apexagent/performance_study.html) | Is the voice agent fast, accurate and safe? | 18 |
| [**AeroCare**](https://d2pa8p77v7bkd2.cloudfront.net/performance_study.html) | Can an AI report be stopped from clearing an unsafe aircraft? | 14 |
| [**KaizeClean**](https://d2pa8p77v7bkd2.cloudfront.net/kaizeclean/performance_study.html) | Can a model name a stain from a photo? | 6 |
| [**KaizeNotch**](https://d2pa8p77v7bkd2.cloudfront.net/kaizenotch/performance_study.html) | Is it quick enough for daily use? | 4 |

[**Browse all the notebooks →**](https://d2pa8p77v7bkd2.cloudfront.net/index.html)

## 🛠 Stack

<p align="center"><sub>Everything here is in something I've built. 🎧</sub></p>

<p align="center">
  <a href="https://nickaqmal02.github.io/nickaqmal02/">
    <img src="skills_globe.svg" width="800" alt="A spinning globe of the tools I use: Python, PyTorch, Django, FastAPI, PostgreSQL, Swift, Rust, TypeScript, React, AWS, Docker, Kubernetes, Neovim and more.">
  </a><br>
  <a href="https://nickaqmal02.github.io/nickaqmal02/"><b>🖱 Drag the globe and hover the icons →</b></a>
</p>

<details>
<summary><b>See them as a list</b></summary>
<br>

<table align="center">
  <tr>
    <td><b>🧠 AI & data</b></td>
    <td><img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,matlab" height="40" alt="py, pytorch, sklearn, matlab"><br><sub>Transformers · LangChain · ChromaDB · BERTopic · Ollama · Amazon Bedrock</sub></td>
  </tr>
  <tr>
    <td><b>⚙️ Backend</b></td>
    <td><img src="https://skillicons.dev/icons?i=django,fastapi,laravel,postgres,sqlite,redis" height="40" alt="django, fastapi, laravel, postgres, sqlite, redis"><br><sub>Celery · REST APIs</sub></td>
  </tr>
  <tr>
    <td><b>🎨 Apps & front end</b></td>
    <td><img src="https://skillicons.dev/icons?i=swift,rust,tauri,js,ts,react,tailwind" height="40" alt="swift, rust, tauri, js, ts, react, tailwind"><br><sub>SwiftUI</sub></td>
  </tr>
  <tr>
    <td><b>☁️ Cloud & DevOps</b></td>
    <td><img src="https://skillicons.dev/icons?i=aws,dynamodb,docker,kubernetes,githubactions" height="40" alt="aws, dynamodb, docker, kubernetes, githubactions"><br><sub>Lambda · S3 · CloudFront · IAM · EKS · ECR</sub></td>
  </tr>
  <tr>
    <td><b>🛠 Daily tools</b></td>
    <td><img src="https://skillicons.dev/icons?i=neovim,linux,bash,git,github,postman" height="40" alt="neovim, linux, bash, git, github, postman"><br><sub>Quarto · Jupyter</sub></td>
  </tr>
</table>

</details>

---

<img src="koi/koi.gif?v=5" width="800" alt="koi" align="center">

## 📌 Portfolio

### 🧾 AwaseFin — bank reconciliation that never guesses
`Python` · `FastAPI` · `PostgreSQL` · `SQL` · `React` · `TypeScript` · `Ollama` · `Docker`

A company's payment records rarely look like its bank statement. AwaseFin matches the easy lines and **holds every doubtful one for a person, with a reason**.

- **Four stages, cheapest first** — exact match, then dates and sums, then short company names, then a local LLM (gpt-oss:20b) only when a person asks.
- **Code has the last word** — every suggestion must pass checks on amount, direction, date and single use. The AI alone made 5 wrong matches on 40 harder pairs, and 0 when a name check in code also had to agree.
- **No double matching** — each decision is saved in one PostgreSQL transaction, and a unique rule stops a bank line from being used twice.
- **Result** — on two made-up test sets, scored once after the rules were locked: **473 of 474** true pairs matched, **0 wrong**, 11.1% of lines held for a person.
- **Limits:** all the data is made up, so real bank files will be harder. It runs on my Mac and has no login yet; the move to AWS is still a plan.
- **AI help:** I wrote the first matching query and made the choices. Much of the other code was written with an AI assistant, then tested and scored.

[**System design →**](https://d2pa8p77v7bkd2.cloudfront.net/awasefin/system_design.html) · [**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/awasefin/performance_study.html) · [**PDF →**](https://d2pa8p77v7bkd2.cloudfront.net/awasefin/awasefin.pdf)

---

### 🧠 Sentiri — Autism therapy chat analyzer
`Python` · `Django 6` · `PyTorch` · `PostgreSQL` · `ChromaDB` · `LangChain` · `Celery`

Clinical platform for autism therapy centres: imports WhatsApp exports, links messages to clients, and turns them into sentiment, topics, and grounded answers.

- **Sentiment** — XLM-RoBERTa fine-tuned on Malay / code-switched therapy messages (1,104 unique after de-duplication).
- **Topics** — BERTopic (UMAP → HDBSCAN → c-TF-IDF) with Sastrawi stemming, resolving to 5 supervisor-confirmed themes across 266 analysed messages.
- **RAG assistant** — multilingual e5-base → ChromaDB → answer from the best 5 passages of the treatment documents. My own tests replaced the first embedding model and removed the reranker ([see below](#-rag-evaluation--can-parents-trust-the-chatbot)).
- **Booking agent** — LangChain + GLM-5.3 with Redis memory; the LLM proposes, Python verifies availability, only then is it confirmed.
- **Privacy** — a PII wall strips 54 client/therapist name tokens before any text reaches a model.
- **Ops** — Celery Beat reminders, role-based dashboards (admin / therapist / doctor / client), DSM-5 specifier approval workflow.

[**System design →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri/system_design.html)

---

### 💬 RAG evaluation — can parents trust the chatbot?
`Python` · `Jupyter` · `Quarto` · `Amazon Bedrock` · `Groq`

Seventeen experiments on Sentiri's chatbot, from the search to the whole app. **The verdict: not on its own yet.**

| What I tested | What I found | What I did |
|---|---|---|
| Embedding model | e5-base found the right text for 21 of 21 questions, and the app's model for 18 of 21 | Switched to e5-base |
| Reranker | The one in the app cut the ranking score (MRR@5) from 0.92 to 0.56 | Removed it |
| My own scoring | 34 of 34 answers looked faithful. Checked claim by claim, it was **at most 23 of 34** | Reported the lower number |
| AI judges | Caught all 34 planted errors, but also rejected 44% to 62% of the answers I had accepted | Didn't let them set the score |
| Language model | Something unsupported in 19 of 30 answers with the old model, and 2 of 30 with the new one | Changed it in the new version |
| Risky questions | Only 3 of 15 handled safely | Added a safety step, which then caught 40 of 40 new urgent messages |

- **Limits:** there are only five short documents, and AI raters scored the newest results. A clinician still has to approve the safety texts, so the new version isn't live.
- **AI help:** Claude helped with the design, code and writing, and drafted the questions and pass rules. The page says who rated what.

[**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-rag/performance_study.html) · [**Final verdict →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-rag/performance_study.html#sec-verdict) · [**PDF →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-rag/sentiri-rag.pdf)

---

### 📊 Model evaluation — XLM-R vs mBERT vs IndoBERT vs DistilBERT
`PyTorch` · `Hugging Face` · `Quarto` · `Jupyter`

My project shipped XLM-R because "it handles Malay natively." That is a hypothesis, so I tested it on 221 held-out messages, after removing duplicates that had put 60% of the old test texts into training.

| Model | Accuracy | Macro-F1 | Negative recall | Params |
|---|---|---|---|---|
| **XLM-R** | **0.824** | **0.773** | **0.886** | 278M |
| IndoBERT | 0.824 | 0.748 | 0.818 | 124M |
| mBERT | 0.765 | 0.670 | 0.773 | 178M |
| DistilBERT | 0.751 | 0.668 | 0.705 | 135M |

- The leak mattered: an earlier split had mBERT ahead, and that result did not survive de-duplication.
- XLM-R's lead on negative recall over IndoBERT is 39 vs 36 of 44 messages, so it is small and could be chance.
- Code-switched (rojak) messages are harder: XLM-R scores **0.769** on them (39 messages) vs **0.835** on Malay-only.
- Topics, on 120 test messages with one rater: keywords + BERTopic 65% accurate, a local LLM 79%.

[**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-models/performance_study.html) · [**Topic experiments →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-models/topic_optimisation.html) · [**PDF →**](https://d2pa8p77v7bkd2.cloudfront.net/sentiri-models/sentiri-models.pdf)

---

### 🎙 ApexAgent — macOS voice agent in pure Swift
`Swift` · `SwiftUI` · `DeepSeek` · `Ollama` · `Deepgram`

Jarvis, but local. Voice in → intent → tool execution → voice out, with an online *and* offline path at every stage: Deepgram / Apple Speech, DeepSeek API / local Qwen3 8B, Aura-2 / `AVSpeechSynthesizer`. No Xcode project — Swift Package Manager from the terminal.

- **Agent loop** — the model picks one guarded tool per step, reads the result, and decides the next (max 5 steps, stuck detection). On a 12-task eval the single-call baseline finished **5/24 tasks (21/44 steps)** because replies promised steps that never ran; the loop finishes **24/24 (44/44)**, and wrong-tool calls fell from **4.8% to 0%**.
- **Fixed from the traces** — a speech pause after "and" split one command in two; unfinished commands are now held up to 2.5 s, with tests.
- **Still in progress** — in the later whole-agent test, 2 of 92 requests would still have run a wrong action. My limit is zero.

[**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/apexagent/performance_study.html) · [**System design →**](https://d2pa8p77v7bkd2.cloudfront.net/apexagent/apexagentdesign.html)

---

### ✈️ AI Aircraft Maintenance Analytics Platform
`Python` · `FastAPI` · `pandas` · `Amazon Bedrock` · `React` · `Docker` · `Kubernetes (EKS)`

Upload an aircraft maintenance log (Excel) and get an engineering summary plus an AI maintenance report.

- **Analytics** — pandas compares each aircraft's latest readings with its previous 10 records (change % and trend direction).
- **AI report** — Amazon Bedrock (Nova 2 Lite, Converse API) reads the analytics alongside the aircraft maintenance manual and returns structured JSON to a React dashboard.
- **Deployment** — multi-arch Docker images (amd64/arm64) in Amazon ECR, running on Amazon EKS behind public Network Load Balancers, with Kubernetes manifests and a rebuild runbook so the cluster can be deleted when idle.
- **Safety check** — the AI alone cleared 4 of 5 unsafe aircraft, so plain code now checks the manual's limits and the stricter decision wins. In the last round, 0 of 60 unsafe aircraft were cleared. All the data is made up, so it isn't for real use.

[**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/performance_study.html) · [**System design →**](https://d2pa8p77v7bkd2.cloudfront.net/system_design.html)

---

### ⏱ KaizeNotch — focus timer and habit tracker
`Swift` · `Rust` · `Tauri` · `AWS Lambda / DynamoDB / S3 / CloudFront`

A timer that lives in the MacBook notch, and in a small pill at the top of the screen on Windows. It works offline and keeps its data in plain files; sharing a report is optional and runs on AWS without servers.

- **Measured** — moving the report to the background cut the freeze from about 240 ms to 33 ms with a long history.
- **Android** — a beta, tested in the emulator and not yet on a real phone.

[**System design →**](https://d2pa8p77v7bkd2.cloudfront.net/kaizenotch/system_design.html) · [**Read the notebook →**](https://d2pa8p77v7bkd2.cloudfront.net/kaizenotch/performance_study.html) · [**Mac app →**](https://github.com/nickaqmal02/KaizeNotch-Mac) · [**Windows app →**](https://github.com/nickaqmal02/KaizeNotch) · [**Android beta →**](https://github.com/nickaqmal02/KaizeNotch-Android-Releases)

---

### 🔎 PersonalRAG — a second brain in the terminal
`Python` · `Textual` · `Groq` · vector search

Personal retrieval-augmented agent with a real TUI: ingest PDFs, semantic search, cited answers with source tracking, persistent local embeddings. Where I learned retrieval quality — not prompt wording — decides whether RAG works.

[**Repository →**](https://github.com/nickaqmal02/PersonalRAG)

---

## 🧰 Also on GitHub

<details>
<summary>10 more projects — e-commerce, data analysis, image processing, learning tracks</summary>
<br>

| Project | What it is | Stack |
|---|---|---|
| [django_ecommerce_stripe](https://github.com/nickaqmal02/django_ecommerce_stripe) | E-commerce with payments and order state | Django, Stripe |
| [studentperformanceanalysis](https://github.com/nickaqmal02/studentperformanceanalysis) | Exploratory analysis + modelling notebook | Python, pandas |
| [diet-optimizer](https://github.com/nickaqmal02/diet-optimizer) | Constraint-based meal planning | Laravel, Blade |
| [fuzzylogicvisualization](https://github.com/nickaqmal02/fuzzylogicvisualization) | Interactive fuzzy-inference explainer | HTML, JS |
| [DIGITALIMAGEPROCESSING](https://github.com/nickaqmal02/DIGITALIMAGEPROCESSING) | Coursework: filters, transforms, feature work | Python |
| [notesprojectcli](https://github.com/nickaqmal02/notesprojectcli) | CLI notes app | Python |
| [fullstackapplication](https://github.com/nickaqmal02/fullstackapplication) · [javascriptlearningjourney](https://github.com/nickaqmal02/javascriptlearningjourney) · [first_rust_program](https://github.com/nickaqmal02/first_rust_program) | Learning tracks kept public on purpose | Full-stack · JS · Rust |
| [RAGLearning](https://github.com/nickaqmal02/RAGLearning) | RAG bootcamp notes and experiments | Python |

</details>

---

## 🎓 Education & awards

| | |
|---|---|
| **B.Sc. Computer Science (Honours)** | National Defence University of Malaysia (UPNM) · CGPA **3.78** |
| **STPM** | Science stream · 3.92 |
| **Awards** | Dean's List · First Class Award, UPNM |
| **Certifications** | MATLAB Fundamentals & Machine Learning · Django & REST APIs · Full-stack (Tailwind, JS, PostgreSQL) |
| **Currently learning** | CI/CD (GitHub Actions → ECR → EKS with OIDC), AWS serverless (Lambda, API Gateway, DynamoDB), infrastructure as code (CloudFormation) |

---

## 📈 Consistency

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=nickaqmal02&hide_border=true&theme=dark&background=00000000">
    <img alt="GitHub contribution streak for nickaqmal02" src="https://streak-stats.demolab.com?user=nickaqmal02&hide_border=true&theme=default&background=00000000">
  </picture>
</p>

---

> I'd rather understand a pipeline than copy one. My engineering journal for Sentiri has 1,400+ lines of
> bugs, wrong hypotheses, and the reasoning that fixed them. The [notebooks](https://d2pa8p77v7bkd2.cloudfront.net/index.html) are the part you can read.

<!--
  The card above is generated, not hand-edited:
    make_logo.py   Neovim logo PNG -> ascii_logo.json   (Pillow only)
    build_svg.py   layout -> light_mode.svg + dark_mode.svg
    today.py       live GitHub stats -> SVG text nodes
    .github/workflows/build.yaml -> runs today.py nightly and on push

  Older long-form profile: profile-readme-v1.md
-->
