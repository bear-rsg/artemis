from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from . import models


class FilesListView(LoginRequiredMixin, ListView):
    """
    Class-based view to show the Download home template
    """
    template_name = 'files/files-list.html'
    queryset = models.File.objects.filter(published=True)
