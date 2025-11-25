from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Todo
from .serializers import TodoSerializer
from .utils import api_response

# Create your views here.

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class= TodoSerializer
    
    def list(self, request, *args, **kwargs ):
        try:
            todoList = self.get_queryset()
        except:
            return Response(
                api_response(
                    success=False,
                    message="No Todos Founds",
                    data= [],
                    status_code=status.HTTP_404_NOT_FOUND
                ),
                status = status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(todoList, many= True)
        return Response(
            api_response(
                success = True,
                message = "Todos Fetched Successfully",
                data = serializer.data,
                status_code = status.HTTP_200_OK
            ),
            status=status.HTTP_200_OK
            
        )
        

