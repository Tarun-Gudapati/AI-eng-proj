# AI buzzword dictionary

The big list. `ai_term_map.md` is the one-page version; `ai_interview_qa.md` has the answers
to the follow-ups.

**★ = interviewers ask this. You must explain it in 2 sentences and give an example.**
No star = know what the name means, so you don't freeze when you hear it.

How to use it: cover the right column, say the meaning out loud, then check. 15 terms a sitting.

---

## 1. Basics and the big picture

| Term | Meaning |
|---|---|
| ★ AI / ML / deep learning | AI is the goal (machines doing "thinking" tasks). ML learns rules from data. Deep learning is ML with big neural networks. Each one sits inside the one before. |
| Neural network | Layers of numbers (weights) that turn input into output. Training adjusts the weights. |
| ★ Generative AI (GenAI) | AI that creates new content (text, images, audio, code) instead of only classifying. |
| ★ Foundation model | One huge general model trained on broad data, then used for many tasks. Claude, GPT, Gemini, Llama. |
| ★ LLM | Large language model. Predicts the next token, again and again. |
| SLM | Small language model (about 1B to 14B parameters). Cheaper, faster, can run on a laptop or phone. Phi, Gemma, small Llama. |
| ★ Parameters / weights | The learned numbers inside the model. "70B" = 70 billion of them. |
| ★ Training vs inference | Training sets the weights (months, millions of dollars). Inference is one use of the model (your API call). You only do inference. |
| ★ Transformer | The network design behind all modern LLMs. Its key part is attention. |
| Attention / self-attention | Each token looks at every other token and decides which ones matter for its meaning. |
| Open weights / open source model | You can download the weights and run the model yourself. Llama, Mistral, Qwen, DeepSeek. |
| Closed / proprietary model | Only through the provider's API. Claude, GPT, Gemini. |
| Frontier model | The newest, most capable models from the top labs. |
| AGI | Artificial general intelligence: AI as capable as a person at most tasks. A goal, not a product. Say it with care in interviews. |
| Scaling laws | More data, more compute and more parameters give predictably better models. |
| Emergent abilities | Skills that appear only once a model is big enough. |
| Benchmark | A standard test set to compare models. MMLU (knowledge), SWE-bench (coding), GPQA (hard science), HumanEval (code). |

## 2. How an LLM reads and writes

| Term | Meaning |
|---|---|
| ★ Token | A piece of text, about 4 English characters. Price and limits count tokens. |
| Tokenizer / BPE | The code that cuts text into tokens. BPE (byte-pair encoding) is the common method. |
| ★ Context window | The most tokens one call can hold: input plus output. |
| ★ Max tokens / output tokens | A cap you set on how long the answer can be. Output tokens cost more than input tokens. |
| Logits / softmax | The model's raw score for every possible next token, turned into probabilities. |
| ★ Temperature | Randomness. 0 = same answer each time (extraction). Higher = more variety (writing). |
| Top-p / top-k | Other randomness controls: pick only from the most likely tokens. |
| Stop sequence | A string that tells the model to stop writing. |
| ★ Streaming | Send tokens to the user as they are made, so the screen fills while the model works. |
| TTFT | Time to first token. The latency the user feels. |
| Tokens per second | How fast the model writes after the first token. |
| ★ Hallucination | A confident answer that is false. |
| ★ Grounding | Making the model answer from given facts (documents, tool results), not from memory. |
| Knowledge cutoff | The date the training data stops. The model doesn't know later events unless you give them. |
| Lost in the middle / context rot | Models miss facts buried in the middle of a very long prompt. A big window is not a free window. |
| Needle in a haystack | A test: hide one fact in a long prompt and see if the model finds it. |
| ★ Multimodal | Takes more than text: images, PDFs, audio, video. |
| Vision | The model reads images: screenshots, scanned documents, charts. |
| ★ Reasoning model / extended thinking | The model thinks in steps before it answers. Slower and dearer, better at hard problems. Claude with thinking, OpenAI o-series. |
| Thinking budget | How many tokens you let the model spend on thinking. |
| KV cache | Memory the model keeps of tokens it already processed, so it doesn't redo them. Prompt caching is built on this idea. |

## 3. Prompting

