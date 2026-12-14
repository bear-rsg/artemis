from urllib.parse import parse_qsl, urlencode
from django.contrib import admin
from django.urls import reverse
from django.utils.http import urlencode as http_urlencode


class PrevNextAdminMixin:
    def _get_ordered_pks(self, request):
        raw_filters = request.GET.get("_changelist_filters")
        if raw_filters:
            # Build a lightweight GET QueryDict representing the changelist state
            qdict = request.GET.copy()
            qdict.pop("_changelist_filters", None)
            for k, v in parse_qsl(raw_filters):
                qdict[k] = v

            # Temporarily swap GET so ChangeList applies filters, search, and ordering
            original_get = request.GET
            request.GET = qdict
            try:
                cl = self.get_changelist_instance(request)
                qs = cl.get_queryset(request)
            finally:
                request.GET = original_get
        else:
            qs = self.get_queryset(request)

        return list(qs.values_list("pk", flat=True)), raw_filters

    def _build_change_url(self, pk, raw_filters):
        route = f"admin:{self.model._meta.app_label}_{self.model._meta.model_name}_change"
        url = reverse(route, args=[pk])
        if raw_filters:
            return f"{url}?{http_urlencode({'_changelist_filters': raw_filters})}"
        return url

    def change_view(self, request, object_id, form_url="", extra_context=None):
        extra_context = dict(extra_context or {})
        obj = self.get_object(request, object_id)

        prev_url = None
        next_url = None

        if obj is not None:
            pks, raw_filters = self._get_ordered_pks(request)
            if obj.pk in pks:
                idx = pks.index(obj.pk)
                if idx > 0:
                    prev_url = self._build_change_url(pks[idx - 1], raw_filters)
                if idx < len(pks) - 1:
                    next_url = self._build_change_url(pks[idx + 1], raw_filters)

        extra_context["prev_record_url"] = prev_url
        extra_context["next_record_url"] = next_url
        return super().change_view(request, object_id, form_url, extra_context=extra_context)
