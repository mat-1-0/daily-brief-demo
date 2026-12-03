# Daily Brief (sample issue) · Wednesday 2 December 2026

*I read 209 stories from 24 sources in the last 30 hours. Prices are Tuesday's close. Phys.org and the Hacker News agents feed failed again.*

**The 30-second version:** Warren Buffett has died at 96. Jensen Huang spent around 12 hours being questioned under oath and, lawmakers say, admitted that some Nvidia AI chips were diverted to China. Amazon released Ergo, a huge open-weights model, at re:Invent.

---

## 🔁 Everyone's talking about

**1. Warren Buffett dies at 96** · *Hacker News (1,452 points), WSJ via Techmeme, FT, CNBC*
The former Berkshire Hathaway chief and the most famous investor of his era has died. The WSJ recalls that he avoided tech stocks for decades, then approved a $1bn bet on Apple in 2016 that Berkshire built into a stake worth more than $175bn by late 2023. Berkshire posted a statement on its website.
*Why it matters:* his rules of thumb (buy good businesses at fair prices, hold for a long time, keep costs low) underpin the index-fund approach. Watch for any change at Berkshire, which the FT calls the end of an era.
[WSJ via Techmeme](https://www.techmeme.com/261201/p57#a261201p57) · [FT](https://www.ft.com/content/f46c6435-365c-41e3-866e-84f205931184) · [Berkshire statement (PDF)](https://berkshirehathaway.com/dec0126.pdf)

**2. Huang's 12 hours under oath** · *Bloomberg, Axios, CNBC, Washington Sun via Techmeme, Ars Technica, The Verge, MarketWatch*
In more than 11 hours of closed-door questioning on Tuesday, Rep. Greg Meeks says Huang admitted that some Nvidia AI chips were diverted to China, reversing years of denials. Rep. Ro Khanna says Huang told them JD Vance called Nvidia's board to push for his reinstatement. Huang said he didn't believe he gave secret information to Alice Huang or that she was a spy, and that the government never warned him. House Foreign Affairs chair Brian Mast accused him of "willful blindness", and lawmakers said they were unsatisfied. Commerce Secretary Howard Lutnick's Senate appearance on Nvidia is on and off: a White House official says he will testify, while Sen. John Kennedy says he is "no longer willing".
*Why it matters:* an admission of diversion makes tighter export controls more likely. Even so, NVDA rose 2.7%, and MarketWatch says Huang's reassuring comments lifted neocloud stocks such as CoreWeave and Nebius.
[Meeks via Techmeme](https://www.techmeme.com/261201/p63#a261201p63) · [Ars Technica](https://arstechnica.com/tech-policy/2026/12/jensen-huang-doesnt-think-he-gave-secret-info-) · [The Verge](https://www.theverge.com/policy/1048479/nvidia-ceo-jensen-huang-capitol-hill)

**3. The encryption paper, read properly** · *Ars Technica, The Verge, WSJ, argmin (540 points), FT*
With the paper out, Ars sums up the mood as "Is that all there is?": the weekend's fears of a practical break were "unwarranted", stoked by hyperbolic headlines. The WSJ is more cautious, saying it suggests some next-generation protections are less robust than believed. The Lloyds chief executive told the FT that banks must bring forward their move to quantum-safe encryption from the 2030s.
*Why it matters:* nothing in use is broken, but the episode has pushed banks to speed up upgrades they had planned for later.
[Ars Technica](https://arstechnica.com/security/2026/12/forget-the-hyperbole-heres-what-anthropics-encryp) · [Cryptopocalypse (argmin)](https://www.argmin.net/p/cryptopocalypse) · [Lloyds (FT)](https://www.ft.com/content/7cc65862-fb6b-4a59-9339-d8f97303ce74)

**4. Amazon's big re:Invent day** · *Hacker News (1,208 points), Latent Space, CNBC, Bloomberg, The New Stack*
Amazon released Ergo, an open-weights model with 1.1 trillion parameters, 55 billion used per token and up to a million tokens of context, which Latent Space calls the new US open-weights leader. It also announced AI-native Quick Docs, Sheets and Slides to take on Microsoft, plans to sell its own AI chips to other companies, and a move of its analytics tools onto DuckDB.
*Why it matters:* a frontier-scale open model from a US cloud giant gives developers a strong alternative to Chinese open models, and Amazon is now competing with Nvidia and Microsoft at once.
[Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) · [Latent Space](https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thi) · [Quick apps (CNBC)](https://www.cnbc.com/2026/11/30/aws-quick-docs-sheets-slides-microsoft.html)

## 🤖 AI

- **Amodei proposes frontier AI laws:** in "We must pace the frontier, part 2", he explains the six-week training delay and suggests rules such as a wait of perhaps 60 to 90 days before a much more capable model is released. OpenAI published its own principles the same day, "People must remain in control of the future". [Dario Amodei](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) · [OpenAI](https://openai.com/index/people-must-remain-in-control-of-the-future/)
- **Google overtakes Anthropic on OpenRouter:** for the first time this year, users spent more on Google's models than on Anthropic's, and Gemini 4 Neon is now available there. [OpenRouter](https://x.com/OpenRouter/status/2127441848339988867)
- **"AI is now smarter than George Hotz":** he says GPT-6.2 Astra writes small blocks of code better than he does, and Gemini 4 Neon beats him at GPU kernels. [geohot](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)
- **A model that edits its own weights:** a 27B model fixed its own errors by editing its weights through reasoning alone, with no gradients or retraining, gaining 6.6 points on unseen problems. [arXiv](https://arxiv.org/abs/2611.21885)
- **Private inference:** Belfort's Bel-0 runs Llama 3.1 8B entirely on encrypted data, so the provider never sees the prompt or the answer. [Belfort](https://belfortlabs.com/blog/bel-0)
- **Open releases:** Ai2's DR Tulu 2 deep-research agent and Mistral's open 1.2B multimodal embedding model. [DR Tulu 2](https://huggingface.co/blog/allenai/dr-tulu2) · [Mistral](https://mistral.ai/news/mistral-multimodal-embed/)
- **Google plans to turn Search into a "personal knowledge agent"** in 2027, and will let you opt out of AI training without losing your search history. [The Verge](https://www.theverge.com/tech/1048395/google-ai-search-roadmap-report) · [Opt-out](https://www.theverge.com/tech/1048416/google-ai-training-settings-search-history)

## 💻 Tech

- **SpaceX and Tesla are close to an all-stock merger,** the WSJ reports, possibly by the end of the year. [WSJ](https://www.wsj.com/business/deals/spacex-and-tesla-close-in-on-merger-to-consolidate-musk)
- **Cursor is now "Grok Build"** under SpaceX's AI arm, which Simon Willison wryly untangles. [Engadget](https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/) · [Simon Willison](https://simonwillison.net/2026/Dec/1/josh-dunsterville/)
- **Canada says hackers stole over 125,000 files** from a military export permit system in a suspected AI-enabled breach. [Techmeme](https://www.techmeme.com/261201/p58#a261201p58)
- **Astral's ty type checker hits 1.0,** now the default Python type checker at OpenAI. [Astral](https://astral.sh/blog/ty-1.0)
- **Hetzner launches an inference API.** [Hetzner](https://www.hetzner.com/ai/inference-api/)
- **Isar Aerospace plans a 50-tonne super-heavy rocket,** three months after Europe's first fully commercial orbital launch. [Ars Technica](https://arstechnica.com/space/2026/12/germanys-isar-aerospace-unveils-plan-for-europes-fir)
- **Advent of Code 2026 has started.** [adventofcode.com](https://adventofcode.com/2026)

## 📈 Markets

- **BlackRock turns bullish on US stocks again** after the tech sell-off, citing broader AI adoption. [FT](https://www.ft.com/content/de7565ef-fda3-454b-9ca0-894ae2c43bda)
- **Asian stocks pick up as AI demand resumes,** with Korea's Kospi up a fifth day on Samsung and SK Hynix. [FT](https://www.ft.com/content/07011a99-7278-44a2-b62c-3daa4a31d410)
- **US borrowing costs hit a two-week high:** the two-year yield jumped 0.11 points after a data release, and the 10-year closed at 5.05%. The FT asks whether a Fed rate rise under Kevin Warsh could trigger another sell-off. [FT](https://www.ft.com/content/f8b93c1d-c545-442e-83ee-8a20b19e60fc) · [Warsh](https://www.ft.com/content/43eaa950-0108-4f72-8279-9c2b9f7f87d4)
- **The world's biggest miners have lost $500bn** as the AI boom fades; the MSCI metals and mining index is down more than a quarter since August. [FT](https://www.ft.com/content/88753f9b-75e1-4c0f-8950-257f9863c194)
- **Congress passed BAAJA,** the permitting overhaul that speeds up energy projects and makes data centres pay more for grid power; Trump says he'll sign it. [Techmeme](https://www.techmeme.com/261201/p55#a261201p55)
- **OpenAI investors' doubts grow** over its valuation and cash needs. [FT](https://www.ft.com/content/8426bab7-6a3a-474b-a900-e9cfc3a79b26)
- **Earnings:** Marvell's revenue rose 52% in line with estimates; MongoDB beat but fell more than 9% after hours as growth slowed. [Marvell](https://www.techmeme.com/261201/p51#a261201p51) · [MongoDB](https://www.techmeme.com/261201/p54#a261201p54)
- **RAM prices** (DRAMeXchange spot): DDR5 16Gb chip $59.33 (−0.17% today) · DDR4 16Gb chip $75.25 (−0.66%) · DDR5 16GB desktop module $244.33 (flat this week, last updated 23 Nov) · DDR4 16GB module $163.06 (−0.19% this week, last updated 23 Nov)

## 🔬 Science

- **November was the first month ever to breach 2°C of warming,** and Earth spent a full week above 2°C for the first time, Copernicus data show. [New Scientist](https://www.newscientist.com/article/2601517-november-was-the-first-ever-month-to-breach-2) · [Ars Technica](https://arstechnica.com/science/2026/12/earth-just-spent-a-full-week-above-2-c-of-warming-)
- **Mars's volcanoes may be dormant, not extinct:** the ExoMars Trace Gas Orbiter found hydrogen chloride above fractured ground, suggesting active magma. [Physics World](https://physicsworld.com/a/martian-volcanos-may-be-dormant-not-extinct/)
- **Cement in seconds with a big microwave,** instead of a kiln burning fossil fuels at 1,450°C. [Ars Technica](https://arstechnica.com/science/2026/12/making-cement-in-seconds-just-needs-a-really-big-m)
- **Storing CO2 as fizzy water:** a UK start-up dissolves CO2 in saline water and pumps it underground instead of relying on old gas fields. [New Scientist](https://www.newscientist.com/article/2601110-we-could-keep-co2-locked-up-by-pumping-fizzy-)
- **A lifejacket that powers its own distress beacon** from wave motion, using a liquid-metal device. [Physics World](https://physicsworld.com/a/lifejacket-prototype-generates-its-own-distress-signal-from-wav)
- **The Physics World quiz of the year 2026.** [Physics World](https://physicsworld.com/a/quiz-of-the-year-2026/)

## 📖 One longer read

**"Inside Ramp's AI transformation"** (The Pragmatic Engineer). Why a fintech built its own coding harness, model router and agent runtime in-house on top of LLMs, a close look at the kind of setup agent-kit is. [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation)

---
*Sources with stories today: TLDR AI, TLDR Tech, The Rundown, Last Week in AI, Latent Space, Simon Willison, Hugging Face, Ben's Bites, Techmeme, Hacker News (best), Stratechery, Platformer, The Pragmatic Engineer, Ars Technica, The Verge, Exponential View, FT Markets, MarketWatch, Abnormal Returns, Calculated Risk, Noahpinion, New Scientist, Science News, Physics World. Quiet: Import AI, Interconnects, One Useful Thing, Benedict Evans, Quanta, Nature and others. Failing: Phys.org, Hacker News agents feed.*
