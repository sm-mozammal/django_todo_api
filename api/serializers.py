from rest_framework import serializers
from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = "__all__"
        
        
    #field validation
    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError('Title Cannot be empty')
        return value
        
        