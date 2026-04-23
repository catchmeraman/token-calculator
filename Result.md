=== Token Count Results ===
Language: English
  gpt-3.5-turbo: 46 tokens
  gpt-4: 46 tokens
  gpt-4o: 46 tokens
  llama-3.1-8b: 47 tokens
  mistral-v0.3: 48 tokens
  mistral-nemo: 48 tokens

Language: hindi
  gpt-3.5-turbo: 185 tokens
  gpt-4: 185 tokens
  gpt-4o: 59 tokens
  llama-3.1-8b: 90 tokens
  mistral-v0.3: 184 tokens
  mistral-nemo: 67 tokens

Language: spanish
  gpt-3.5-turbo: 70 tokens
  gpt-4: 70 tokens
  gpt-4o: 54 tokens
  llama-3.1-8b: 71 tokens
  mistral-v0.3: 74 tokens
  mistral-nemo: 56 tokens

Language: Arabic
  gpt-3.5-turbo: 113 tokens
  gpt-4: 113 tokens
  gpt-4o: 67 tokens
  llama-3.1-8b: 70 tokens
  mistral-v0.3: 149 tokens
  mistral-nemo: 57 tokens



Tokenization efficiency: Why GPT-4o is more efficient for non-English text
GPT-4o uses an improved tokenizer that reduces token counts significantly for non-English languages. For example, Hindi drops from ~185 tokens (GPT-3.5/4) to 59, and Arabic from 113 to 67. This is due to better subword representation and larger vocabulary, allowing the model to process larger text chunks instead of fragmented characters.

Multilingual challenges: Why Hindi requires 2–3x more tokens than English
Hindi and Arabic use complex scripts (Devanagari and Arabic) with ligatures and combining characters. Older tokenizers split these into multiple smaller units, leading to very high token counts (e.g., Hindi ~185 vs English ~46). This shows that non-Latin languages are harder to encode efficiently without proper tokenizer design.

Economic implications: Token count directly affects API costs
Since pricing is based on tokens, inefficient tokenization makes non-English processing significantly more expensive. For instance, Hindi in GPT-3.5 requires ~3× more tokens than English, while GPT-4o reduces this gap, making multilingual applications more cost-effective.

Model design: How tokenizer vocabulary affects model capabilities
Models like GPT-3.5 and GPT-4 use the same tokenizer, resulting in identical token counts. Newer models like GPT-4o and Mistral Nemo use larger and more balanced vocabularies, improving multilingual support. This shows that tokenizer design, not just model architecture, plays a key role in performance.

Practical implications: Impact on context windows and application design
Fewer tokens mean more text can fit within the model’s context window, which is critical for long documents and multilingual applications. Efficient tokenization improves performance, reduces truncation issues, and enables better scalability for real-world systems.