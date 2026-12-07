from django.contrib import admin
from . import models


@admin.register(models.File)
class FileAdminView(admin.ModelAdmin):
    """ Customise the admin interface for File model """

    list_display = (
        'file',
        'description',
        'file_type',
        'published',
        'created_by',
        'created_datetime',
        'lastupdated_by',
        'lastupdated_datetime'
    )
    list_display_links = ('file',)
    list_filter = (
        'published',
        'created_by',
        'lastupdated_by',
    )
    readonly_fields = (
        'created_by',
        'created_datetime',
        'lastupdated_by',
        'lastupdated_datetime'
    )
    search_fields = (
        'id',
        'file',
        'description',
        'created_datetime',
        'lastupdated_datetime'
    )

    def save_model(self, request, obj, form, change):
        """
        Update certain fields, e.g. meta fields, when model is saved in admin dashboard
        """
        # Created by
        if getattr(obj, 'created_by', None) is None:
            obj.created_by = request.user
        # Last updated by
        obj.lastupdated_by = request.user
        # Save
        obj.save()
