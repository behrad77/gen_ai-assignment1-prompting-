import os, json
from openai import OpenAI

API_KEY = "YOUR_GROQ_API_KEY"
LASTNAME = "Siroos Zanjani"

os.makedirs("data", exist_ok=True)

pairs_data = {
    "pair1.json": {
        "pair_id": f"{LASTNAME}-pair1",
        "domain": "computer science / education",
        "paper_a": {"title": "ChatGPT: The End of Online Exam Integrity?", "authors": "Teo Susnjak", "year": 2022, "doi_or_url": "2212.09292"},
        "paper_b": {"title": "ChatGPT for Good? On Opportunities and Challenges of Large Language Models for Education", "authors": "Enkelejda Kasneci et al.", "year": 2023, "doi_or_url": "ub.uni-muenchen.de/125071"},
        "conflicting_claim": "ChatGPT's integration into higher education primarily undermines academic integrity rather than serving as a net positive educational tool.",
        "conflict_type": "Contradictory results",
        "evidence_a": "Section 4 and Section 5 (p. 13-14): ChatGPT exhibits critical thinking and generates human-like answers, posing a severe threat to online exam integrity.",
        "evidence_b": "Section 1.1, Section 1.2, and Section 6 (p. 10): LLMs offer transformative opportunities to personalize learning and develop critical thinking skills.",
        "explanation": "Paper A views ChatGPT as an acute threat to exams due to undetectable cheating, while Paper B argues it is a beneficial educational tool."
    },
    "pair2.json": {
        "pair_id": f"{LASTNAME}-pair2",
        "domain": "computer science",
        "paper_a": {"title": "Large Language Models are Zero-Shot Reasoners", "authors": "Takeshi Kojima et al.", "year": 2022, "doi_or_url": "2205.11916"},
        "paper_b": {"title": "PlanBench: An Extensible Benchmark for Evaluating Large Language Models on Planning and Reasoning about Change", "authors": "Karthik Valmeekam et al.", "year": 2023, "doi_or_url": "2206.10498"},
        "conflicting_claim": "Pretrained large language models possess strong innate multi-step reasoning capabilities elicited through simple prompting.",
        "conflict_type": "Methodological disagreement",
        "evidence_a": "Section 4.1 (Table 1 & 2, p. 6): Adding 'Let's think step by step' boosts InstructGPT accuracy on MultiArith from 17.7% to 78.7%.",
        "evidence_b": "Section 7 (Table 1, p. 10) and Appendix A.3 (Table 2, p. 15): On formal planning benchmarks, GPT-4 achieves only 34.3% accuracy, collapsing to 2.0% when obfuscated.",
        "explanation": "Paper A claims CoT prompting unlocks general reasoning on math tasks, whereas Paper B shows LLMs fail at formal planning and rely on pattern matching."
    },
    "pair3.json": {
        "pair_id": f"{LASTNAME}-pair3",
        "domain": "computer science",
        "paper_a": {"title": "DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature", "authors": "Eric Mitchell et al.", "year": 2023, "doi_or_url": "2301.11305"},
        "paper_b": {"title": "Can AI-Generated Text be Reliably Detected?", "authors": "Vinu Sankar Sadasivan et al.", "year": 2025, "doi_or_url": "2303.11156"},
        "conflicting_claim": "Zero-shot probability-curvature detectors like DetectGPT can reliably distinguish AI-generated text from human-written text in practical settings.",
        "conflict_type": "Replication failure",
        "evidence_a": "Section 5.1 (Table 1, p. 5) and Section 5.2 (Figure 5, p. 7): DetectGPT achieves 0.95-0.99 AUROC across models and maintains >0.80 AUROC under partial edits.",
        "evidence_b": "Section 2.4 (Figure 5, p. 8-9) and Section 4 (Theorem 1, p. 11): Recursive paraphrasing drops DetectGPT's AUROC from 96.5% down to 59.8% (and 25.2% with multiple queries).",
        "explanation": "Paper A reports high detection accuracy and resilience, while Paper B fails to replicate this robustness under recursive paraphrasing attacks."
    }
}

for fname, content in pairs_data.items():
    with open(f"data/{fname}", "w", encoding="utf-8") as f:
        json.dump(content, f, indent=2)


GROQ_URL = "https://" + "api." + "groq." + "com/openai/v1"
client = OpenAI(base_url=GROQ_URL, api_key=API_KEY)
MODEL = "qwen/qwen3.8-27b"





abstracts = [
    ("pair1", "This study evaluated the ability of ChatGPT to perform high-level cognitive tasks and produce text indistinguishable from human-generated text, making it a potential threat to the integrity of online exams.", "This position paper presents potential benefits and challenges of LLMs in education, highlighting how they create educational content, improve engagement, and personalize learning experiences."),
    ("pair2", "We show that LLMs are decent zero-shot reasoners by simply adding 'Let's think step by step' before each answer, significantly outperforming zero-shot performances on arithmetic and logical reasoning.", "We propose PlanBench to test LLMs in planning and reasoning about change. Our studies show that on many critical capabilities including plan generation, LLM performance falls quite short, even with SOTA models."),
    ("pair3", "We define a curvature-based criterion called DetectGPT for judging if a passage is generated from an LLM, improving detection of fake news articles to 0.95 AUROC.", "We introduce recursive paraphrasing attacks to stress-test AI text detectors. Our findings indicate that recursive paraphrasing significantly reduces detection rates while only slightly degrading text quality.")
]

results = []
for pid, abs_a, abs_b in abstracts:
    p1 = f"Do these two paper abstracts conflict? Classify as Contradictory results, Methodological disagreement, Replication failure, or No conflict.\nPaper A: {abs_a}\nPaper B: {abs_b}"
    r1 = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": p1}], temperature=0).choices[0].message.content
    
    p2 = f"Compare Paper A and Paper B step-by-step. Output ONLY JSON with keys: conflict_type, conflicting_claim, evidence_a, evidence_b, explanation.\nExample format: {{\"conflict_type\": \"Contradictory results\", \"conflicting_claim\": \"...\", \"evidence_a\": \"...\", \"evidence_b\": \"...\", \"explanation\": \"...\"}}\nPaper A: {abs_a}\nPaper B: {abs_b}"
    r2 = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": p2}], temperature=0).choices[0].message.content
    
    results.append({"pair_id": pid, "zero_shot": r1, "few_shot_structured": r2})

with open("model_outputs.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("Done! model_outputs.json created.")