| Term | Meaning |
|---|---|
| ★ Prompt engineering | Writing instructions that get reliable output. |
| ★ Context engineering | The newer, bigger word: choosing everything that goes into the context (instructions, documents, tool results, history, memory), not just the wording. |
| ★ System prompt | Fixed instructions for role and rules on every call. |
| User / assistant messages | The turns of the chat. The API is stateless: you send the whole history every call. |
| ★ Zero-shot / few-shot | Zero-shot = instructions only. Few-shot = you add a few input-output examples. Few-shot is the cheapest quality boost. |
| ★ Chain of thought (CoT) | Ask the model to think step by step before the answer. |
| Self-consistency | Ask several times and take the most common answer. |
| Prompt template | A prompt with slots you fill per request. Like a parameterized SQL query. |
| Prompt chaining | Split one big task into several smaller calls; one output feeds the next. |
| Role prompting | "You are an underwriter." Sets tone and focus. |
| Prefill | You write the first words of the answer (for example `{`) to force the format. |
| XML tags in prompts | Wrap parts in `<document>`, `<rules>` so the model separates data from instructions. |
| ★ Structured output / JSON mode | The model returns JSON that matches a schema. You still validate it in code. |
| Meta-prompting | Using a model to write or improve prompts. |

## 4. Cost and speed

| Term | Meaning |
|---|---|
| ★ Prompt caching | The provider keeps the repeated start of a prompt. Later calls are cheaper and faster. Stable content first, per-request data last. |
| ★ Semantic cache | Your own cache keyed by meaning: a question close to an earlier one gets the stored answer. |
| ★ Model routing | Send easy tasks to a small cheap model, hard ones to a big one. |
| ★ Rate limit (429) | The provider caps requests or tokens per minute. Retry with exponential backoff and jitter. |
| Batch API | Send many requests to run later (hours) at about half the price. |
| Fallback model | If the main model or provider fails, use another one. |
| ★ Latency vs cost vs quality | The three-way trade-off behind almost every design answer. |
| Cost per run | Tokens in times price, plus tokens out times price. Track it per feature. |

## 5. Embeddings, search and RAG

| Term | Meaning |
|---|---|
| ★ Embedding | A list of numbers that holds the meaning of a text. Similar meaning = close vectors. |
| Embedding model | A separate model that makes embeddings. Not the chat model. |
| Dimensions | How many numbers in the vector (for example 1,024 or 1,536). |
| ★ Cosine similarity | How close two vectors point. 1 = same meaning. |
| ★ Vector database | Stores vectors and finds the nearest ones fast. pgvector, Pinecone, Qdrant, Weaviate, Chroma, Azure AI Search. |
| ANN / HNSW | Approximate nearest neighbour search. HNSW is the common index for it. Like a SQL index, but for "closest", not "equal". |
| ★ Semantic search | Search by meaning: "income" finds "salary". |
| ★ Keyword search / BM25 | Search by exact words. BM25 is the standard scoring. Best for IDs, codes, names. |
| ★ Hybrid search | Keyword plus semantic, merged. Often the best choice. |
| RRF | Reciprocal rank fusion: a simple way to merge two ranked lists in hybrid search. |
| ★ Chunking | Cut documents into parts before embedding. |
| Chunk overlap | Chunks share a few sentences at the edges so meaning isn't cut in half. |
| ★ RAG | Retrieval-augmented generation: find relevant chunks, put them in the prompt, the model answers from them. |
| Ingestion pipeline | The offline half of RAG: load, clean, chunk, embed, store. |
| ★ Top-k | How many chunks you retrieve per question. |
| ★ Reranker | A second, more exact model that re-sorts the retrieved chunks before they go to the LLM. |
| Metadata filtering | Filter chunks by fields (customer, date, document type) before or during the vector search. Like a `WHERE` clause. |
| Query rewriting | The LLM rewrites the user's question into a better search query first. |
| HyDE | Generate a fake answer, embed that, and search with it. A query-rewriting trick. |
| ★ Citations | The answer points to the chunks it used, so a person can check it. |
| Agentic RAG | An agent decides when and what to search, possibly several times. RAG inside a loop. |
| GraphRAG / knowledge graph | Store entities and their links as a graph; retrieve by relationships, not only text similarity. |
| Long-context vs RAG | If the documents fit and don't change often, send them whole (with caching). RAG when they are too big or change often. |

## 6. Tools and agents

