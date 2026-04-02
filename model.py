
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ResumeMatcher:

    def __init__(self):
        self.vectorizer = TfidfVectorizer()

    def calculate_similarity(self,resume_text,job_description):

        docs = [resume_text,job_description]

        tfidf = self.vectorizer.fit_transform(docs)

        similarity = cosine_similarity(tfidf[0:1],tfidf[1:2])

        return similarity[0][0]*100
