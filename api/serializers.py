from rest_framework import serializers
from administration import models
from administration import models
#from feeds.models import *

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.User
        fields = '__all__'

class NotificationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Notification
        fields = '__all__'

#class FeedsSerializer(serializers.ModelSerializer):
#    class Meta:
#        model = Feed
#        fields = '__all__'