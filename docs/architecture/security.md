<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 source=external-sources-review(cognee-cogx, saltzer-schroeder, cwe-top25-2025, owasp-2025+llm-2025) -->

> **Purpose:** the security layer of isidium's design — what the external review of Saltzer & Schroeder, CWE Top 25 (2025), OWASP Top 10 (2025) + OWASP LLM Top 10 (2025), and cognee's CogX adds, confirms, and challenges.
> **Audience:** the owner, collaborating agents, contributors.
> **Authoritative for:** security design rules and the G-SEC candidate clause set. **Defers to:** `overview.md` on the seam grammar it extends; `../principles.md` (I-numbers cited throughout).
> **Status:** draft-0 — additions are adopted-as-draft pending the governance ratification pass (PENDING D-7).

# Security design

## 1. Additions to the seam grammar

1. **`capabilities` becomes a required manifest field** — the single largest
   gap the review surfaced. The manifest described what a part *is*; it must
   also declare what it may *reach*:
   `{fs: {read: [roots], write: [roots]}, net: {egress_allowlist}, subprocess: forbidden|allowlist, model_calls, secrets}`.
   Default deny; unspecified = denied; **a part with no manifest does not
   load.** (Saltzer least privilege + complete mediation; CWE-22/78/918/862;
   OWASP A01/A02 — misconfiguration is now the #2 web risk, and a
   machine-checked manifest is the direct mitigation.)
2. **Fail-closed `Verdict` on backend failure.** If the statistical backend
   cannot produce a score (timeout, cost cap, model unavailable), `holds()`
   returns not-ok with a distinguishable reason. (Fail-safe defaults; OWASP
   A10 Mishandling of Exceptional Conditions.)
3. **Context blocks carry trust labels; untrusted blocks cannot grant
   capability.** And a restatement that matters: what the overview calls
   "capability-scoping-by-exclusion" is *whitelist construction plus
   eviction* — the base is empty, blocks enter by declaration, eviction names
   the removal step. If assembly ever defaulted to "everything minus
   removals," Saltzer's exclusion warning would apply exactly. (LLM01; Saltzer
   fail-safe defaults + "putting strings on information".)
4. **Context assembly as compilation gains its security rationale:**
   *declared blocks are to context what prepared statements are to SQL* —
   structurally the difference between parameterized queries and string
   concatenation with a probabilistic interpreter. (OWASP A05 + LLM01. The
   `[held open]` in the overview now leans adopted; formal close at D-7.)
5. **Version-gated parsing.** A record/archive whose schema major version
   exceeds the parser's is a blocked gate, never a best-effort read (adopted
   from CogX's manifest enforcement; CWE-502; strengthens I-11/I-14). Records
   parse into typed structs; never pickle, never arbitrary-class
   instantiation from record data.
