from rest_framework import serializers

class MovieSerializer(serializers.Serializer):
    title = serializers.CharField()
    year = serializers.CharField()
    summary = serializers.CharField()
    source_url = serializers.CharField()
    genres = serializers.CharField()