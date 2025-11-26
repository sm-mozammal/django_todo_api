from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Todo
from .serializers import TodoSerializer
from .utils import api_response

# Create your views here.


class TodoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer

    # Get ALL TODOS
    def list(self, request, *args, **kwargs):
        todoList = self.get_queryset()
        serializer = self.get_serializer(todoList, many=True)
        message = (
            "Todos fetched successfully" if todoList.exists() else "No todos found"
        )
        return Response(
            api_response(True, message, serializer.data, status.HTTP_200_OK),
            status.HTTP_200_OK,
        )

    # CREATE A NEW TODOS
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                api_response(
                    True,
                    "Create Todo Successfully",
                    serializer.data,
                    status.HTTP_201_CREATED,
                ),
                status.HTTP_201_CREATED,
            )
        else:
            return Response(
                api_response(
                    False,
                    "Validation Failed",
                    serializer.errors,
                    status.HTTP_400_BAD_REQUEST,
                ),
                status.HTTP_400_BAD_REQUEST,
            )

    # Get Todo With ID
    def retrieve(self, request, *args, **kwargs):
        try:
            todo = self.get_object()
        except:
            return Response(
                api_response(False, "Todo Not Found", None, status.HTTP_404_NOT_FOUND)
            )
        serializer = self.get_serializer(todo)
        return Response(
            api_response(
                True, "Todo Retrive Successfully", serializer.data, status.HTTP_200_OK
            )
        )

    # update todo
    def update(self, request, *args, **kwargs):
        try:
            todo = self.get_object()
        except:
            return Response(
                api_response(False, "Todo Not Found", [], status.HTTP_404_NOT_FOUND)
            )
        serializer = self.get_serializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                api_response(
                    True,
                    "Todo Update Successfully",
                    serializer.data,
                    status.HTTP_200_OK,
                )
            )
        else:
            return Response(
                api_response(
                    False,
                    "Validation Fail",
                    serializer.errors,
                    status.HTTP_400_BAD_REQUEST,
                )
            )

    # Delete Todo
    def destroy(self, request, *args, **kwargs):
        try:
            todo = self.get_object()
        except:
            return Response(
                api_response(False, "No Todo Found", None, status.HTTP_404_NOT_FOUND)
            )

        todo.delete()
        return Response(
            api_response(True, "Todo Delete Successfully", None, status.HTTP_200_OK),
            status.HTTP_200_OK,
        )
