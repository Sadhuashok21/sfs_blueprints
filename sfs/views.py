from django.shortcuts import render, redirect
from .models import Table1, Plawor, BlueCat, AllUsers, Users, Allerrors
from .utils import format_views, unique_id
from django.contrib import messages
from django.http import HttpResponseBadRequest, HttpResponse, FileResponse, Http404
from django.contrib.auth.models import AbstractBaseUser
import hashlib
from django.utils import timezone
import os
from django.conf import settings


def er_404(request, exception):
    #errors = Allerrors.objects.create(error_msg='ssfdsufuef')

    try:
        error_msg = f"404 at {request.path}"
        error, created = Allerrors.objects.get_or_create(error_msg=error_msg, error_count=1, time=timezone.now())

        error.save()
    except Exception as e:
        # Log to console or ignore — don’t break the 404 page
        print("Failed to log 404:", e)

    return render(request, "404.html", status=404)

# Create your views here.
def blueprints(request):
    off = request.GET.get('off', '')  # Get ?off= value, default to empty string


    try:
        # Use offset=0 if it's missing or empty
        off_value = int(off) if off.strip() != "" else 0
    except ValueError:
        return HttpResponseBadRequest("Invalid request: 'off' must be a number.")

    # Fetch data using offset with pagination
    blueprints = Table1.objects.filter(status="approved").order_by("-id")[off_value:off_value+10]

    all = Table1.objects.filter(status="approved").count()


    # Format fields for display
    for bp in blueprints:
        bp.format_views = format_views(bp.fviews)
        bp.format_likes = format_views(bp.flikes)
        bp.format_downloads = format_views(bp.fdownloads)

    return render(request, "blueprints.html", {"blueprints": blueprints, "value": 0, "all": all//10, "off": off_value, "all1": range(7)})

def home(request):
    categories = BlueCat.objects.filter(status="approved")
    blueprints = Table1.objects.filter(status = "approved").order_by('?')[:10]
    planetsandworlds = Plawor.objects.filter(status= "approved").order_by('?')[:10]

    return render(request, "home.html", {"categories": categories, "blueprints": blueprints, "planetsandworlds": planetsandworlds})

def planetsandworlds(request):
    planetsandworlds = Plawor.objects.filter(status = "approved")


    for bp in planetsandworlds:
        bp.format_views = format_views(bp.fviews)
        bp.format_likes = format_views(bp.flikes)
        bp.format_downloads = format_views(bp.fdownloads)

    return render(request, "planetsandworlds.html", {"planetsandworlds": planetsandworlds})

def blueprint(request):
    blueprint_id = request.GET.get('blueprint_id')
    user_id = request.GET.get('user_id')

    blueprint = Table1.objects.filter(status = "approved", blueprint_id = blueprint_id , user_id = user_id).first()
    
    
    blueprint.format_views = format_views(blueprint.fviews)
    blueprint.format_likes = format_views(blueprint.flikes)
    blueprint.format_downloads = format_views(blueprint.fdownloads)

    blueprints = Table1.objects.filter(status="approved").order_by('?')[:10]
    for bp in blueprints:
        bp.format_views = format_views(bp.fviews)
        bp.format_likes = format_views(bp.flikes)
        bp.format_downloads = format_views(bp.fdownloads)

    return render(request, "blueprint.html", {"blueprint_name": "as", "blueprint": blueprint, "blueprints": blueprints})

def planetandworld(request):
    planetsandworlds = Plawor.objects.filter(status = "approved")


    planet_id = request.GET.get("planet_id")
    user_id = request.GET.get("user_id")

    planet = Plawor.objects.filter(planet_id = planet_id, user_id = user_id, status = "approved").first()
    

    for bp in planetsandworlds:
        bp.format_views = format_views(bp.fviews)
        bp.format_likes = format_views(bp.flikes)
        bp.format_downloads = format_views(bp.fdownloads)


    return render(request, "planetandworld.html", {"planetsandworlds": planetsandworlds, "planet": planet})

def signup(request):

    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        con_password = request.POST.get('con_password')

        all_users = AllUsers.objects.filter(email = email).count()

        if all_users > 0 :
            messages.error(request, "Email already exists")
            return redirect('signup')
        elif len(password) >= 8:

            if password == con_password:

                md5_pass = hashlib.md5(password.encode('utf-8')).hexdigest()
               
                users = AllUsers.objects.create(name = username, email = email, password = md5_pass, status = 'appproved', user_id = unique_id(), user_type='user', platform='website', platform_name='', type='manual', time=timezone.now())
                return redirect('login')
            else: 
                messages.error(request, "Password and confirm password must be same")
                return redirect('signup')
        else:
            messages.error(request, "password must be greater than 7 characters")
            return redirect('signup')
        
    else:
        return render(request, "signup.html")

def category(request):
    category_id = request.GET['category_id']

    blueprints = Table1.objects.filter(category = category_id)
    for bp in blueprints:
        bp.format_views = format_views(bp.fviews)
        bp.format_likes = format_views(bp.flikes)
        bp.format_downloads = format_views(bp.fdownloads)



    return render(request, "category.html", {"blueprints": blueprints})

def login(request):
    if request.method == 'POST':

        email = request.POST.get('email').strip()
        password = request.POST.get('password').strip()

        md5_pass = hashlib.md5(password.encode('utf-8')).hexdigest().lower()
        print(md5_pass)

        all_users = AllUsers.objects.filter(email = email, password = md5_pass.strip(), status="approved").first()

        if all_users:
            request.session['user_id'] = all_users.user_id

            return redirect('home')
        else: return redirect('login')


                
    else: 
        return render(request, "login.html")

def search(request):
    search = request.GET['search']
    return render('request', "search.html")

def uploads(request):
    return render(request, "upload.html")

def blue_uploads(request):
    
    if 'user_id' in request.session:
        return render(request, "blueprint_upload.html")
    else:
        return redirect('login')


def pla_uploads(request):
    return render(request, "pla_upload.html")

def download(request):
    bp_pla_id = request.GET['bp_pla_id']
    bp_pla_id.strip()
    print(bp_pla_id)
    return HttpResponse("downloaded")


def logout(request):
    if 'user_id' in request.session:
        request.session.flush()
        return redirect('login')
    else:
        return redirect('home')


def download_file(request, filename):
    file_path = os.path.join(settings.MEDIA_ROOT, filename)
    
    if os.path.exists(file_path):
        # FileResponse streams the file efficiently

        FileResponse(open(file_path, 'rb'), as_attachment=True, filename=filename)
        return redirect('login')
    else:
        raise Http404("File does not exist")