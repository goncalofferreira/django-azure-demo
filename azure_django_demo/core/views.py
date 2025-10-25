from django.shortcuts import render
from django.http import HttpResponse
import os

def home(request):
    env = os.getenv("ENVIRONMENT", "UNKNOWN")
    return HttpResponse(f"Hello from Azure DevOps! {env} Environment")
