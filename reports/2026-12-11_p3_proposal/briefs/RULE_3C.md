## The 3C rule: Correct, Clear, Consistent (advisor, adopted for all papers 11/12/2026)
**Source.** The advisor's slides and messages on technical writing, as summarized in a note the author pasted on 11/12/2026. The author asked to apply it to every paper and every project. The note's wording was drafted by an assistant from the advisor's material; the advisor has not approved it word for word. It explains the advisor's SMR reviews of 07–11/12/2026: symbol definitions, the α condition, references, the T_int equation number, the research objective, why the problem is hard, numbers in the abstract, one name "HAT", "(ours)" labels, and "We propose / We develop".

**Core principle:** technical writing communicates scientific knowledge; it does not display vocabulary. Prefer precision to lexical variety, clarity to complexity, and consistency to stylistic variation. In one sentence: write simply, precisely, consistently and confidently about what you have actually done.

### Correct: every word means exactly what was done
- **Name the quantity that was measured.** Write "Our HAT reduces long-horizon mean both-side regret from 10.26% to 0.51% in exact Markov calculations" (SMR `main_v2.tex`), not "reduces network cost by 95%": the experiment measures regret, not network cost.
- **Use verbs by their meaning, never as synonyms:**

  | Verb | Use only for |
  |---|---|
  | prove, derive | a mathematical argument (theorem, proposition, corollary) |
  | guarantee | a bound that holds under stated conditions |
  | show, demonstrate | a result in the evaluated conditions (a simulation can show, never prove) |
  | observe | a measured or simulated pattern without a tested cause |
  | estimate, predict | an estimated value, or a forecast made before the outcome |
  | evaluate | the act of measuring a method |

- Keep theoretical guarantees, empirical observations, estimates and interpretations apart. A causal "because" needs a test of that cause (see "Moves and sentence patterns").
- Use each technical term in its field meaning, and write correct grammar. Never exaggerate the evidence or add a claim without support.

### Clear: the reader never has to guess
- **Short, direct sentences** that say who does what to what: "Our HAT adds a stationary-rate correction to the fluid cost gap", not "In order to address the aforementioned issue associated with the omission of stationary queueing costs, a correction mechanism is introduced."
- **Define every term and symbol before use** (section "Notation and definitions").
- **State the objective and the challenge before the solution** (Introduction moves).
- **Report numbers with their metric, baseline and conditions** (section "Presenting results").
- **Use plain words.** Replace them unless the meaning needs the longer form:

  | Avoid | Write |
  |---|---|
  | utilize | use |
  | in order to | to |
  | due to the fact that | because |
  | a considerable number of | many |
  | with the aim of reducing | to reduce |
  | aforementioned, in light of, it is imperative to | (rewrite the sentence) |
  | facilitate, leverage | allow, use |

- No redundant transitions and no hedging without a real uncertainty.

### Consistent: one name, one symbol, one convention
- **One canonical name for the proposed method**, used everywhere: abstract, contributions, algorithm, text, figures, tables, conclusion. SMR before v10.32 used "stationary-rate correction", "corrected twin", "corrected fluid twin", "hybrid" and "horizon-aware twin" for one method; the advisor asked for "HAT" everywhere ("our HAT", "the proposed HAT", "HAT (ours)").
- **No synonyms to avoid repetition.** Once "decision horizon" is defined, never switch to "decision window", "execution period" or "action duration"; the reader will think they are different quantities. The same holds for the unit of analysis (regime, cell, instance: pick one).
- Keep consistent: US English (optimization), capitalization (Stay or stay), acronyms, notation (T_int), labels, headings, captions, and tense (present for what the paper does, present perfect in the conclusion).

### Ownership and confidence
- **Active voice for our contributions:** We propose, We develop, We design, We derive, We show, We evaluate. Avoid "A method is proposed" and "It can be shown that".
- After the method is introduced, refer to it with ownership: "our HAT", "the proposed HAT". Mark it "(ours)" in every comparative figure legend and table.
- **Be confident about what the evidence establishes, neutral about other work, and exact about scope:**

  | Style | Example | Verdict |
  |---|---|---|
  | Too cautious | "It appears that our approach might provide some benefits under certain circumstances." | hides the contribution |
  | Precise and confident | "Our HAT reduces mean both-side regret from 10.26% to 0.51% in the evaluated CTMC regimes." | use this |
  | Overclaim | "Our HAT revolutionizes network digital twins and guarantees optimal routing in all networks." | never |

- Use uncertainty words ("may", "suggest") only for a real scientific uncertainty, never as a reflex. The ban on "novel" and "first" (SKILL.md rule 3) still holds: confidence comes from numbers and scope, not adjectives.

### Briefing an AI writer or reviewer
Never ask for "a professional academic style"; that request produces synonyms, long sentences, stacked transitions, reflexive hedging, passive voice and renamed methods. Give the 3C rule, the glossary with the canonical method name, the symbol list and the claims table instead. These traits are not proof that a text was written by AI; people make the same mistakes, and they are corrected the same way.

### 3C in Vietnamese text
The same rule applies to theses, NCKH reports, proposals and stage reports: correct terms and numbers, short clear sentences, one name per concept across the document, and active ownership ("chúng tôi đề xuất", "chúng tôi chứng minh") for one's own work. Strict-mode rules are in "Vietnamese reports" below.

