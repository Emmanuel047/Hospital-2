from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, TemplateView, UpdateView
from .forms import RegisterForm, PatientForm
from .models import Patient
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View 


# Create your views here.
class RegisterView(View):
    template_name = 'accounts/register.html'
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = RegisterForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Create + activate user
            user = form.save()
            user.is_active = True  # FORCE ACTIVE
            user.save()
            
            # Backend-agnostic login
            from django.contrib.auth import authenticate, login
            user = authenticate(username=user.username, password=form.cleaned_data['password1'])
            
            if user is not None:
                login(request, user)
                request.session.modified = True  # Force session save
                messages.success(request, f'Welcome {user.username}! Account created!')
                return redirect('home')
            else:
                messages.error(request, 'Login failed after registration.')
        
        messages.error(request, 'Please fix form errors.')
        return render(request, self.template_name, {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context["patient"] = self.request.user.patient
        except Patient.DoesNotExist:
            context['patient'] = None
        return context
    

class LogoutView(LogoutView):
    next_page = '/login/'

@login_required
def patient_profile(request):
    patient = None
    
    # Check if patient profile exists
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        pass
    
    if request.method == 'POST':
        if patient:
            form = PatientForm(request.POST, instance=patient)
        else:
            form = PatientForm(request.POST)
        
        if form.is_valid():
            if not patient:
                patient = form.save(commit=False)
                patient.user = request.user
                patient.save()
                form.instance = patient  # Link form to saved instance
            else:
                form.save()
            
            messages.success(request, f'Patient profile for {patient.full_name} saved successfully!')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PatientForm(instance=patient) if patient else PatientForm()
    
    return render(request, 'accounts/patient_profile.html', {
        'form': form,
        'patient': patient
    })