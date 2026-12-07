from django.db import models
from django.db.models.functions import Upper
from pathlib import Path
from account.models import User


class File(models.Model):
    """
    A single file that is uploaded by the project team and then downloadable by users
    """

    file = models.FileField(upload_to='files')
    description = models.TextField(blank=True, null=True, help_text="Optional. Briefly describe the file's purpose and content.")
    published = models.BooleanField(default=True, help_text="Only published files are visible to other users on the interface")
    created_by = models.ForeignKey(
        User, related_name="files_created_by",
        on_delete=models.PROTECT, blank=True, null=True, verbose_name="created by"
    )
    created_datetime = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    lastupdated_by = models.ForeignKey(
        User,
        related_name="files_lastupdated_by",
        on_delete=models.PROTECT, blank=True, null=True, verbose_name="last updated by"
    )
    lastupdated_datetime = models.DateTimeField(auto_now=True, verbose_name="Last Updated")

    @property
    def name(self):
        if not self.file:
            return ""
        return Path(self.file.name).stem

    @property
    def file_type(self):
        if not self.file:
            return ""
        ext = Path(self.file.name).suffix.lstrip(".").lower()
        return "jpeg" if ext == "jpg" else ext

    @property
    def can_be_previewed_in_web(self):
        return self.file_type in ['png', 'jpg', 'jpeg', 'gif', 'webp', 'svg', 'bmp', 'avif', 'pdf']

    def __str__(self):
        return self.name

    class Meta:
        ordering = [Upper('file'), 'id']
