from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from sfs.models import Table1, Plawor, BlueCat, AllUsers, TotalActivity, Allerrors, BpPlaDlv
import hashlib
from sfs.utils import unique_id
from .utils import *
from django.utils import timezone
from django.contrib.gis.geoip2 import GeoIP2
from django.conf import settings

# Create your views here.
def ip_info_view(request):
    ip = get_client_ip(request)   
    g = GeoIP2(settings.GEOIP_PATH)
    try:
        city_data = g.city(ip)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=404)


    result = {
        "ip": ip,
        "city": city_data.get("city"),
        "country_name": city_data.get("country_name"),
        "country_code": city_data.get("country_code"),
        "postal_code": city_data.get("postal_code") or city_data.get("postcode"),  # DB may vary
        "latitude": city_data.get("latitude"),
        "longitude": city_data.get("longitude"),
        "region": city_data.get("region"),
    }
    return JsonResponse(result)

def all_insert(request):
    user_id = request.GET.get('user_id', '')
    activity_id = request.GET.get('activity_id', '')
    platform = request.GET.get('platform', '')
    platform_name = request.GET.get('platform_name', '')
    
    data = {
        "status": True,
        "message": "success"
    }

    if user_id and activity_id and platform and platform_name:
        ip = request.META.get('REMOTE_ADDR')
        insert = TotalActivity.objects.create(
                count=0,
                ip = ip, 
                user_id = user_id,
                activity_id = activity_id,
                platform = platform, 
                platform_name = platform_name,
                time=timezone.now(),
                pincode=0,
                lat=0,
                lon=0
            )

        return JsonResponse(data, safe=False)
    else:
        data.update({"status": False})
        return JsonResponse(data, safe=False)
    

def error_insert(request):
    error_id = request.GET.get('error_id')
    error_msg = request.GET.get('error_msg')
    user_id = request.GET.get('user_id')
    platform = request.GET.get('platform')
    platform_name = request.GET.get('platform_name')
    ip = request.META.get('REMOTE_ADDR')

    insert = AllErrors.objects.create(error_id = error_id, error_msg = error_msg, user_id = user_id, platform_name = platform_name, platform = platform, ip = ip)

    data = {
        "status": True,
        "message": "success"
    }

    return JsonResponse(data, safe=False)

def insert_id(request):
    bp_pla_id = request.GET.get('bp_pla_id')
    user_id = request.GET.get('user_id')
    type = request.GET.get('type')
    download_type = request.GET.get('download_type')
    platform = request.GET.get('platform')
    platform_name = request.GET.get('platform_name')

    data = {
        "status": True,
        "message": "success"
    }
    

    if not bp_pla_id or not user_id or not type or not download_type:

        data.update({"user": "missing fields"})
        return JsonResponse(data, safe=False)

    else:
        ip = request.META.get('REMOTE_ADDR')
   
        if type == 'downloads':

            insert = BpPlaDlv.objects.create(
                user_id = user_id, 
                platform=platform, 
                platform_name=platform_name, 
                type=type, 
                download_type=download_type, 
                ip=ip, 
                bp_pla_id=bp_pla_id,
                time=timezone.now())
        else:

            insert = BpPlaDlv.objects.create(
            user_id = user_id, 
            platform=platform, 
            platform_name=platform_name, 
            type=type, 
            download_type="null", 
            ip=ip, 
            bp_pla_id=bp_pla_id,
            time=timezone.now())

        return JsonResponse(data, safe=False)

def home_blueprints(request):
    blueprints = Table1.objects.filter(status = "approved")[:10].values()
    data = {
        "status": True,
        "message": "success",
        "blueprints": list(blueprints)

    }
    return JsonResponse(data, safe=False)

def profile(request):
    user_id = request.GET.get['user_id', '']

    if user_id is not None:
        profile = AllUsers.objects.filter(user_id = user_id, status = 'approved')

        data = {
            "status": True,
            "message": "success"
        }

        return JsonResponse(data, safe= False)


def inner_bp(request):
    blueprint_id = request.GET.get('blueprint_id', '')

    data = {
            "status": True,
            "message": "success",
            }

    if blueprint_id:
        
        blueprints = Table1.objects.filter(blueprint_id = blueprint_id, status = 'approved').values()[:5]

        data.update({"blueprints": list(blueprints)})

        return JsonResponse(data, safe = False)
    else:
        return JsonResponse(data, safe=False)


def inner_pla(request):
    pla_id = request.GET.get('pla_id')
    pass


def home_plawor(request):
    blueprints = Plawor.objects.filter(status = "approved")[:10].values()
    data = {
        "status": True,
        "message": "success",
        "blueprints": list(blueprints)
    }
    return JsonResponse(data, safe=False)

def home_category(request):
    blueprints = BlueCat.objects.filter(status = "approved").values()
    data = {
        "status": True,
        "message": "success",
        "category": list(blueprints)

    }
    return JsonResponse(data, safe=False)

def signin(request):
    email = request.GET.get('email', '')
    password = request.GET.get('password', '')

    data = {
        "status": True,
        "message": "success",
    }

    if not email or not password:
        
        data.update({"user_id": "missing fields", "ip": request.META.get('REMOTE_ADDR')})
        return JsonResponse(data, safe=False)
    else:

        md5_pass = hashlib.md5(password.encode('utf-8')).hexdigest()

        user_ = AllUsers.objects.filter(email=email, password=md5_pass, status='approved')
        user = user_.first()

        if user is None:
            data.update({"user": "no data"})
            return JsonResponse(data, safe=False)
        else:
            data.update({"user_id": user.user_id})
            return JsonResponse(data, safe=False)

def create_account(request):
    data = {
        "status": True,
        "message": "success"
        
        }
    name = request.GET.get('name', '')
    email = request.GET.get('email', '')
    user_id = request.GET.get('user_id', '')
    profile = request.GET.get('profile', '')
    type = request.GET.get('type')
    password = request.GET.get('password')
    platform = request.GET.get('platform')
    platform_name = request.GET.get('platform_name')

    if not name or not email or not user_id or not profile or not type or not password or not platform or not platform_name:
        
        data = {
            "status": False,
            "message": "missing fields"
            }

        return JsonResponse(data, safe=False)

    all_users = AllUsers.objects.filter(email = email).count()



    if all_users > 0:
        data.update({
            "user": "email exists",
        })
        return JsonResponse(data)
    else:
        md5_pass = hashlib.md5(password.encode('utf-8')).hexdigest()
        user_id = unique_id()
        data.update({"user": user_id})
        insert = AllUsers.objects.create(name= name, email=email, password=md5_pass, user_id=user_id, profile="null", user_type='user', platform=platform, platform_name=platform_name, type=type, status='approved', time=timezone.now())
        return JsonResponse(data