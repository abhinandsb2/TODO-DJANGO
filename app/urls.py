from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet
from . import views


urlpatterns=[
    path('home',views.add_task,name='display'),
    path('delete/<int:id>/',views.delete_task,name='delete'),
    path('complete/<int:id>/',views.complete_task,name='complete'),
    path('register',views.register, name='register'),
    path('login',views.user_login, name='login'),
    path('logout',views.user_logout, name='logout'),
    path('staff/',views.staff_page, name='staff'),
    path('admins/',views.admin_page, name='admin'),

    path('apiadd',views.product_list, name='apilist'),
    path('apicreate',views.product_create, name='apicreate'),
    path('apiupdate/<int:pk>/',views.product_update, name='apiupdate'),
    path('apidelete/<int:pk>/',views.product_delete, name='apidelete'),
    path('apiget/<int:pk>/',views.product_get, name='apiget'),

    #crud api with mixins
    # path('students/', views.StudentListCreate.as_view()),
    # path('students/<int:pk>/', views.StudentDetail.as_view()),

    path('filter/',views.product_lists),
]

# #DEFAULT ROUTER
# router = DefaultRouter()
# router.register('students', StudentViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
# ]