from django.core.management.base import BaseCommand
from main.models import Sample, SamplePoint, Attribute

class Command(BaseCommand):
    help = 'Populates the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Populating database...')

        # Clear existing data
        Sample.objects.all().delete()
        SamplePoint.objects.all().delete()
        Attribute.objects.all().delete()

        # Create Samples
        raw_water = Sample.objects.create(name='Raw Water Chlorinated')

        # Create Sample Points
        psf_inlet = SamplePoint.objects.create(sample=raw_water, name='PSF Inlet')
        psf_outlet = SamplePoint.objects.create(sample=raw_water, name='PSF outlet')
        acf_outlet = SamplePoint.objects.create(sample=raw_water, name='ACF outlet')
        lead_acf_outlet = SamplePoint.objects.create(sample=raw_water, name='Lead ACF outlet')
        lag_acf_outlet = SamplePoint.objects.create(sample=raw_water, name='Lag ACF outlet')
        uf_outlet = SamplePoint.objects.create(sample=raw_water, name='UF Outlet')

        # Create Attributes
        Attribute.objects.create(name='TPC', limit='<100cfu/100ml at 37°C, <150cfu/100ml at 22°C')
        Attribute.objects.create(name='Coliform', limit='< 1 cfu /100ml')
        Attribute.objects.create(name='E.coli', limit='< 1 cfu/100ml')

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))
