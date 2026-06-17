import os
import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume_texts = []
resume_names = []

folder = "resumes"

for file in os.listdir(folder):

    if file.endswith(".pdf"):

        path = os.path.join(folder, file)

        text = ""

        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text

        resume_texts.append(text)
        resume_names.append(file)

job_description = input(
    "Enter Job Description: "
)

documents = resume_texts + [job_description]

vectorizer = TfidfVectorizer(
    stop_words="english"
)

tfidf_matrix = vectorizer.fit_transform(
    documents
)

query_vector = tfidf_matrix[-1]

resume_vectors = tfidf_matrix[:-1]

scores = cosine_similarity(
    query_vector,
    resume_vectors
).flatten()

results = list(
    zip(resume_names, scores)
)

results.sort(
    key=lambda x: x[1],
    reverse=True
)

print("\nResume Ranking\n")

for rank, (name, score) in enumerate(results, start=1):

    print(
        f"{rank}. {name}  Score: {score:.4f}"
    )