| Term | Meaning |
|---|---|
| ★ Tool use / function calling | You describe functions; the model asks to call one; your code runs it and sends back the result. The model never runs code itself. |
| Tool schema | The name, description and JSON parameter list you give for each tool. |
| Tool choice | Let the model pick (auto), force a tool, or forbid tools. |
| Parallel tool calls | The model asks for several tools at once. |
| ★ Agent | An LLM in a loop: decide, call a tool, read the result, repeat until done. |
| ★ Agentic AI | The buzzword for systems where the model plans and acts over several steps, not one reply. |
| ★ Workflow vs agent | Workflow = your code fixes the steps. Agent = the model picks the steps. Use a workflow when the steps are known. |
| ReAct | Reason + act: think, call a tool, observe, repeat. The classic agent loop. |
| Plan-and-execute | First write a plan, then do the steps. |
| Reflection / self-critique | The model checks its own output and fixes it. |
| Evaluator-optimizer | One call writes, another grades, loop until good enough. |
| Router | A first call classifies the request and sends it to the right prompt or model. |
| Orchestrator-workers | One agent splits the job and hands parts to worker agents. |
| ★ Multi-agent system | Several agents with different roles working together. |
| Subagent | An agent started by a main agent for one smaller job, with its own context. |
| ★ Memory (short and long term) | Short term = the current conversation. Long term = facts saved between sessions (often in a database or vector store). |
| State / checkpointing | Saving the agent's progress so it can pause, resume or recover. LangGraph does this. |
| ★ Human in the loop (HITL) | A person approves before risky actions (payments, writes, emails). |
| ★ MCP | Model Context Protocol: a standard plug that gives any AI app tools and data. Server offers tools; host (Cursor, Claude) connects. "USB-C for tools." |
| A2A | Agent-to-agent protocol: a standard for agents from different systems to talk to each other. |
| Computer use / browser agent | The model controls a screen: clicks, types, takes screenshots. |
| Coding agent | An agent that reads and edits code and runs commands. Cursor Agent, Claude Code, Codex. |
| Agent harness | The code around the model: the loop, tools, limits, logging. Most agent quality lives here. |
| Max steps / iteration limit | Stop the loop after N turns so it can't run forever. |
| Skills / rules / AGENTS.md | Files that give coding agents standing instructions. You use these every day in Cursor. |
| Vibe coding | Building by prompting an AI and accepting code without reading it closely. Fine for toys, risky for production. |
| Copilot | An AI assistant inside a tool that helps a person (the person stays in charge). |

## 7. Training and changing a model