6. **`reach` is mandatory and test-enforced.** A rule enforced in one host
   adapter and not another is an *alternate-path authorization bypass*
   (CWE-288, #8 by known-exploited count), not a mere incompleteness.
7. **Join keys identify, never authorize** — unguessable by construction and
   conferring no access (CWE-639; applies to Tier-1 session keys).
8. **Cost is an enforced budget, not a disclosure** (CWE-770; LLM10), keeping
   the proven echo-the-exact-estimate approval shape.
9. **Model+prompt version is a supply-chain term** for probabilistic parts,
   and vendored-copy staleness is queryable — every vendored copy carries a
   re-check obligation, not absolution (OWASP A03; tension with I-19 resolved
   compose-don't-choose: the routing factor is patch-urgency).
10. **Abuse cases join the extraction-readiness gate** — a part is not ready
    until its abuse cases are recorded alongside its use cases (OWASP A06).
11. **Blocked gates alert, not merely log**; escape-hatch use is an
    observable event (OWASP A09's 2025 rename to "Alerting" is the point;
    Saltzer's compromise recording).
12. From CogX, three memory-pillar imports: **declared ingestion mode per
    memory part** (`preserve` / `re-derive` / `hybrid`, with zero-model
    `preserve` as default — I-21 applied to ingestion cost); the **standard
    record scope quadruple** (user, agent, session, run — tier-classified);
    and **double-storing verbatim alongside derived** for lossless
    regeneration (the negative/print discipline made concrete).

## 2. Confirmations (existing choices, now with named priors)

| isidium choice | Confirmed by |
|---|---|
| Vendor, don't share (I-19) | Saltzer **least common mechanism** — the security rationale the extraction-history evidence lacked |
| Fail-closed gates (I-8/I-10/I-11) | Saltzer fail-safe defaults; OWASP A10 |
| False positives train bypass (I-9) | Saltzer **psychological acceptability**, mechanism named identically |
| Author ≠ auditor (I-29) | Saltzer separation of privilege; LLM09 Misinformation |
| Append-only + external fingerprint ledger (I-15/I-13) | Saltzer compromise recording — and it *answers* his objection that internal records can be undone; OWASP A08 |
| Public claims, private evidence (I-17) | Saltzer open design |
| Delete problems; stdlib-first kits (I-23) | Saltzer economy of mechanism |
| Outbound guard outside the agent | Saltzer complete mediation — reference monitor beyond the subject's reach |
| Probabilistic-port envelope | LLM05 Improper Output Handling; CWE-20 |
| Text-first substrate, graphs stay virtual (I-18) | LLM08 Vector/Embedding Weaknesses — a security *dividend*: no embedding store as a poisonable primary retrieval path |
| Conflict-as-signal (I-22) | Confirmed *by absence*: we found no stated conflict policy for multi-source import in the documentation of CogX/cognee, a mature Apache-2.0 project (as of 2026-08) |
| Claims discipline (I-5) | Saltzer's own work-factor caveat: effort estimates for indirect attacks are unreliable — so don't make them |

## 3. Tensions recorded

1. **Shared corpus vs least common mechanism.** Vendoring removes shared
   *code* but a shared corpus *instance* across principals is
   exactly the inter-user information path Saltzer flags. Rule: no shared
   corpus instance across principals without per-principal scoping
   (G-SEC-18); binds multi-agent deployments first.
2. **Work factor is not computable for probabilistic parts.** A statistical
   threshold is a quality gate, never an adversarial bound — an explicit
   non-claim (G-SEC-16).
3. **CogX's commensurability thesis is the standing counter-example to
   isidium's structural-incommensurability commitment.** Both are shipped or
   shippable hypotheses about the same domain; isidium's commitment is stated
   as falsifiable, with CogX named as the test.
4. **CWE rank ≠ isidium priority.** Six of the top 25 are memory-unsafety
   classes largely dissolved by the Rust path; the *low-ranked* entries
   (CWE-639, CWE-770, CWE-918) plus KEV-only CWE-288 matter more to isidium's
   shape than the top five.
5. **No secret rules.** Any governance clause whose efficacy depends on the
   agent not knowing it violates open design and leaks anyway (LLM07).
   Governance is public and mechanism-enforced.

## 4. Candidate governance-corpus clauses (G-SEC set)

Each with an enforcement posture per I-9 (block day-one / ratchet warn→block /
advisory forever). Draft — ratification at D-7.

| ID | Clause | Posture |
|---|---|---|
| G-SEC-1 | Default deny: undeclared capability is denied; a part with no manifest does not load | Block, day one |
| G-SEC-2 | Complete mediation across phases (normal, init, recovery, shutdown, maintenance); authorization is not cached across context re-assembly | Ratchet |
| G-SEC-3 | The guard runs outside the guarded: enforcement executes where the agent cannot reach or amend it | Block |
| G-SEC-4 | Least privilege with expiry: per-part, per-task, minimal, time- or turn-bounded grants; renewal is a recorded event | Ratchet |
| G-SEC-5 | No secret rules: governance clauses are public; efficacy never depends on operator ignorance | Advisory + review gate |
| G-SEC-6 | Two keys for irreversible acts: extraction, amendment, publication, destruction need two structurally separate approvals; author ≠ auditor for generated knowledge | Block |
| G-SEC-7 | Untrusted context cannot grant capability: every assembled block carries a trust label; retrieved/untrusted blocks are non-authorizing by construction | Block |
| G-SEC-8 | Model output is data until parsed: no model output reaches an interpreter, shell, filesystem, or network without a deterministic typed parser | Block, day one |
| G-SEC-9 | Version-gated parsing: schema major version above the parser's is a blocked gate | Block |
| G-SEC-10 | Bounded consumption: every invocation declares and enforces a budget; exceeding it blocks, echoing the printed estimate | Block |
| G-SEC-11 | Egress is allowlisted and externally enforced; link-local and metadata ranges denied by default | Block |
| G-SEC-12 | Keys identify, they do not authorize | Block |
| G-SEC-13 | Enforcement must travel: declared `reach` is tested; single-host enforcement is an alternate-path bypass, recorded as a defect | Block |
| G-SEC-14 | Blocked gates alert, not merely log; every escape-hatch use is observable | Ratchet |
| G-SEC-15 | Abuse cases before extraction: readiness requires recorded abuse cases | Block at the gate |
| G-SEC-16 | No work-factor claims for probabilistic parts: thresholds are quality gates, written as mechanism-and-effort | Advisory forever |
| G-SEC-17 | Vendored is not absolved: source revision + re-check obligation; staleness queryable | Ratchet |
| G-SEC-18 | Least common mechanism for corpuses: no shared corpus instance across principals without per-principal scoping | Ratchet |

## 5. Source notes

- Saltzer & Schroeder principles: web.mit.edu/Saltzer/www/publications/protection/Basic.html (Section I).
- CWE Top 25, 2025 edition (39,080 CVE records) + Top 10 KEV: cwe.org/top25/archive/2025/. KEV-order differs sharply from prevalence-order; both consulted.
- OWASP Top 10:2025 (owasp.org/Top10/2025/) — new A03 Software Supply Chain Failures and A10 Mishandling of Exceptional Conditions; SSRF merged into A01.
- OWASP GenAI LLM Top 10 2025 (genai.owasp.org/llm-top-10/) — a separate OWASP project, not linked from the main Top Ten page.
- cognee CogX (docs.cognee.ai — Apache-2.0): a memory *interchange format* (seven typed record kinds, JSONL archive, major-version manifest, `preserve`/`re-derive`/`hybrid` import). Its platform posture (materialized graph engine, model-in-ingest-path, eight backends) is what isidium declines; its format discipline is worth learning from.
