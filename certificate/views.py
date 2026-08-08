from django.shortcuts import render
from .models import Certificate


def certificate_home(request):
    certificates = Certificate.objects.order_by('-issue_date')

    return render(
        request,
        'certificate/certificate.html',
        {'certificates': certificates}
    )