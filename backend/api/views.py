from django.shortcuts import render

# Create your views here.

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt 
from django.views.decorators.http import require_http_methods
from .models import Todo
import json 


def cors_response(response):
    response["Access-Control-Allow-Origin"]="*"
    response["Access-Control-Allow-Methods"]="GET,POST,PUT,DELETE,PATCH,OP"
    response["Access-Control-Allow-Header"] = "Content-Type"
    return response