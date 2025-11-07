from django.shortcuts import render, redirect
from .models import SamplePoint, Attribute, Observation
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages

class CustomLoginView(LoginView):
    template_name = 'main/login.html'

@login_required
def data_entry(request):
    sample_points = SamplePoint.objects.all().select_related('sample')
    attributes = Attribute.objects.all()

    if request.method == 'POST':
        for sp in sample_points:
            for attr in attributes:
                dot = request.POST.get(f'dot_{sp.id}_{attr.id}')
                obs_24hrs = request.POST.get(f'obs_24hrs_{sp.id}_{attr.id}')
                obs_48hrs = request.POST.get(f'obs_48hrs_{sp.id}_{attr.id}')
                obs_72hrs = request.POST.get(f'obs_72hrs_{sp.id}_{attr.id}')
                negative_control = request.POST.get(f'negative_control_{sp.id}_{attr.id}')

                observation, created = Observation.objects.get_or_create(
                    sample_point=sp,
                    attribute=attr,
                    defaults={
                        'dot': dot,
                        'obs_24hrs': obs_24hrs,
                        'obs_48hrs': obs_48hrs,
                        'obs_72hrs': obs_72hrs,
                        'negative_control': negative_control,
                        'created_by': request.user,
                        'last_modified_by': request.user,
                    }
                )

                if not created:
                    if request.user.is_superuser:
                        observation.dot = dot
                        observation.obs_24hrs = obs_24hrs
                        observation.obs_48hrs = obs_48hrs
                        observation.obs_72hrs = obs_72hrs
                        observation.negative_control = negative_control
                        observation.last_modified_by = request.user
                        observation.save()
                    else:
                        messages.error(request, 'You do not have permission to edit existing entries.')
        return redirect('data_entry')

    observations = Observation.objects.all()
    obs_map = {(obs.sample_point_id, obs.attribute_id): obs for obs in observations}

    table_rows = []
    for sp in sample_points:
        sp_attributes = []
        for attr in attributes:
            observation = obs_map.get((sp.id, attr.id))
            sp_attributes.append({
                'attribute': attr,
                'observation': observation
            })
        table_rows.append({
            'sample': sp.sample,
            'sample_point': sp,
            'attributes': sp_attributes,
        })

    context = {
        'table_rows': table_rows,
        'attributes_count': attributes.count()
    }
    return render(request, 'main/data_entry.html', context)
