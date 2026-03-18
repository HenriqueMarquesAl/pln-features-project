import spacy

print("Iniciando análise de texto...\n")

nlp = spacy.load("pt_core_news_sm")

with open("textos/exemplo.txt", encoding="utf-8") as f:
    texto = f.read()

doc = nlp(texto)

print("Entidades encontradas:\n")

for ent in doc.ents:
    print(ent.text, "-", ent.label_)