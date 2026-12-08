from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework import status
from .models import Patient
from .serializers import PatientSerializer
from .models import Doctor
from .serializers import DoctorSerializer
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from .serializers import RegisterSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response(
            {
                "message": "User registered successfully",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            },
            status=status.HTTP_201_CREATED
        )
class PatientListCreateView(generics.ListCreateAPIView):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)
class DoctorListCreateView(generics.ListCreateAPIView):
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Doctor.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Doctor.objects.filter(created_by=self.request.user)
class MappingListCreateView(generics.ListCreateAPIView):
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(
            patient__created_by=self.request.user,
            doctor__created_by=self.request.user
        )

    def perform_create(self, serializer):
        patient = serializer.validated_data['patient']
        doctor = serializer.validated_data['doctor']

        if patient.created_by != self.request.user:
            raise PermissionDenied("You cannot access this patient.")

        if doctor.created_by != self.request.user:
            raise PermissionDenied("You cannot access this doctor.")

        serializer.save()
class PatientMappingView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    # GET: Show all mappings for a patient
    def get(self, request, pk):
        patient = get_object_or_404(
            Patient,
            id=pk,
            created_by=request.user
        )

        mappings = PatientDoctorMapping.objects.filter(
            patient=patient,
            doctor__created_by=request.user
        )

        serializer = PatientDoctorMappingSerializer(
            mappings,
            many=True
        )

        return Response(serializer.data)

    # DELETE: Delete a mapping by its ID
    def delete(self, request, pk):
        mapping = get_object_or_404(
            PatientDoctorMapping,
            id=pk,
            patient__created_by=request.user,
            doctor__created_by=request.user
        )

        mapping.delete()

        return Response(
            {"message": "Mapping deleted successfully."},
            status=status.HTTP_200_OK
        )