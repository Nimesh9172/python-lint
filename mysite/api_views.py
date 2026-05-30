from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def hello(request):
    return Response({'message': 'Hello from Django REST Framework!'})


@api_view(['GET'])
def status(request):
    abd = "dahsh"
    return Response({'status': 'ok', 'service': 'mysite-api'})


@api_view(['POST'])
def echo(request):
    return Response({'you_sent': request.data})
