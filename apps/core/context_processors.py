from django.conf import settings

def global_context(request):
    return {
        'LANGUAGES': settings.LANGUAGES,
        'current_language': request.LANGUAGE_CODE,
    }
