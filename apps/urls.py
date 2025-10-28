from django.urls import path, include
from . import views

urlpatterns = [


    # sign in
    path('sign_in/create_account', views.create_account, name="create_account"),
    path('sign_in/signin', views.signin, name="sign_in"),

    # insertions 
    path('insertions/activity_insert', views.all_insert, name="all_insert"),
    path('ip/', views.ip_info_view, name="ip_info"),

    # sfs blueprints 2.9

    path('sfs_blueprints/2_0_9/inner_bp', views.inner_bp, name="more_blueprints"),
    path('sfs_blueprints/2_0_9/', views.all_insert, name="all_insert"),
    path('sfs_blueprints/2_0_9/bp_pla_id', views.insert_id, name="insert_id"),

    # sfs blueprints version 2.0.89
    path('sfs_blueprints/2_0_89/home_blueprints', views.home_blueprints, name="home_blueprints"),
    path('sfs_blueprints/2_0_89/home_plawor', views.home_plawor, name="home_plawor"),
    path('sfs_blueprints/2_0_89/category', views.home_category, name="home_category"),


]