from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from django.contrib.auth.models import User
from employeeApp.serializers import UserSerializer,LeaveSerializer
from rest_framework.authentication import TokenAuthentication
# from rest_framework.permissions import IsAuthenticated
from employeeApp.models import LeaveRequest


# Create your views here.
class UserRegisterView(CreateAPIView):
    
    serializer_class=UserSerializer

    def perform_create(self, serializer):
        User.objects.create_user(**serializer.validated_data)

class UserLoginView(ListAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    authentication_classes=[TokenAuthentication]

class LeaveCreateView(CreateAPIView):
    # queryset=User.objects.filter(user=self.request.user)
    serializer_class=LeaveSerializer
    authentication_classes=[TokenAuthentication]

    def get_queryset(self):
        return User.objects.filter(self.request.user)

class LeaveListView(ListAPIView):
    queryset=LeaveRequest.objects.all()
    serializer_class=LeaveSerializer
    authentication_classes=[TokenAuthentication]


class RetrieveLeaveView(RetrieveAPIView):
    
    queryset=LeaveRequest.objects.all()
    serializer_class=LeaveSerializer
    authentication_classes=[TokenAuthentication]

    def get_queryset(self):
        return LeaveRequest.objects.filter(user=self.request.user)


    
class UpdateLeaveView(UpdateAPIView):
    queryset=LeaveRequest.objects.all()
    # queryset=LeaveRequest.objects.get(id=pk)
    serializer_class=LeaveSerializer
    authentication_classes=[TokenAuthentication]
    def get_queryset(self):
            return LeaveRequest.objects.filter(user=self.request.user)

class DeleteLeaveView(DestroyAPIView):
    
    # queryset=LeaveRequest.objects.get(id=pk)
    queryset=LeaveRequest.objects.all()
    serializer_class=LeaveSerializer
    authentication_classes=[TokenAuthentication]

    def get_queryset(self):
            return LeaveRequest.objects.filter(user=self.request.user)


    

