from django.shortcuts import render
from django.core.cache import cache
from rest_framework.response import Response
from rest_framework.views import APIView

class HealthCheckView(APIView):
    def get(self, request):
        return Response({"status": "ok"})

class ReadinessCheckView(APIView):
    def get(self, request):
        try:
            cache.set('check', 'ok', timeout=1)
            return Response({"status": "ready"})
        except Exception:
            return Response({"status": "error"}, status=503)

class CachedDataView(APIView):
    def get(self, request):
        data = cache.get('my_key')
        if not data:
            data = "Data from DB"
            cache.set('my_key', data, timeout=60)
            source = "database"
        else:
            source = "redis"
        return Response({"data": data, "source": source})
