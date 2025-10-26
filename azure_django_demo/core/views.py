from django.shortcuts import render
from django.http import HttpResponse
import os
import logging

logger = logging.getLogger(__name__)


def home(request):
    logger.info("Página inicial carregada com sucesso!")
    env = os.getenv("ENVIRONMENT", "UNKNOWN")
    return HttpResponse(f"Hello from Azure DevOps! {env} Environment")
