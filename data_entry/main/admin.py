from django.contrib import admin
from .models import Sample, SamplePoint, Attribute, Observation

class ObservationAdmin(admin.ModelAdmin):
    list_display = ('sample_point', 'attribute', 'dot', 'obs_24hrs', 'obs_48hrs', 'obs_72hrs', 'negative_control', 'remarks', 'timestamp')
    list_filter = ('sample_point__sample', 'sample_point', 'attribute')
    search_fields = ('sample_point__name', 'attribute__name')

    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return ['created_by', 'last_modified_by', 'timestamp']
        else:
            return ['created_by', 'last_modified_by', 'timestamp', 'remarks']

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.created_by = request.user
        obj.last_modified_by = request.user
        super().save_model(request, obj, form, change)

admin.site.register(Sample)
admin.site.register(SamplePoint)
admin.site.register(Attribute)
admin.site.register(Observation, ObservationAdmin)
