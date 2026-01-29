from django.shortcuts import render, redirect, get_object_or_404
from .models import Skill, Course, Job, Profile, Contact
from .forms import ContactForm, ProfileForm
from .models import Profile, ProfileRequest

def success(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    return render(request, 'success.html', {'profile': profile})
# def profile_view(request, pk=None):
#     if pk is None:
#         return redirect('profile_form')

#     profile = Profile.objects.get(pk=pk)
#     return render(request, 'success.html', {'profile': profile})
def send_request(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == 'POST':
        ProfileRequest.objects.create(receiver=profile)
        return redirect('success', pk=profile.pk)

    return render(request, 'home/send_request.html', {'profile': profile})


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    form = ContactForm()
    success = False

    if request.method == "POST":
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            success = True
            form = ContactForm()  # Reset form after save

    return render(request, "contact.html", {"form": form, "success": success})

# SKILLS PAGE
def skills(request):
    data = Skill.objects.all()
    return render(request, 'skills.html', {'skills': data})

# COURSES PAGE
def courses(request):
    data = Course.objects.all()
    return render(request, 'courses.html', {'courses': data})

# JOBS PAGE
def jobs(request):
    data = Job.objects.all()
    return render(request, 'jobs.html', {'jobs': data})

# PROFILE FORM PAGE
def profile_form(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save()  # save returns the object
            return redirect('success', pk=profile.id)  # make sure pk is valid
    else:
        form = ProfileForm()
    
    return render(request, 'profile_form.html', {'form': form})

def h(request):
    return render(request, "h.html")
