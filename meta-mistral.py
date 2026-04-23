from transformers import AutoTokenizer
import os

HF_TOKEN = os.getenv("HF_TOKEN")  # or use env var

models = {
    "llama-3.1-8b": "meta-llama/Meta-Llama-3.1-8B",
    "mistral-v0.3": "mistralai/Mistral-7B-v0.3",
    "mistral-nemo": "mistralai/Mistral-Nemo-Base-2407"
}

texts = {
    "English": "The cat sat on the windowsill, watching the rain fall. Suddenly, a flash of lightning lit up the sky, startling the little creature. It leaped down and scurried to its favorite hiding spot under the bed.",
    "hindi": "बिल्ली खिड़की पर बैठी हुई बारिश को देख रही थी । अचानक, आसमान में बिजली चमकी , जिससे छोटा जीव चौंक गया । वह नीचे कूद गई और बिस्तर के नीचे अपनी पसंदीदा छिपने की जगह पर भाग गई।",
    "spanish": "El gato estaba sentado en el alféizar de la ventana, mirando la lluvia caer. De repente, un relámpago iluminó el cielo, sobresaltando a la pequeña criatura. Saltó y corrió a su escondite favorito debajo de la cama.",
    "Arabic": "جلست القطة على حافة النافذة، تراقب هطول المطر. وفجأة، أضاءت ومضة من البرق السماء، مما أثار ذهول المخلوق الصغير. قفزت إلى أسفل وهرعت إلى مكان اختبائها المفضل تحت السرير."
}

for name, model_id in models.items():
    tokenizer = AutoTokenizer.from_pretrained(model_id, token=HF_TOKEN)
    print(f"\n{name}:")
    for lang, text in texts.items():
        tokens = tokenizer.encode(text)
        print(f"  {lang}: {len(tokens)} tokens")
