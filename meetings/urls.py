from django.urls import path
from .import views

urlpatterns= [
    # path('<int:id>', views.detail, name='detail'),
    # path('rooms', views.rooms_list, name='rooms'),
    # path('new', views.new, name='new'),
    # path('creatingAndReadingSessions/', views.creatingAndReadingSessions, name='creatingAndReadingSessions'),
    path('set-session/', views.set_session, name='set_session'),
    path('get-session/', views.get_session, name='get_session'),
    path('delete-session/', views.delete_session, name='delete_session'),
]