| Term | Meaning |
|---|---|
| Pre-training | The first huge training on internet-scale text. Gives the base model. |
| Base model vs instruct model | Base only continues text. Instruct (chat) is tuned to follow instructions. You use instruct models. |
| ★ Fine-tuning | Extra training on your examples to change behaviour, style or format. Not for adding fresh facts (that's RAG). |
| SFT | Supervised fine-tuning: train on input + correct output pairs. |
| ★ RLHF | Reinforcement learning from human feedback: people rank answers, the model learns to prefer the good ones. |
| DPO | A simpler alternative to RLHF that learns straight from "this answer over that one" pairs. |
| Constitutional AI | Anthropic's method: the model critiques itself against written principles. |
| ★ LoRA / PEFT | Fine-tune only a small add-on set of weights. Cheap and fast. PEFT is the family name. |
| Quantization | Store weights with fewer bits (8-bit, 4-bit). Smaller and faster, a little less accurate. |
| GGUF | A file format for quantized models that run locally (llama.cpp, Ollama). |
| Distillation | Train a small model to copy a big model's answers. |
| MoE | Mixture of experts: the model has many sub-networks and uses only a few per token. Big capacity, lower cost. |
| Synthetic data | Training or test data written by a model. |
| Alignment | Making the model behave as intended: helpful, honest, harmless. |
| Overfitting | The model learns the training examples by heart and fails on new ones. |

## 8. Evals and quality

| Term | Meaning |
|---|---|
| ★ Evals | Tests for AI output: run the feature on a labelled set and score it. Your unit tests for prompts. |
| ★ Golden set / eval set | The labelled examples with the right answers. Built from real past cases. |
| ★ Regression eval | Re-run the eval set every time you change the prompt or model, like CI tests. |
| ★ LLM-as-a-judge | A model grades another model's output with a rubric. Check it against human labels. |
| ★ Precision / recall | Precision: of what you flagged, how much was right. Recall: of what was there, how much you caught. |
| F1 | One number that balances precision and recall. |
| Accuracy | Share of answers that are right. Misleading when classes are unbalanced. |
| Faithfulness | RAG metric: does the answer stick to the retrieved chunks? |
| Answer relevance | Does the answer address the question? |
| Retrieval hit rate / recall@k | Did the right chunk appear in the top k? |
| pass@k | Coding metric: does at least one of k tries pass the tests? |
| A/B test | Show two versions to real users and compare a business metric. |
| Online vs offline evals | Offline = on your test set before release. Online = real signals in production (corrections, thumbs down). |
| Human eval | People grade the outputs. Slow, but the ground truth. |
| RAGAS / DeepEval / promptfoo | Popular eval libraries. |

## 9. Safety and security

| Term | Meaning |
|---|---|
| ★ Guardrails | Code checks around the model: input filters, schema validation, business rules that override the model, fallbacks. |
| ★ Prompt injection | Untrusted text that contains instructions ("ignore your rules..."). |
| Indirect prompt injection | The injection hides in a document, web page or transaction description the model reads. |
| ★ Jailbreak | A prompt that tricks the model past its safety rules. |
| Data exfiltration | An attacker makes the agent leak data, for example through a tool call or a link. |
| ★ PII redaction | Remove personal data (names, account numbers) before it goes to the model or the logs. |
| Least privilege | Give tools only the permissions they need. Same as DB users. |
| Red teaming | Attack your own system on purpose to find weak points. |
| Content moderation | Check input and output for harmful content. Llama Guard, provider moderation APIs. |
| Responsible AI | Fairness, transparency, privacy, accountability. |
| Bias | The model treats groups unfairly because of its training data. Matters a lot in lending. |
| Explainability | Being able to say why the system decided something. Regulators ask for it in credit decisions. |
| Model card | A document about what a model is for, how it was tested and its limits. |
| EU AI Act | EU law that sorts AI by risk. Credit scoring is "high risk". |
| Data residency / zero data retention | Where the provider stores your data, and whether it keeps prompts at all. Enterprise buyers ask this. |

## 10. Production and operations (LLMOps)

| Term | Meaning |
|---|---|
| ★ LLMOps | DevOps for LLM features: versioned prompts, evals in CI, monitoring, cost tracking. |
| ★ Observability / tracing | Log every call: prompt, response, tokens, latency, cost, tool calls. Langfuse, LangSmith, Helicone, OpenTelemetry. |
| ★ LLM gateway | One service in front of all providers: keys, routing, retries, rate limits, caching, cost logs. LiteLLM, Portkey. |
| Prompt versioning | Store prompts with versions, like DB migrations, so you can roll back. |
| ★ Idempotency | Retrying a request must not do the action twice. Matters when an agent writes data. |
| ★ Exponential backoff + jitter | Wait longer after each failed retry, plus a random bit, so clients don't all retry at once. |
| Durable queue / background worker | Run slow AI calls off the request path; survive restarts; retry. |
| Drift | Quality changes over time because the data or the model changed. |
| Shadow mode | Run the new model beside the old one on real traffic without showing its output. Compare. |
| Self-hosting | Run an open model on your own GPUs. vLLM, TGI, Ollama. |
| vLLM | A fast server for running open models in production. |
| Ollama / LM Studio | Run models locally on a laptop. |
| GPU / VRAM | The hardware models run on, and its memory. VRAM limits which models fit. |
| Speculative decoding | A small model guesses tokens, the big one checks them. Faster output. |

## 11. Frameworks and platforms

| Term | Meaning |
|---|---|
| ★ SDK | A provider's client library. Anthropic SDK, OpenAI SDK. Like `HttpClient` wrapped for one API. |
| ★ LangChain | Python/JS library with parts for prompts, RAG, tools and agents. |
| ★ LangGraph | Agents as a graph of steps with shared state, checkpoints and human approval. |
| LlamaIndex | Library focused on RAG over your documents. |
| Semantic Kernel | Microsoft's agent and LLM library, strong in C#. Your easiest bridge from .NET. |
| Microsoft Agent Framework / AutoGen | Microsoft's multi-agent frameworks. |
| CrewAI | Multi-agent framework built around roles ("researcher", "writer"). |
| Pydantic AI | Agent framework built on Pydantic types. Typed outputs, like C# models. |
| DSPy | Writes and tunes prompts for you from examples and a metric. |
| Instructor | Library to get validated structured output into Pydantic models. |
| Hugging Face | The GitHub of models and datasets. |
| Azure OpenAI / AI Foundry | OpenAI and other models hosted in Azure, with enterprise controls. Common in .NET shops. |
| AWS Bedrock / Google Vertex AI | The same idea on AWS and Google Cloud. Bedrock hosts Claude. |
| OpenRouter | One API for many providers' models. |
| n8n / Zapier AI | No-code workflow tools with AI steps. |

## 12. Voice, images and documents

| Term | Meaning |
|---|---|
| STT / ASR | Speech to text. Whisper, Deepgram. |
| TTS | Text to speech. ElevenLabs, OpenAI TTS. |
| Voice agent | STT + LLM + TTS in real time, or one speech-to-speech model. Latency is the hard part. |
| Realtime API | Provider APIs that stream audio both ways for live conversation. |
| OCR | Read text from images and scans. |
| Document intelligence | Pull fields and tables from PDFs (Azure Document Intelligence, Textract). Bank statements live here. |
| Diffusion model | The kind of model behind image and video generation. Starts from noise and removes it step by step. |
| Text-to-image / text-to-video | Midjourney, DALL-E, Imagen; Sora, Veo. |

---

## The 20 to master first

If you only learn 20, learn these, in this order. Each needs a 2-sentence answer plus one
example from your work or the project:

token, context window, temperature, hallucination, system prompt, structured output,
prompt caching, embedding, vector database, chunking, RAG, hybrid search, reranker,
tool calling, agent vs workflow, MCP, evals, precision and recall, guardrails, prompt injection.
