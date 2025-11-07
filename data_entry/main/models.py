from django.db import models
from django.contrib.auth.models import User

class Sample(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class SamplePoint(models.Model):
    sample = models.ForeignKey(Sample, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Attribute(models.Model):
    name = models.CharField(max_length=255)
    limit = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Observation(models.Model):
    sample_point = models.ForeignKey(SamplePoint, on_delete=models.CASCADE)
    attribute = models.ForeignKey(Attribute, on_delete=models.CASCADE)
    dot = models.CharField(max_length=255, blank=True, null=True)
    obs_24hrs = models.CharField(max_length=255, blank=True, null=True)
    obs_48hrs = models.CharField(max_length=255, blank=True, null=True)
    obs_72hrs = models.CharField(max_length=255, blank=True, null=True)
    negative_control = models.CharField(max_length=255, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, related_name='created_observations', on_delete=models.SET_NULL, null=True, blank=True)
    last_modified_by = models.ForeignKey(User, related_name='modified_observations', on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.sample_point} - {self.attribute}"
