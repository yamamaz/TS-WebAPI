from django.core.management.base import BaseCommand
import pandas as pd
import logging
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from movies.models import Movie
from pathlib import Path
import os
from django.conf import settings

logger = logging.getLogger(__name__)
# python manage.py seed --mode=refresh

MODE_REFRESH = 'refresh'

MODE_CLEAR = 'clear'

class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument('--mode', type=str, help="Mode")

    def handle(self, *args, **options):
        self.stdout.write('seeding data...')
        run_seed(self, options['mode'])
        self.stdout.write('done.')


def clear_data():
    Movie.objects.all().delete()
    indexPath = Path(os.path.join(settings.BASE_DIR, 'files/index.index'))
    if indexPath.is_file():
        os.remove(indexPath.absolute)

def create_movie(title,genres,year,summary,source_url):
    movie = Movie(title = title,genres = genres, year = year, summary = summary, source_url = source_url)
    movie.save()
    logger.info("{} movie created.".format(movie))
    return movie

def create_vector():
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = []
    for movie in Movie.objects.all():
        text = movie.title + " " + movie.summary
        embedding = model.encode(text)
        embeddings.append(embedding)
    embeddings = np.array(embeddings)
    d = embeddings.shape[1]
    index = faiss.IndexFlatL2(d)
    index.add(embeddings)
    filePath = os.path.join(settings.BASE_DIR, 'files/index.index')
    faiss.write_index(index, filePath)
    
def run_seed(self, mode):
    clear_data()
    if mode == MODE_CLEAR:
        return
    filePath = os.path.join(settings.BASE_DIR, 'files/movieData.csv')
    dataRows = pd.read_csv(filePath)
    for _,row in dataRows.iterrows():
        title = row['title']
        genres = row['genres']
        year = row['year']
        summary = row['summary']
        source_url = row['source_url']
        create_movie(title,genres,year,summary,source_url)
    create_vector()
    