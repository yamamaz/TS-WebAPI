from django.shortcuts import render
from rest_framework import generics
from movies.models import Movie
from movies.serializers import MovieSerializer
from sentence_transformers import SentenceTransformer
import numpy as np
import os
import faiss
from django.conf import settings

# Create your views here.
class MovieList(generics.ListAPIView):
    serializer_class = MovieSerializer

    def get_queryset(self):
        indexes = self.get_recommnended_indexes()
        if len(indexes) > 0:    
            queryset = [Movie.objects.all()[int(x)] for x in indexes]
            return queryset
    def get_recommnended_indexes(self):
        if self.request.query_params.get('searchTerm') is not None:
            model = SentenceTransformer('all-MiniLM-L6-v2')
            embedding = model.encode([self.request.query_params.get('searchTerm')])
            indexPath = os.path.join(settings.BASE_DIR, 'files/index.index')
            index = faiss.read_index(indexPath)
            D, I = index.search(embedding, 5)
            return I[0]
        return []