import tiktoken

# -----------------------------
# Add your text here (per language)
# -----------------------------
texts = {
    "English": "The cat sat on the windowsill, watching the rain fall. Suddenly, a flash of lightning lit up the sky, startling the little creature. It leaped down and scurried to its favorite hiding spot under the bed.",
    "hindi": "बिल्ली खिड़की पर बैठी हुई बारिश को देख रही थी । अचानक, आसमान में बिजली चमकी , जिससे छोटा जीव चौंक गया । वह नीचे कूद गई और बिस्तर के नीचे अपनी पसंदीदा छिपने की जगह पर भाग गई।",
    "spanish": "El gato estaba sentado en el alféizar de la ventana, mirando la lluvia caer. De repente, un relámpago iluminó el cielo, sobresaltando a la pequeña criatura. Saltó y corrió a su escondite favorito debajo de la cama.",
    "Arabic": "جلست القطة على حافة النافذة، تراقب هطول المطر. وفجأة، أضاءت ومضة من البرق السماء، مما أثار ذهول المخلوق الصغير. قفزت إلى أسفل وهرعت إلى مكان اختبائها المفضل تحت السرير."
}

# -----------------------------
# Models to evaluate
# -----------------------------
models = {
    "gpt-3.5-turbo": "cl100k_base",
    "gpt-4": "cl100k_base",
    "gpt-4o": "o200k_base"
}

# -----------------------------
# Function to count tokens
# -----------------------------
def count_tokens(text, encoding_name):
    encoding = tiktoken.get_encoding(encoding_name)
    tokens = encoding.encode(text)
    return len(tokens)

# -----------------------------
# Compute token counts
# -----------------------------
results = {}

for lang, text in texts.items():
    results[lang] = {}
    for model, encoding in models.items():
        token_count = count_tokens(text, encoding)
        results[lang][model] = token_count

# -----------------------------
# Print results
# -----------------------------
print("\n=== Token Count Results ===\n")

for lang, model_data in results.items():
    print(f"Language: {lang}")
    for model, count in model_data.items():
        print(f"  {model}: {count} tokens")
    print()